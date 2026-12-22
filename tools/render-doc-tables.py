"""Fill the <!-- AUTO:name --> ... <!-- /AUTO:name --> blocks of the root *.md files from data/*.json + GitHub numbers.

Keeps every number in the docs equal to backlog.json / swp-scores.json / github-map.json (one source of truth).
Blocks ending in "-ja" are the Japanese versions used by the customer-facing progress report.
"""
import json
import re

from backlog_model import DATA, effective, load_backlog, stories, tasks_of
from github_api import REPO, ROOT, load_map

URL = f"https://github.com/{REPO}/issues/"
STATUS_ORDER = ["Done", "In Review", "In Progress", "Blocked", "Todo"]
STATUS_JA = {"Done": "完了", "In Review": "レビュー中", "In Progress": "対応中", "Blocked": "ブロック（お客様回答待ち）", "Todo": "未着手"}


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])


def fmt(v):
    return f"{v:,.0f}".replace(",", ".")


class Ctx:
    """Lookups shared by the block builders."""

    def __init__(self, data, scores, gh):
        self.data, self.scores, self.gh = data, scores, gh
        self.eff = effective(data)
        self.stories = stories(data)

    def link(self, k):
        return f"[#{self.gh[k]['number']}]({URL}{self.gh[k]['number']})"

    def title(self, k):
        return next(x["t"] for x in self.data["epics"] + self.data["items"] if x["k"] == k)

    def in_epic(self, ek):
        return [it for it in self.stories if it["k"].split("-")[0] == ek]

    def swp(self, its):
        return sum(self.scores[i["k"]]["final"] for i in its)

    def hours(self, its):
        return sum(self.scores[i["k"]]["hours"] for i in its)

    def spent(self, story):
        """Actual hours of a story = its own value or the sum over its tasks."""
        ts = tasks_of(self.data, story["k"])
        return sum(t.get("spent", 0) for t in ts) if ts else story.get("spent", 0)

    def n_tasks(self, its):
        return sum(len(tasks_of(self.data, i["k"])) for i in its)

    def task_swp(self, its):
        """SWP of the tasks under these stories: shown for reference, never added to the totals."""
        return sum(self.scores[t["k"]]["final"] for i in its for t in tasks_of(self.data, i["k"]))


def backlog_blocks(c, notes):
    b, epics = {}, c.data["epics"]
    b["spec-epic"] = table(["Spec (LAB-4 / PREMISE)", "Epic trên Project", "Ghi chú"], [
        (ep["spec"], f"{c.link(ep['k'])} — {ep['t']}", ep["note"] or "—") for ep in epics])
    rows = []
    for ep in epics:
        kids = [it for it in c.data["items"] if it["k"].split("-")[0] == ep["k"] and not it.get("task")]
        refs = []
        for it in kids:
            n = len(tasks_of(c.data, it["k"]))
            refs.append(c.link(it["k"]) + ("*" if it.get("parent") else "") + (f" ({n} task)" if n else ""))
        refs = ", ".join(refs)
        rows.append((ep["spec"], c.link(ep["k"]), refs, notes["not_issue"][ep["k"]]))
    b["spec-issue"] = table(["Spec", "Epic", "Story / sub-issue (* = issue cha; (n task) = số task con)",
                             "Phần spec chưa thành issue và vì sao"], rows)
    b["constraint"] = table(["Ràng buộc", "Issue", "Vì sao tách riêng"], [
        ("Giờ lái xe tải 2024", f"{c.link(k)} {c.title(k)}", why) for k, why in notes["constraint_why"].items()])
    return b


def estimate_blocks(c, notes):
    b, epics = {}, c.data["epics"]
    sc_file = json.loads((DATA / "swp-scores.json").read_text(encoding="utf-8"))
    samples = sc_file["samples"]
    review = json.loads((DATA / "swp-review.json").read_text(encoding="utf-8"))
    by_key = {it["k"]: it for it in c.stories}
    b["samples"] = table(["Issue", "Lý do skill chọn", "Skill chấm (Scope × Complexity → SWP)", "Bạn chốt", "Lý do"], [
        (f"{c.link(k)} {c.title(k)}", ", ".join(r), f"S{by_key[k]['s']} × C{by_key[k]['c']} → {c.scores[k]['skill']}",
         c.scores[k]["final"], review[k]["reason"]) for k, r in samples.items()])
    tasks = {it["k"]: it for it in c.data["items"] if it.get("task")}
    b["task-samples"] = table(["Task", "Lý do skill chọn", "Skill chấm (Scope × Complexity → SWP)", "Bạn chốt", "Lý do"], [
        (f"{c.link(k)} {c.title(k)} (story {tasks[k]['p']})", ", ".join(r),
         f"S{tasks[k]['s']} × C{tasks[k]['c']} → {c.scores[k]['skill']}",
         review[k]["final"] if k in review else "—", review[k]["reason"] if k in review else "chờ người review")
        for k, r in sc_file.get("task_samples", {}).items()])
    rows = [(f"{c.link(ep['k'])} {ep['t']}", len(c.in_epic(ep["k"])), c.n_tasks(c.in_epic(ep["k"])),
             c.swp(c.in_epic(ep["k"])), fmt(c.hours(c.in_epic(ep["k"]))), c.task_swp(c.in_epic(ep["k"])),
             notes["epic_note"][ep["k"]] or "—") for ep in epics]
    rows.append(("**Tổng**", len(c.stories), c.n_tasks(c.stories), c.swp(c.stories), fmt(c.hours(c.stories)),
                 c.task_swp(c.stories), "Cộng ở story; không tính epic, issue cha, SWP task"))
    b["epic-totals"] = table(["Epic", "Số story", "Số task", "Tổng SWP (story)", "Tổng giờ (story)",
                              "SWP task (tham khảo, không cộng)", "Ghi chú"], rows)
    lab1 = json.loads((DATA / "lab1-effort.json").read_text(encoding="utf-8"))
    rows, t1, t5 = [], 0, 0
    for ep in epics:
        l1 = sum(lab1[k]["dev_hours"] for k in ep["lab1"])
        dev = [i for i in c.in_epic(ep["k"]) if not set(i.get("lb", [])) & {"testing", "clarification"}]
        l5 = c.hours(dev)
        t1, t5 = t1 + l1, t5 + l5
        rows.append((f"{ep['t']} ({', '.join(ep['lab1'])})", fmt(l1), fmt(l5), f"{(l5 - l1) / l1:+.0%}", notes["lab1_why"][ep["k"]]))
    rows.append(("**Tổng (dev)**", fmt(t1), fmt(t5), f"{(t5 - t1) / t1:+.0%}", "Xem đoạn dưới bảng"))
    b["lab1-compare"] = table(["Phần (epic, FT LAB-1)", "LAB-1 (giờ)", "LAB-5 (giờ, dev)", "Chênh", "Vì sao"], rows)
    rows = []
    for i, sp in enumerate(c.data["meta"]["sprints"], 1):
        its = [it for it in c.stories if it["sp"] == i]
        rows.append((sp["name"], sp["start"], c.swp(its), fmt(c.hours(its)), len(its)))
    b["sprint-plan"] = table(["Sprint", "Bắt đầu", "SWP", "Giờ", "Số story"], rows)
    return b


def progress_blocks(c, notes):
    b = {}
    s1 = [it for it in c.stories if it["sp"] == 1]
    groups = [(st, [it for it in s1 if it["st"] == st]) for st in STATUS_ORDER]
    groups = [(st, its) for st, its in groups if its]
    sn = notes["sprint1_status_note"]  # status -> [VI note, JA note]
    for li, lang, head in ((0, "", ["Trạng thái", "Số issue (story)", "Tổng SWP", "Ghi chú", "Giờ ước lượng", "Giờ thực tế", "Issue"]),
                           (1, "-ja", ["ステータス", "件数", "SWP合計", "備考", "見積（h）", "実績（h）", "Issue"])):
        rows = [(st if not lang else STATUS_JA[st], len(its), c.swp(its), sn.get(st, ["—", "—"])[li], fmt(c.hours(its)),
                 fmt(sum(c.spent(i) for i in its)), ", ".join(f"{c.link(i['k'])} {i['k']}" for i in its)) for st, its in groups]
        rows.append(("**合計**" if lang else "**Tổng Sprint 1**", len(s1), c.swp(s1), sn["Total"][li], fmt(c.hours(s1)),
                     fmt(sum(c.spent(i) for i in s1)), "—"))
        b[f"sprint1-status{lang}"] = table(head, rows)
    done = [it for it in s1 if it["st"] == "Done"]
    est, act = c.hours(done), sum(c.spent(i) for i in done)
    b["sprint1-effort"] = table(["Phạm vi", "Giờ ước lượng", "Giờ thực tế", "Thực tế / ước lượng"], [
        (f"{len(done)} story Done", fmt(est), fmt(act), f"{act / est:.0%}")])
    b["sprint1-effort-ja"] = table(["対象", "見積（h）", "実績（h）", "実績／見積"], [
        (f"完了 {len(done)} 件", fmt(est), fmt(act), f"{act / est:.0%}")])
    bd = json.loads((DATA / "burndown-sprint-1.json").read_text(encoding="utf-8"))
    for lang, head in (("", ["Ngày", "Phạm vi (SWP)", "Đã xong", "Còn lại", "Lý tưởng"]),
                       ("-ja", ["日付", "スコープ（SWP）", "完了", "残", "理想線"])):
        b[f"burndown{lang}"] = table(head, [(r["day"][8:10] + "/" + r["day"][5:7], r["scope"], r["done"], r["remaining"],
                                             r["ideal"]) for r in bd])
    return b


def main():
    data, scores = load_backlog()
    c = Ctx(data, scores, load_map())
    notes = json.loads((DATA / "doc-notes.json").read_text(encoding="utf-8"))
    blocks = {**backlog_blocks(c, notes), **estimate_blocks(c, notes), **progress_blocks(c, notes)}
    for md in ROOT.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        for name, body in blocks.items():
            text = re.sub(r"(<!-- AUTO:%s -->\n)(?:.*?\n)?(<!-- /AUTO:%s -->)" % (re.escape(name), re.escape(name)),
                          lambda m, b=body: m.group(1) + b + "\n" + m.group(2), text, flags=re.S)
        md.write_text(text, encoding="utf-8")
    print("blocks:", ", ".join(blocks))


if __name__ == "__main__":
    main()
