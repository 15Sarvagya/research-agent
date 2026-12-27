import csv, sys, time
from agent import agent

start_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1

with open("test_cases.csv", encoding="utf-8-sig") as f:
    cases = [c for c in csv.DictReader(f) if int(c["id"]) >= start_id]

with open(f"results_from_{start_id}.csv", "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["id", "expected_tool", "used_tool", "expected_answer", "answer", "seconds"])
    for c in cases:
        # 19 and 20 share a thread to test memory
        thread = "memory" if c["id"] in ("19", "20") else c["id"]
        config = {"configurable": {"thread_id": thread}}
        start = time.time()
        try:
            msgs = agent.invoke({"messages": [{"role": "user", "content": c["question"]}]}, config)["messages"]
            last = max(i for i, m in enumerate(msgs) if m.type == "human")
            tools = [t["name"] for m in msgs[last:] for t in getattr(m, "tool_calls", [])]
            used, answer = "+".join(tools) or "none", msgs[-1].content
        except Exception as e:
            used, answer = "error", str(e)
        out.writerow([c["id"], c["expected_tool"], used, c["expected_answer"], answer, round(time.time() - start, 1)])
        f.flush()
        print(c["id"], used)
        time.sleep(30)  # stay under the token limit