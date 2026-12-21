"""Create/refresh the public GitHub Project for the backlog: fields (Status, SWP, hours, owner, Sprint), items, values.

Idempotent: project id, field ids and item ids are cached in data/github-map.json under "_project".
Needs a gh token with the `project` scope (gh auth refresh -s project).
"""
from github_api import OWNER, REPO, graphql, load_backlog, load_map, rest, save_map

TITLE = "YCL ColdChain — LAB-5 Backlog"
STATUS = [("Todo", "GRAY"), ("In Progress", "YELLOW"), ("In Review", "BLUE"), ("Blocked", "RED"), ("Done", "GREEN")]
F_SWP, F_HOURS, F_OWNER, F_SPRINT = "SWP (đã review)", "Giờ ước lượng", "Phụ trách (giả định)", "Sprint"
OPT = "id name"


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
    graphql("mutation($p:ID!){updateProjectV2(input:{projectId:$p,public:true,shortDescription:\"Backlog LAB-5 break từ spec LAB-4\"}){projectV2{id}}}",
            p=state["id"])


def read_fields(pid):
    q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
      ... on ProjectV2Field{id name dataType}
      ... on ProjectV2SingleSelectField{id name dataType options{%s}}
      ... on ProjectV2IterationField{id name dataType configuration{iterations{id title} completedIterations{id title}}}}}}}}""" % OPT
    return {f["name"]: f for f in graphql(q, p=pid)["node"]["fields"]["nodes"] if f}


def select_options(pairs):
    return [{"name": n, "color": c, "description": ""} for n, c in pairs]


def ensure_fields(state, meta):
    fields = read_fields(state["id"])
    st = fields["Status"]
    if [o["name"] for o in st["options"]] != [n for n, _ in STATUS]:
        graphql("mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){projectV2Field{... on ProjectV2SingleSelectField{id}}}}",
                f=st["id"], o=select_options(STATUS))
    create = "mutation($i:CreateProjectV2FieldInput!){createProjectV2Field(input:$i){projectV2Field{... on ProjectV2FieldCommon{id}}}}"
    for name in (F_SWP, F_HOURS):
        if name not in fields:
            graphql(create, i={"projectId": state["id"], "dataType": "NUMBER", "name": name})
    if F_OWNER not in fields:
        owners = [(v, "PURPLE") for v in meta["owners"].values()]
        graphql(create, i={"projectId": state["id"], "dataType": "SINGLE_SELECT", "name": F_OWNER,
                           "singleSelectOptions": select_options(owners)})
    if F_SPRINT not in fields:
        its = [{"title": s["name"], "startDate": s["start"], "duration": s["days"]} for s in meta["sprints"]]
        graphql(create, i={"projectId": state["id"], "dataType": "ITERATION", "name": F_SPRINT,
                           "iterationConfiguration": {"startDate": its[0]["startDate"], "duration": 14, "iterations": its}})
    return read_fields(state["id"])


def rollup_status(keys, items_by_key):
    sts = {items_by_key[k]["st"] for k in keys}
    if sts == {"Done"}:
        return "Done"
    return "Todo" if sts == {"Todo"} else "In Progress"


def plan_values(data, scores):
    """key -> dict of field name -> value (status/owner/sprint by name, numbers as float)."""
    leaves = {it["k"]: it for it in data["items"] if not it.get("parent")}
    out = {}
    for ep in data["epics"]:
        out[ep["k"]] = {"Status": rollup_status([k for k in leaves if k.split("-")[0] == ep["k"]], leaves)}
    for it in data["items"]:
        v = {F_OWNER: data["meta"]["owners"][it["o"]], F_SPRINT: f"Sprint {it['sp']}"}
        if it.get("parent"):
            v["Status"] = rollup_status([k for k, x in leaves.items() if x.get("p") == it["k"]], leaves)
        else:
            v.update({"Status": it["st"], F_SWP: scores[it["k"]]["final"], F_HOURS: scores[it["k"]]["hours"]})
        out[it["k"]] = v
    return out


def field_value(field, value):
    if field["dataType"] == "NUMBER":
        return {"number": float(value)}
    if field["dataType"] == "SINGLE_SELECT":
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
    add = "mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}"
    setv = "mutation($p:ID!,$i:ID!,$f:ID!,$v:ProjectV2FieldValue!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:$v}){projectV2Item{id}}}"
    for key, values in plan_values(data, scores).items():
        issue = mapping[key]
        if "item" not in issue:
            issue["item"] = graphql(add, p=state["id"], c=issue["node_id"])["addProjectV2ItemById"]["item"]["id"]
            save_map(mapping)
        for name, value in values.items():
            graphql(setv, p=state["id"], i=issue["item"], f=fields[name]["id"], v=field_value(fields[name], value))
        if values["Status"] == "Done":
            rest("PATCH", f"repos/{REPO}/issues/{issue['number']}", {"state": "closed", "state_reason": "completed"})
        print(f"{key} -> {values}")
    print(state["url"])


if __name__ == "__main__":
    main()
