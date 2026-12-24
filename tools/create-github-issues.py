"""Create/update labels, epics, stories, sub-issues and tasks on GitHub from data/backlog.json (idempotent via github-map.json).

Run after skills/swp-scoring/score-swp.py so SWP/hours in the issue body are the reviewed values.
Labels follow the Sun* PM kit: one phase label (requirements / development / testing) + one tracker label by layer:
story = `feature` (QA / clarification story = `task`), task (sub-issue of a story) = `task`.
"""
from backlog_model import effective, load_backlog, parent_of, phase_label, tasks_of, tracker_label
from github_api import OWNER, REPO, load_map, rest, save_map

LABELS = {
    "epic": ("5319e7", "Epic: nhóm chức năng"),
    "driver-2024": ("d93f0b", "Ràng buộc đặc thù: giới hạn giờ lái xe tải từ 04/2024"),
    "clarification": ("fbca04", "Làm rõ với khách / nguồn"),
    "requirements": ("0e8a16", "Phase: định nghĩa yêu cầu"),
    "development": ("1d76db", "Phase: phát triển"),
    "testing": ("c5def5", "Phase: kiểm thử"),
    "feature": ("a2eeef", "Tracker: story chức năng"),
    "task": ("ededed", "Tracker: task con của story; story làm rõ / kiểm thử"),
}
OBSOLETE_LABELS = ["test"]


def ensure_labels():
    existing = {lb["name"]: lb for lb in rest("GET", f"repos/{REPO}/labels?per_page=100")}
    for name, (color, desc) in LABELS.items():
        if name not in existing:
            rest("POST", f"repos/{REPO}/labels", {"name": name, "color": color, "description": desc})
        elif existing[name]["description"] != desc:
            rest("PATCH", f"repos/{REPO}/labels/{name}", {"description": desc})
    for name in OBSOLETE_LABELS:
        if name in existing:
            rest("DELETE", f"repos/{REPO}/labels/{name}")


def epic_body(ep):
    note = f"\n\n**Ràng buộc đặc thù:** {ep['note']}" if ep["note"] else ""
    return f"**Spec LAB-4:** {ep['spec']}{note}\n\nIssue con: xem mục *Sub-issues*."


def ac_block(it):
    return "\n".join(f"- [ ] {a}" for a in it.get("ac", []))


def item_body(it, data, scores, owners):
    who = owners[it["o"]]
    if it.get("parent"):
        return f"**Spec LAB-4:** {it['spec']}\n\nIssue cha (container). SWP và giờ ở các story con."
    if it.get("task"):
        sc = scores[it["k"]]
        return (f"Task của story **{it['p']}** (Sun*: 1 task = 1 người, ≤ 3 ngày công).\n\n"
                f"| Scope | Complexity | SWP (đã chốt, không cộng vào tổng) | Estimate (h) | Phụ trách (giả định) |\n"
                f"|---|---|---|---|---|\n| S{it['s']} | C{it['c']} | {sc['final']} | {it['h']} | {who} |")
    sc, tasks = scores[it["k"]], tasks_of(data, it["k"])
    split = (f"\n\nStory > 3 SWP → chia {len(tasks)} task (sub-issue); Estimate (h) của story = tổng giờ task." if tasks else "")
    return (f"**Spec LAB-4:** {it['spec']}\n\n**Tiêu chí xong**\n{ac_block(it)}\n\n"
            f"| Scope | Complexity | SWP (skill) | SWP (đã review) | Estimate (h) | Phụ trách (giả định) |\n"
            f"|---|---|---|---|---|---|\n"
            f"| S{it['s']} | C{it['c']} | {sc['skill']} | {sc['final']} | {sc['hours']:g} | {who} |{split}")


def upsert(mapping, key, title, body, labels, assign):
    payload = {"title": f"[{key}] {title}", "body": body, "labels": labels,
               "assignees": [OWNER] if assign else []}
    if key in mapping:
        rest("PATCH", f"repos/{REPO}/issues/{mapping[key]['number']}", payload)
        return
    issue = rest("POST", f"repos/{REPO}/issues", payload)
    mapping[key] = {"number": issue["number"], "id": issue["id"], "node_id": issue["node_id"]}
    save_map(mapping)
    print(f"#{issue['number']} {key}")


def link_sub_issues(mapping, data):
    for it in data["items"]:
        child, parent = mapping[it["k"]], mapping[parent_of(it)]
        if child.get("parent_number") == parent["number"]:
            continue
        try:
            rest("POST", f"repos/{REPO}/issues/{parent['number']}/sub_issues",
                 {"sub_issue_id": child["id"], "replace_parent": True})
        except RuntimeError as err:  # links made by an older run: already a sub-issue of this parent
            if "already" not in str(err).lower() and "duplicate" not in str(err).lower():
                raise
        child["parent_number"] = parent["number"]
        save_map(mapping)


def main():
    data, scores = load_backlog()
    owners, eff = data["meta"]["owners"], effective(data)
    mapping = load_map()
    ensure_labels()
    for ep in data["epics"]:
        labels = ["epic"] + (["driver-2024"] if ep["note"].startswith("Ràng buộc") else [])
        upsert(mapping, ep["k"], ep["t"], epic_body(ep), labels, assign=False)
    for it in data["items"]:
        e = eff[it["k"]]
        labels = sorted({*(e.get("lb") or []), phase_label(e), tracker_label(e)})
        # Real GitHub assignee = the student's account (only real user); the simulated owner is a Project field.
        upsert(mapping, it["k"], it["t"], item_body(e, data, scores, owners), labels, assign=True)
    link_sub_issues(mapping, data)
    print(f"{len(mapping)} issues mapped")


if __name__ == "__main__":
    main()
