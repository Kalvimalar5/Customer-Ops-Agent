# Customer-Ops Agent (LLM proposes, code decides)

Flow: message -> planner -> **policy gate** -> human approval (refunds) -> idempotent execute -> reply.

Run:
    pip install -r requirements.txt
    python evals.py                      # safety + idempotency evals
    uvicorn app:app --reload             # POST /chat, POST /approve/{id}
    export ANTHROPIC_API_KEY=...         # optional: Claude planner instead of rules

Key design choices
- LLM never touches DB/refund API; gate re-checks policy again at approval time.
- Refund > 5000 or outside policy never auto-executes. Retries hit idempotency key.
- Rule-based planner = deterministic evals; swap to LLM for real tool-selection numbers.

TODO to make it resume-ready: deploy (Render/Railway), grow evals to 30+ cases, run with LLM planner and record
p95 latency + cost/case, write 5 failure modes, add a small approval UI.
