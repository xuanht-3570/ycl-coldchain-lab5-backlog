"""Fill the <!-- AUTO:name --> ... <!-- /AUTO:name --> blocks of the root *.md files from data/*.json + GitHub numbers.

Keeps every number in the docs equal to backlog.json / swp-scores.json / github-map.json (one source of truth).
"""
import json
import re
from collections import Counter

from github_api import DATA, REPO, ROOT, load_backlog, load_map

URL = f"https://github.com/{REPO}/issues/"
STATUS_ORDER = ["Done", "In Review", "In Progress", "Blocked", "Todo"]


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def build(data, scores, gh, notes):
    epics, items = data["epics"], data["items"]
    leaves = [it for it in items if not it.get("parent")]
    link = lambda k: f"[#{gh[k]['number']}]({URL}{gh[k]['number']})"  # noqa: E731
    title = lambda k: next((x["t"] for x in epics + items if x["k"] == k))  # noqa: E731
    in_epic = lambda ek: [it for it in leaves if it["k"].split("-")[0] == ek]  # noqa: E731
    hours = lambda its: sum(scores[i["k"]]["hours"] for i in its)  # noqa: E731
    swp = lambda its: sum(scores[i["k"]]["final"] for i in its)  # noqa: E731
    fmt = lambda v: f"{v:,.0f}".replace(",", ".")  # noqa: E731
    blocks = {}

    blocks["spec-epic"] = table(["Spec (LAB-4 / PREMISE)", "Epic trên Project", "Ghi chú"], [
        (ep["spec"], f"{link(ep['k'])} — {ep['t']}", ep["note"] or "—") for ep in epics])

    rows = []
    for ep in epics:
        children = [it for it in items if it["k"].split("-")[0] == ep["k"]]
        refs = ", ".join(f"{link(it['k'])}{'*' if it.get('parent') else ''}" for it in children)
        rows.append((ep["spec"], link(ep["k"]), refs, notes["not_issue"][ep["k"]]))
    blocks["spec-issue"] = table(["Spec", "Epic", "Issue / sub-issue (* = issue cha)", "Phần spec chưa thành issue và vì sao"], rows)

    blocks["constraint"] = table(["Ràng buộc", "Issue", "Vì sao tách riêng"], [
        ("Giờ lái xe tải 2024", f"{link(k)} {title(k)}", why) for k, why in notes["constraint_why"].items()])

    samples = json.loads((DATA / "swp-scores.json").read_text(encoding="utf-8"))["samples"]
    review = json.loads((DATA / "swp-review.json").read_text(encoding="utf-8"))
    by_key = {it["k"]: it for it in leaves}
    blocks["samples"] = table(["Issue", "Lý do skill chọn", "Skill chấm (Scope × Complexity → SWP)", "Bạn chốt", "Lý do"], [
        (f"{link(k)} {title(k)}", ", ".join(r), f"S{by_key[k]['s']} × C{by_key[k]['c']} → {scores[k]['skill']}",
         scores[k]["final"], review[k]["reason"]) for k, r in samples.items()])

    rows = [(f"{link(ep['k'])} {ep['t']}", len(in_epic(ep["k"])), swp(in_epic(ep["k"])), fmt(hours(in_epic(ep["k"]))),
             notes["epic_note"][ep["k"]] or "—") for ep in epics]
    rows.append(("**Tổng**", len(leaves), swp(leaves), fmt(hours(leaves)), "Không tính 8 epic và 5 issue cha (container)"))
    blocks["epic-totals"] = table(["Epic", "Số issue (lá)", "Tổng SWP", "Tổng giờ", "Ghi chú"], rows)

    lab1 = json.loads((DATA / "lab1-effort.json").read_text(encoding="utf-8"))
    rows, t1, t5 = [], 0, 0
    for ep in epics:
        if not ep["lab1"]:
            rows.append((ep["t"], "— (06_QA)", fmt(hours(in_epic(ep["k"])))  + " (QA)", "—", notes["lab1_why"][ep["k"]]))
            continue
        l1 = sum(lab1[k]["dev_hours"] for k in ep["lab1"])
        dev = [i for i in in_epic(ep["k"]) if not set(i.get("lb", [])) & {"test", "clarification"}]
        l5 = hours(dev)
        t1, t5 = t1 + l1, t5 + l5
        rows.append((f"{ep['t']} ({', '.join(ep['lab1'])})", fmt(l1), fmt(l5), f"{(l5 - l1) / l1:+.0%}", notes["lab1_why"][ep["k"]]))
    rows.append(("**Tổng (dev)**", fmt(t1), fmt(t5), f"{(t5 - t1) / t1:+.0%}", "Xem đoạn dưới bảng"))
    blocks["lab1-compare"] = table(["Phần (epic, FT LAB-1)", "LAB-1 (giờ)", "LAB-5 (giờ, dev)", "Chênh", "Vì sao"], rows)

    s1 = [it for it in leaves if it["sp"] == 1]
    cnt = Counter(it["st"] for it in s1)
    rows = []
    for st in STATUS_ORDER:
        its = [it for it in s1 if it["st"] == st]
        if its:
            rows.append((st, cnt[st], swp(its), ", ".join(f"{link(i['k'])} {i['k']}" for i in its)))
    rows.append(("**Tổng Sprint 1**", len(s1), swp(s1), "Cam kết 42 SWP ngày 07/12, thêm E6-05 (1 SWP) ngày 09/12"))
    blocks["sprint1-status"] = table(["Trạng thái", "Số issue", "Tổng SWP", "Issue"], rows)

    bd = json.loads((DATA / "burndown-sprint-1.json").read_text(encoding="utf-8"))
    blocks["burndown"] = table(["Ngày", "Phạm vi (SWP)", "Đã xong", "Còn lại", "Lý tưởng"], [
        (r["day"][8:10] + "/" + r["day"][5:7], r["scope"], r["done"], r["remaining"], r["ideal"]) for r in bd])

    rows = []
    for i, sp in enumerate(data["meta"]["sprints"], 1):
        its = [it for it in leaves if it["sp"] == i]
        rows.append((sp["name"], sp["start"], swp(its), fmt(hours(its)), len(its)))
    blocks["sprint-plan"] = table(["Sprint", "Bắt đầu", "SWP", "Giờ", "Số issue"], rows)
    return blocks


def main():
    data, scores = load_backlog()
    gh = load_map()
    notes = json.loads((DATA / "doc-notes.json").read_text(encoding="utf-8"))
    blocks = build(data, scores, gh, notes)
    for md in ROOT.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        for name, body in blocks.items():
            text = re.sub(r"(<!-- AUTO:%s -->\n)(?:.*?\n)?(<!-- /AUTO:%s -->)" % (name, name),
                          lambda m, b=body: m.group(1) + b + "\n" + m.group(2), text, flags=re.S)
        md.write_text(text, encoding="utf-8")
    print("blocks:", ", ".join(blocks))


if __name__ == "__main__":
    main()
