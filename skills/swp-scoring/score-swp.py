"""Score SWP for every story and task of a backlog (Scope x Complexity matrix), pick review samples, write an HTML report.

Usage: python score-swp.py <backlog.json> <swp-review.json> <report.html>
Also writes <dir of backlog.json>/swp-scores.json = final SWP + hours per story ("scores") and per task ("task_scores").
Totals (SWP, hours) are summed on stories only; task SWP is the point shown on each task, never added on top.
"""
import html
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

MATRIX = {1: [1, 1, 2, 3], 2: [1, 2, 3, 5], 3: [2, 3, 5, 8], 4: [3, 5, 8, 13]}
HARD_WORDS = re.compile(r"đồng thời|nguyên tử|tích lũy|trung bình|bản đồ|state machine|idempotent|engine|cửa sổ", re.I)
CONSTRAINT_LABEL = "driver-2024"
MAX_TASK_SWP, MAX_TASK_HOURS = 3, 21  # Sun* WBS: 1 task = 1 assignee, 1-3 working days (7h/day)


def score(item):
    return MATRIX[item["s"]][item["c"] - 1]


def pick_samples(leaves, epics):
    """Return OrderedDict key -> list of rule ids (R1..R4) that selected it."""
    picked = OrderedDict()

    def add(key, rule):
        picked.setdefault(key, []).append(rule)

    for it in leaves:
        swp = score(it)
        if swp >= 8:
            add(it["k"], "R1")
        if CONSTRAINT_LABEL in it.get("lb", []) and swp >= 5:
            add(it["k"], "R2")
        # Clarification issues only name the hard topic; they carry no code, so R3 would be a false positive.
        if HARD_WORDS.search(it["t"]) and it["c"] <= 2 and "clarification" not in it.get("lb", []):
            add(it["k"], "R3")
    for ep in epics:
        in_epic = [it for it in leaves if it["k"].split("-")[0] == ep["k"]]
        if in_epic and not any(it["k"] in picked for it in in_epic):
            add(max(in_epic, key=score)["k"], "R4")
    return picked


def task_scores(tasks, review):
    """Task SWP uses the same matrix; hours stay the task's share of its story hours (story SWP x rate)."""
    out = {}
    for t in tasks:
        skill = score(t)
        out[t["k"]] = {"skill": skill, "final": review.get(t["k"], {}).get("final", skill), "hours": t["h"]}
    return out


def check_task_scale(tasks, by_key):
    """A task is part of its story: its Scope / Complexity cannot exceed the story's."""
    bad = [t["k"] for t in tasks if t.get("s") not in MATRIX or t.get("c") not in (1, 2, 3, 4)
           or t["s"] > by_key[t["p"]]["s"] or t["c"] > by_key[t["p"]]["c"]]
    if bad:
        sys.exit(f"Task Scope/Complexity missing or above its story: {bad}")


def final_scores(leaves, review, hours_per_swp):
    out = {}
    for it in leaves:
        skill = score(it)
        final = review.get(it["k"], {}).get("final", skill)
        out[it["k"]] = {"skill": skill, "final": final, "hours": round(final * hours_per_swp, 1)}
    return out


def check_tasks(data, scores):
    """Sun* task rule: a story > MAX_TASK_SWP must be split into tasks of <= MAX_TASK_HOURS that add up to it."""
    tasks = [it for it in data["items"] if it.get("task")]
    errors = [f"{t['k']}: {t['h']}h > {MAX_TASK_HOURS}h" for t in tasks if t["h"] > MAX_TASK_HOURS]
    for key, sc in scores.items():
        mine = [t["h"] for t in tasks if t["p"] == key]
        if sc["final"] > MAX_TASK_SWP and not mine:
            errors.append(f"{key}: {sc['final']} SWP > {MAX_TASK_SWP} but has no tasks")
        if mine and sum(mine) != sc["hours"]:
            errors.append(f"{key}: tasks {sum(mine)}h != story {sc['hours']}h")
    if errors:
        sys.exit("Task rule violations:\n  " + "\n  ".join(errors))


def esc(v):
    return html.escape(str(v))


def task_section(tasks, t_picked, t_scores, review):
    """HTML section 5: task SWP (same matrix), task samples per R1-R4, all tasks."""
    by_key = {t["k"]: t for t in tasks}
    rows = "".join(
        f"<tr><td>{esc(k)}</td><td>{esc(by_key[k]['t'])}</td><td>{', '.join(r)}</td>"
        f"<td>S{by_key[k]['s']} × C{by_key[k]['c']} → {t_scores[k]['skill']}</td><td>{t_scores[k]['final']}</td>"
        f"<td>{esc(review.get(k, {}).get('reason', 'chờ người review'))}</td></tr>" for k, r in t_picked.items())
    all_rows = "".join(
        f"<tr><td>{esc(t['k'])}</td><td>{esc(t['p'])}</td><td>{esc(t['t'])}</td><td>S{t['s']}</td><td>C{t['c']}</td>"
        f"<td>{t_scores[t['k']]['final']}</td><td>{t['h']}</td></tr>" for t in tasks)
    return (f"<h2>5. SWP của task ({len(tasks)} task)</h2><p><small>Cùng ma trận, Scope/Complexity của task không vượt story. "
            f"SWP task là point ghi trên từng task, <b>không cộng vào tổng</b> (tổng SWP và giờ chỉ cộng ở story). "
            f"Giờ task = phần chia từ giờ story. {len(t_picked)} task mẫu theo R1–R4, {sum(k in review for k in t_picked)} mẫu đã review.</small></p>"
            f"<table><tr><th>Task</th><th>Tiêu đề</th><th>Lý do chọn</th><th>Skill chấm</th><th>Chốt</th><th>Review</th></tr>{rows}</table>"
            f"<table><tr><th>Task</th><th>Story</th><th>Tiêu đề</th><th>Scope</th><th>Complexity</th><th>SWP</th><th>Giờ</th></tr>{all_rows}</table>")


def render(data, leaves, picked, scores, review, extra=""):
    epics = data["epics"]
    by_key = {it["k"]: it for it in leaves}
    matrix_rows = "".join(
        f"<tr><th>S{s}</th>" + "".join(f"<td>{v}</td>" for v in MATRIX[s]) + "</tr>" for s in MATRIX)
    epic_rows = ""
    for ep in epics:
        ks = [it["k"] for it in leaves if it["k"].split("-")[0] == ep["k"]]
        sk = sum(scores[k]["skill"] for k in ks)
        fi = sum(scores[k]["final"] for k in ks)
        hr = sum(scores[k]["hours"] for k in ks)
        epic_rows += f"<tr><td>{esc(ep['k'])} — {esc(ep['t'])}</td><td>{len(ks)}</td><td>{sk}</td><td>{fi}</td><td>{hr:g}</td></tr>"
    sample_rows = ""
    for k, rules in picked.items():
        it, sc, rv = by_key[k], scores[k], review.get(k, {})
        changed = " class='chg'" if sc["final"] != sc["skill"] else ""
        sample_rows += (f"<tr{changed}><td>{esc(k)}</td><td>{esc(it['t'])}</td><td>{', '.join(rules)}</td>"
                        f"<td>S{it['s']} × C{it['c']} → {sc['skill']}</td><td>{sc['final']}</td>"
                        f"<td>{esc(rv.get('reason', 'chưa review'))}</td></tr>")
    all_rows = "".join(
        f"<tr><td>{esc(it['k'])}</td><td>{esc(it['t'])}</td><td>S{it['s']}</td><td>C{it['c']}</td>"
        f"<td>{scores[it['k']]['skill']}</td><td>{scores[it['k']]['final']}</td><td>{scores[it['k']]['hours']:g}</td></tr>"
        for it in leaves)
    split = [it["k"] for it in leaves if score(it) >= 13]
    tot_s = sum(v["skill"] for v in scores.values())
    tot_f = sum(v["final"] for v in scores.values())
    tot_h = sum(v["hours"] for v in scores.values())
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<title>SWP report — {esc(data['meta']['project'])}</title><style>
body{{font:14px/1.5 system-ui,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;color:#1f2328}}
table{{border-collapse:collapse;width:100%;margin:8px 0 24px}}th,td{{border:1px solid #d0d7de;padding:4px 8px;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}}.chg td{{background:#fff8c5}}.kpi{{display:flex;gap:16px}}.kpi div{{border:1px solid #d0d7de;border-radius:6px;padding:8px 16px}}
.kpi b{{display:block;font-size:22px}}small{{color:#59636e}}</style></head><body>
<h1>Báo cáo chấm SWP — {esc(data['meta']['project'])}</h1>
<p><small>Sinh bởi skill <code>swp-scoring</code> từ <code>data/backlog.json</code> + <code>data/swp-review.json</code>. Nguồn backlog: {esc(data['meta']['source'])}.</small></p>
<div class="kpi"><div><b>{len(leaves)}</b>story</div><div><b>{tot_s}</b>SWP skill chấm</div><div><b>{tot_f}</b>SWP sau review</div>
<div><b>{tot_h:g}</b>giờ (× {data['meta']['hours_per_swp']})</div><div><b>{len(picked)}</b>issue mẫu</div><div><b>{len(split)}</b>cần tách (SWP 13)</div></div>
<h2>1. Ma trận Scope × Complexity → SWP</h2><table><tr><th></th><th>C1</th><th>C2</th><th>C3</th><th>C4</th></tr>{matrix_rows}</table>
<h2>2. Issue mẫu cần người review</h2>
<p><small>R1: SWP ≥ 8 · R2: ràng buộc đặc thù ({CONSTRAINT_LABEL}) và SWP ≥ 5 · R3: từ khóa khó nhưng Complexity ≤ C2 · R4: epic chưa có mẫu. Dòng vàng = người review đổi SWP.</small></p>
<table><tr><th>Issue</th><th>Tiêu đề</th><th>Lý do chọn</th><th>Skill chấm</th><th>Người chốt</th><th>Lý do chốt</th></tr>{sample_rows}</table>
<h2>3. Tổng theo epic</h2><table><tr><th>Epic</th><th>Số issue</th><th>SWP skill</th><th>SWP chốt</th><th>Giờ</th></tr>{epic_rows}</table>
<h2>4. Toàn bộ story</h2><table><tr><th>Issue</th><th>Tiêu đề</th><th>Scope</th><th>Complexity</th><th>SWP skill</th><th>SWP chốt</th><th>Giờ</th></tr>{all_rows}</table>
{extra}</body></html>"""


def main(backlog_path, review_path, report_path):
    data = json.loads(Path(backlog_path).read_text(encoding="utf-8"))
    rp = Path(review_path)
    review = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
    # Stories = items carrying Scope/Complexity; containers ("parent") and tasks ("task", hours only) are not scored.
    leaves = [it for it in data["items"] if not it.get("parent") and not it.get("task")]
    bad = [it["k"] for it in leaves if it.get("s") not in MATRIX or it.get("c") not in (1, 2, 3, 4)]
    if bad:
        sys.exit(f"Missing/invalid Scope or Complexity: {bad}")
    picked = pick_samples(leaves, data["epics"])
    scores = final_scores(leaves, review, data["meta"]["hours_per_swp"])
    check_tasks(data, scores)
    by_key = {it["k"]: it for it in data["items"]}
    # Tasks inherit their story's labels (e.g. driver-2024) so R2/R3 select them the same way.
    tasks = [{**t, "lb": by_key[t["p"]].get("lb", [])} for t in data["items"] if t.get("task")]
    check_task_scale(tasks, by_key)
    t_picked, t_scores = pick_samples(tasks, data["epics"]), task_scores(tasks, review)
    out = Path(report_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(data, leaves, picked, scores, review, task_section(tasks, t_picked, t_scores, review)),
                   encoding="utf-8")
    (Path(backlog_path).parent / "swp-scores.json").write_text(json.dumps(
        {"samples": picked, "scores": scores, "task_samples": t_picked, "task_scores": t_scores},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(leaves)} leaves, {len(picked)} samples, SWP skill={sum(v['skill'] for v in scores.values())} "
          f"final={sum(v['final'] for v in scores.values())}, hours={sum(v['hours'] for v in scores.values()):g}")
    for k, r in picked.items():
        print(f"  {k} {r} -> skill {scores[k]['skill']} final {scores[k]['final']}")
    print(f"{len(tasks)} tasks, SWP (not added to totals)={sum(v['final'] for v in t_scores.values())}, "
          f"{len(t_picked)} task samples ({sum(k in review for k in t_picked)} reviewed): {dict(t_picked)}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")  # Windows console (cp1252) cannot print Vietnamese text
    main(*sys.argv[1:])
