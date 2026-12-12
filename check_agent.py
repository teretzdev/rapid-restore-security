import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flow

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "triage-agent.json"
    with open(path) as f:
        data = json.load(f)
    if "flow" not in data or "agent" not in data:
        raise AssertionError("triage-agent.json must contain 'flow' and 'agent'")
    check_flow.check(data["flow"])
    agent = data["agent"]
    if agent.get("sticky_button") != "Start a new triage call":
        raise AssertionError("sticky_button missing")
    if "yes/no" not in agent.get("answer_types", []) or "multiple choice" not in agent.get("answer_types", []):
        raise AssertionError("answer_types must include yes/no and multiple choice")
    if "types to the user" not in agent.get("interaction", ""):
        raise AssertionError("interaction must say the agent types to the user")
    if agent.get("parallel") is not True:
        raise AssertionError("agent must run in parallel")
    if agent.get("unknown_answer") != "I don't know is an answer":
        raise AssertionError("unknown_answer rule missing")
    print("OK: triage agent valid (flow steps: %d)" % len(data["flow"]["steps"]))

if __name__ == "__main__":
    main()
