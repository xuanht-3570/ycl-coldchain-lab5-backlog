"""Create/refresh the public GitHub Project for the backlog with the field set of the KPI Insight GitHub Project
checklist (A1-A8, matched by hand: the Project is not connected to KPI Insight):
Status, Sprint (iteration), Story Point, Estimate, Spent time, Priority, Start date, Due date + simulated owner.
Every story and task gets Story Point + Estimate; totals are summed on stories only (see backlog_model.py).

Idempotent: project id and item ids are cached in data/github-map.json under "_project".
Needs a gh token with the `project` scope (gh auth refresh -s project).
"""
from backlog_model import effective, estimate_hours, load_backlog, spent_hours, sprint_dates, stories
from github_api import OWNER, REPO, graphql, load_map, rest, save_map

TITLE = "YCL ColdChain — LAB-5 Backlog"
STATUS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"), ("Blocked", "RED"), ("Done", "GREEN"),
          ("Cancelled", "PINK"), ("Closed", "PURPLE")]
CLOSED = {"Done": "completed", "Closed": "completed", "Cancelled": "not_planned"}  # KPI Insight closed statuses
PRIORITY = [("P0", "RED"), ("P1", "ORANGE"), ("P2", "GRAY")]
F_SP, F_EST, F_SPENT = "Story Point (SWP đã review)", "Estimate (h)", "Spent time (h)"
F_OWNER, F_SPRINT, F_PRIO, F_START, F_DUE = "Phụ trách (giả định)", "Sprint", "Priority", "Start date", "Due date"
FIELDS_Q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
  ... on ProjectV2Field{id name dataType}
  ... on ProjectV2SingleSelectField{id name dataType options{id name color description}}
  ... on ProjectV2IterationField{id name dataType configuration{iterations{id title} completedIterations{id title}}}}}}}}"""
CREATE_F = "mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{... on ProjectV2FieldCommon{id}}}}"
UPDATE_OPTS = ("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:"
               "{fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}")
ADD_ITEM = "mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}"
SET_V = ("mutation($p:ID!,$i:ID!,$f:ID!,$v:ProjectV2FieldValue!){updateProjectV2ItemFieldValue("
         "input:{projectId:$p,itemId:$i,fieldId:$f,value:$v}){projectV2Item{id}}}")


ITEMS_Q = """query($p:ID!,$c:String){node(id:$p){... on ProjectV2{items(first:100,after:$c){
  pageInfo{hasNextPage endCursor} nodes{id content{... on Issue{state}} fieldValues(first:30){nodes{
  ... on ProjectV2ItemFieldNumberValue{number field{... on ProjectV2FieldCommon{name}}}
  ... on ProjectV2ItemFieldDateValue{date field{... on ProjectV2FieldCommon{name}}}
  ... on ProjectV2ItemFieldSingleSelectValue{optionId field{... on ProjectV2FieldCommon{name}}}
  ... on ProjectV2ItemFieldIterationValue{iterationId field{... on ProjectV2FieldCommon{name}}}}}}}}}}"""


def current_values(pid):
    """item id -> {field name: value as sent by field_value(), "_state": issue state}; lets reruns skip unchanged writes."""
    out, cursor = {}, None
    while True:
        page = graphql(ITEMS_Q, p=pid, c=cursor)["node"]["items"]
        for it in page["nodes"]:
            vals = {"_state": (it["content"] or {}).get("state")}
            for fv in it["fieldValues"]["nodes"]:
                if fv and "field" in fv:
                    k = next(x for x in ("number", "date", "optionId", "iterationId") if x in fv)
                    vals[fv["field"]["name"]] = {"optionId": "singleSelectOptionId"}.get(k, k), fv[k]
            out[it["id"]] = vals
        if not page["pageInfo"]["hasNextPage"]:
            return out
        cursor = page["pageInfo"]["endCursor"]


def options(pairs, current=()):
    """Option inputs; options that already exist keep their id/color/description so item values are not cleared."""
    have = {o["name"]: o for o in current}
    return [{"id": have[n]["id"], "name": n, "color": have[n]["color"], "description": have[n]["description"]}
            if n in have else {"name": n, "color": c, "description": ""} for n, c in pairs]


def ensure_project(state):
    if "id" not in state:
        uid = graphql("query($l:String!){user(login:$l){id}}", l=OWNER)["user"]["id"]
        p = graphql("mutation($o:ID!,$t:String!){createProjectV2(input:{ownerId:$o,title:$t}){projectV2{id number url}}}",
                    o=uid, t=TITLE)["createProjectV2"]["projectV2"]
        state.update(id=p["id"], number=p["number"], url=p["url"])
        repo_id = graphql("query($o:String!,$n:String!){repository(owner:$o,name:$n){id}}",
                          o=OWNER, n=REPO.split("/")[1])["repository"]["id"]
        graphql("mutation($p:ID!,$r:ID!){linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){repository{id}}}",
                p=p["id"], r=repo_id)
    graphql("mutation($p:ID!,$d:String!){updateProjectV2(input:{projectId:$p,public:true,shortDescription:$d}){projectV2{id}}}",
            p=state["id"], d="Backlog LAB-5 break từ spec LAB-4 (Product B)")


def ensure_fields(state, meta):
    read = lambda: {f["name"]: f for f in graphql(FIELDS_Q, p=state["id"])["node"]["fields"]["nodes"] if f}  # noqa: E731
    fields, pid = read(), state["id"]
    wanted = {F_SP: ("NUMBER", None), F_EST: ("NUMBER", None), F_SPENT: ("NUMBER", None),
              F_START: ("DATE", None), F_DUE: ("DATE", None), F_PRIO: ("SINGLE_SELECT", PRIORITY),
              F_OWNER: ("SINGLE_SELECT", [(v, "PURPLE") for v in meta["owners"].values()]),
              "Status": ("SINGLE_SELECT", STATUS)}
    for name, (dtype, opts) in wanted.items():
        if name not in fields:
            inp = {"projectId": pid, "dataType": dtype, "name": name}
            if opts:
                inp["singleSelectOptions"] = options(opts)
            graphql(CREATE_F, i=inp)
        elif opts and [o["name"] for o in fields[name]["options"]] != [n for n, _ in opts]:
            # Option list changed in data: existing options are sent with their id (values kept), new ones are added.
            graphql(UPDATE_OPTS, f=fields[name]["id"], o=options(opts, fields[name]["options"]))
    if F_SPRINT not in fields:
        its = [{"title": s["name"], "startDate": s["start"], "duration": s["days"]} for s in meta["sprints"]]
        graphql(CREATE_F, i={"projectId": pid, "dataType": "ITERATION", "name": F_SPRINT,
                             "iterationConfiguration": {"startDate": its[0]["startDate"], "duration": 14, "iterations": its}})
    return read()


def rollup(sts):
    return "Done" if sts == {"Done"} else "Todo" if sts == {"Todo"} else "In Progress"


def plan_values(data, scores):
    """key -> {field name: value}; Story Point + Estimate (+ Spent) on every story and task, none on epics/containers."""
    eff, story_keys = effective(data), {it["k"] for it in stories(data)}
    out = {ep["k"]: {"Status": rollup({eff[k]["st"] for k in story_keys if k.split("-")[0] == ep["k"]}), F_PRIO: "P0"}
           for ep in data["epics"]}
    for key, e in eff.items():
        start, due = sprint_dates(data, e["sp"])
        v = {F_OWNER: data["meta"]["owners"][e["o"]], F_SPRINT: f"Sprint {e['sp']}", F_PRIO: e["pr"],
             F_START: start.isoformat(), F_DUE: due.isoformat()}
        if e.get("parent"):
            v["Status"] = rollup({eff[k]["st"] for k in story_keys if k.startswith(key)})
        else:
            v["Status"] = e["st"]
        if key in scores:
            v[F_SP] = scores[key]["final"]
        est = estimate_hours(data, scores, key)
        if est is not None:
            v[F_EST] = est
            if spent_hours(data, key) is not None:
                v[F_SPENT] = spent_hours(data, key)
        out[key] = v
    return out


def field_value(field, value):
    kind = field["dataType"]
    if kind == "NUMBER":
        return {"number": float(value)}
    if kind == "DATE":
        return {"date": value}
    if kind == "SINGLE_SELECT":
        return {"singleSelectOptionId": next(o["id"] for o in field["options"] if o["name"] == value)}
    cfg = field["configuration"]
    return {"iterationId": next(i["id"] for i in cfg["iterations"] + cfg["completedIterations"] if i["title"] == value)}


def main():
    data, scores = load_backlog()
    mapping = load_map()
    state = mapping.setdefault("_project", {})
    ensure_project(state)
    save_map(mapping)
    fields = ensure_fields(state, data["meta"])
    now = current_values(state["id"])
    for key, values in plan_values(data, scores).items():
        issue = mapping[key]
        if "item" not in issue:
            issue["item"] = graphql(ADD_ITEM, p=state["id"], c=issue["node_id"])["addProjectV2ItemById"]["item"]["id"]
            save_map(mapping)
        have, changed = now.get(issue["item"], {}), {}
        for name, value in values.items():
            fv = field_value(fields[name], value)
            if have.get(name) != next(iter(fv.items())):
                graphql(SET_V, p=state["id"], i=issue["item"], f=fields[name]["id"], v=fv)
                changed[name] = value
        reason = CLOSED.get(values["Status"])
        if have.get("_state") != ("CLOSED" if reason else "OPEN"):
            rest("PATCH", f"repos/{REPO}/issues/{issue['number']}",
                 {"state": "closed", "state_reason": reason} if reason else {"state": "open"})
            changed["_state"] = "closed" if reason else "open"
        if changed:
            print(f"{key} -> {changed}")
    print(state["url"])


if __name__ == "__main__":
    main()
