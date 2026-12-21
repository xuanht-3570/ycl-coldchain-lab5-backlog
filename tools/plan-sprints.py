"""Re-plan Sprint 2+ in data/backlog.json by per-person SWP capacity (Sprint 1 is the simulated sprint: kept as is).

Order = file order (business flow) with data/dependencies.json placed first, owner = least-loaded person of the same role.
Unfinished Sprint 1 items are carry-overs and consume their owner's Sprint 2 capacity.
Rewrites only the "sp"/"o" values in place so the hand-formatted JSON layout stays readable.
"""
import json
import re
from datetime import date, timedelta

from backlog_model import DATA, load_backlog, stories

CAPACITY = 9            # SWP per person per sprint (1 SWP = 1 MD, 10 working days, ~90% focus)
HOLIDAY_SPRINT = {2: 6}  # Sprint 2 spans the year-end holidays
ROLE_POOL = {"BE1": ["BE1", "BE2"], "BE2": ["BE1", "BE2"], "FE1": ["FE1", "FE2"], "FE2": ["FE1", "FE2"]}


def main():
    data, scores = load_backlog()
    load = {}  # (sprint, person) -> SWP

    def cap(sp):
        return HOLIDAY_SPRINT.get(sp, CAPACITY)

    leaves = stories(data)  # tasks follow their story's sprint and owner
    for it in leaves:
        if it["sp"] == 1 and it["st"] != "Done":
            load[(2, it["o"])] = load.get((2, it["o"]), 0) + scores[it["k"]]["final"]
    deps = json.loads((DATA / "dependencies.json").read_text(encoding="utf-8"))
    by_key = {it["k"]: it for it in leaves}
    plan = {it["k"]: (1, it["o"]) for it in leaves if it["sp"] == 1}

    def schedule(it):
        """Place one item: dependencies first, then earliest sprint >= their sprints with owner capacity."""
        if it["k"] in plan:
            return
        for d in deps.get(it["k"], []):
            schedule(by_key[d])
        swp = scores[it["k"]]["final"]
        sp = max([2] + [plan[d][0] for d in deps.get(it["k"], [])])
        pool = ROLE_POOL.get(it["o"], [it["o"]])
        while True:
            who = min(pool, key=lambda p: load.get((sp, p), 0))
            if load.get((sp, who), 0) + swp <= cap(sp) or load.get((sp, who), 0) == 0:
                break
            sp += 1
        load[(sp, who)] = load.get((sp, who), 0) + swp
        plan[it["k"]] = (sp, who)

    for it in leaves:  # file order = business-flow order
        schedule(it)
    for it in data["items"]:  # parent issue sprint = earliest child sprint
        if it.get("parent"):
            kids = [plan[k][0] for k in plan if k.startswith(it["k"])]
            plan[it["k"]] = (min(kids), it["o"])
    path = DATA / "backlog.json"
    text = path.read_text(encoding="utf-8")
    parents = {it["k"] for it in data["items"] if it.get("parent")}
    for key, (sp, who) in plan.items():
        if key in parents:  # parent rows: '"parent": true, "sp": N, "o": ...' -> only the sprint moves
            pat, repl = re.compile(r'(\{"k": "%s",[^\n]*?"sp": )\d+' % re.escape(key)), lambda m: f"{m.group(1)}{sp}"
        else:
            pat = re.compile(r'(\{"k": "%s",[^\n]*?"o": ")\w+(", "sp": )\d+' % re.escape(key))
            repl = lambda m, w=who, s=sp: f"{m.group(1)}{w}{m.group(2)}{s}"  # noqa: E731
        text, n = pat.subn(repl, text)
        assert n == 1, key
    last = max(sp for sp, _ in plan.values())
    sprints = data["meta"]["sprints"]
    while len(sprints) < last:
        start = date.fromisoformat(sprints[-1]["start"]) + timedelta(14)
        sprints.append({"name": f"Sprint {len(sprints) + 1}", "start": start.isoformat(), "days": 14})
    block = ",\n".join(f'      {json.dumps(s, ensure_ascii=False)}' for s in sprints[:last])
    text = re.sub(r'"sprints": \[\n.*?\n    \]', lambda _: f'"sprints": [\n{block}\n    ]', text, flags=re.S)
    path.write_text(text, encoding="utf-8")
    for sp in range(1, last + 1):
        row = {p: v for (s, p), v in sorted(load.items()) if s == sp}
        print(f"Sprint {sp}: {row}")


if __name__ == "__main__":
    main()
