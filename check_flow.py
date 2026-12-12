import json, sys

def load(path):
    with open(path) as f:
        return json.load(f)

def check(data):
    steps = data["steps"]
    ids = [s["id"] for s in steps]
    # 1) every step allows 'I don't know'
    for s in steps:
        if not s.get("unknown_allowed"):
            raise AssertionError("step %s does not allow 'I don't know'" % s["id"])
    # 2) recap is last
    if not steps or steps[-1]["id"] != "recap":
        raise AssertionError("last step must be recap")
    recap = steps[-1]["question"]
    for phrase in ["one sentence", "written recap", "next step", "date"]:
        if phrase not in recap:
            raise AssertionError("recap missing phrase: %s" % phrase)
    # 3) next targets exist or are 'stop'
    idset = set(ids)
    for s in steps:
        for target in s.get("next", {}).values():
            if target != "stop" and target not in idset:
                raise AssertionError("step %s points to unknown step %s" % (s["id"], target))
    # 4) no cycles
    edges = {s["id"]: set(t for t in s.get("next", {}).values() if t != "stop") for s in steps}
    state = {}
    def visit(node):
        if state.get(node) == 1:
            raise AssertionError("cycle at %s" % node)
        if state.get(node) == 2:
            return
        state[node] = 1
        for nxt in edges.get(node, ()):
            visit(nxt)
        state[node] = 2
    for i in ids:
        visit(i)
    return len(steps)

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "triage-flow.json"
    data = load(path)
    n = check(data)
    print("OK: triage flow valid (%d steps)" % n)

if __name__ == "__main__":
    main()
