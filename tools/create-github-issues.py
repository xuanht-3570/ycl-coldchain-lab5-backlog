"""Create labels, epic issues, issues and sub-issues on GitHub from data/backlog.json (idempotent via github-map.json).

Run after skills/swp-scoring/score-swp.py so SWP/hours in the issue body are the reviewed values.
"""
from github_api import REPO, load_backlog, load_map, parent_of, rest, save_map

LABELS = {
    "epic": ("5319e7", "Epic: nhóm issue theo luồng/mảng"),
    "driver-2024": ("d93f0b", "Ràng buộc đặc thù: giới hạn giờ lái xe tải từ 04/2024"),
    "clarification": ("fbca04", "Làm rõ với khách / nguồn"),
    "test": ("0e8a16", "Việc kiểm thử của QA"),
}


def ensure_labels():
    existing = {lb["name"] for lb in rest("GET", f"repos/{REPO}/labels?per_page=100")}
    for name, (color, desc) in LABELS.items():
        if name not in existing:
            rest("POST", f"repos/{REPO}/labels", {"name": name, "color": color, "description": desc})


def epic_body(ep):
    note = f"\n\n**Ràng buộc đặc thù:** {ep['note']}" if ep["note"] else ""
    return f"**Spec LAB-4:** {ep['spec']}{note}\n\nIssue con: xem mục *Sub-issues*. Point nằm ở issue lá."


def item_body(it, scores, owners):
    if it.get("parent"):
        return f"**Spec LAB-4:** {it['spec']}\n\nIssue cha (container). SWP và giờ nằm ở các sub-issue."
    sc = scores[it["k"]]
    ac = "\n".join(f"- [ ] {a}" for a in it["ac"])
    return (f"**Spec LAB-4:** {it['spec']}\n\n**Tiêu chí xong**\n{ac}\n\n"
            f"| Scope | Complexity | SWP (skill) | SWP (đã review) | Giờ ước lượng | Phụ trách (giả định) |\n"
            f"|---|---|---|---|---|---|\n"
            f"| S{it['s']} | C{it['c']} | {sc['skill']} | {sc['final']} | {sc['hours']:g} | {owners[it['o']]} |")


def create(mapping, key, title, body, labels):
    if key in mapping:  # already created: keep title/body in sync with backlog.json
        rest("PATCH", f"repos/{REPO}/issues/{mapping[key]['number']}", {"title": f"[{key}] {title}", "body": body})
        return
    issue = rest("POST", f"repos/{REPO}/issues", {"title": f"[{key}] {title}", "body": body, "labels": labels})
    mapping[key] = {"number": issue["number"], "id": issue["id"], "node_id": issue["node_id"]}
    save_map(mapping)
    print(f"#{issue['number']} {key}")


def link_sub_issues(mapping, data):
    for it in data["items"]:
        child, parent = mapping[it["k"]], mapping[parent_of(it)]
        if child.get("linked"):
            continue
        rest("POST", f"repos/{REPO}/issues/{parent['number']}/sub_issues", {"sub_issue_id": child["id"]})
        child["linked"] = True
        save_map(mapping)


def main():
    data, scores = load_backlog()
    owners = data["meta"]["owners"]
    mapping = load_map()
    ensure_labels()
    for ep in data["epics"]:
        labels = ["epic"] + (["driver-2024"] if ep["note"].startswith("Ràng buộc") else [])
        create(mapping, ep["k"], ep["t"], epic_body(ep), labels)
    for it in data["items"]:
        create(mapping, it["k"], it["t"], item_body(it, scores, owners), it.get("lb", []))
    link_sub_issues(mapping, data)
    print(f"{len(mapping)} issues mapped")


if __name__ == "__main__":
    main()
