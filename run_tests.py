import csv, sys, time
from agent import agent

wanted = sys.argv[1:]  # e.g. 6 12; empty means all

with open("test_cases.csv", encoding="utf-8-sig") as f:
    cases = [c for c in csv.DictReader(f) if not wanted or c["id"] in wanted]

name = "results_retest.csv" if wanted else "results_full.csv"
with open(name, "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["id", "expected_tool", "used_tool", "expected_answer", "answer", "seconds", "attempts"])
    for c in cases:
        thread = "memory" if c["id"] in ("19", "20") else c["id"]
        for attempt in (1, 2):
            # a fresh thread on retry; 19 and 20 must keep sharing one
            tid = thread if thread == "memory" else f"{thread}-{attempt}"
            config = {"configurable": {"thread_id": tid}}
            start = time.time()
            try:
                msgs = agent.invoke({"messages": [{"role": "user", "content": c["question"]}]}, config)["messages"]
                last = max(i for i, m in enumerate(msgs) if m.type == "human")
                tools = [t["name"] for m in msgs[last:] for t in getattr(m, "tool_calls", [])]
                used, answer = "+".join(tools) or "none", msgs[-1].content
                break
            except Exception as e:
                used, answer = "error", str(e)
                if "per day" in answer:
                    sys.exit(f"Daily limit reached at question {c['id']}")
                time.sleep(60)
        out.writerow([c["id"], c["expected_tool"], used, c["expected_answer"], answer, round(time.time() - start, 1), attempt])
        f.flush()
        print(c["id"], used)
        time.sleep(30)