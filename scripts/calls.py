"""Pull recent calls from Bolna: transcript, tool calls and per-turn latency.
   python3 scripts/calls.py [number of calls, default 5]
Reply delay per turn = silence before the transcript is final + transcript to LLM start
                       + LLM start to TTS start + TTS start to agent speech."""
import json, statistics, sys
from common import BOLNA, ROOT, env, http, need

PARTS = ["asr_end_to_user_end_ms", "llm_start_to_asr_end_ms", "tts_start_to_llm_start_ms", "agent_speech_to_tts_start_ms"]

if __name__ == "__main__":
    values = env()
    need(values, "BOLNA_API_KEY", "BOLNA_AGENT_ID")
    key, limit = values["BOLNA_API_KEY"], int(sys.argv[1]) if len(sys.argv) > 1 else 5
    status, reply = http("GET", f"{BOLNA}/v2/agent/{values['BOLNA_AGENT_ID']}/executions", key)
    if status >= 400:
        raise SystemExit(f"{status} {reply}")
    runs = reply.get("data", []) if isinstance(reply, dict) else reply
    (ROOT / "calls").mkdir(exist_ok=True)  # git-ignored: transcripts can hold personal data
    delays, tools = [], []
    for run in runs[:limit]:
        status, debug = http("GET", f"{BOLNA}/executions/{run['id']}/debug", key)
        print(f"\n=== {run['id']} {run.get('status')} {run.get('conversation_time') or run.get('conversation_duration')}s cost {run.get('total_cost')}")
        if status >= 400:
            print("  no debug data:", status, debug)
            continue
        (ROOT / "calls" / f"{run['id']}.json").write_text(json.dumps(debug, indent=2))
        flow = debug.get("progression") or {}
        for row in flow.get("transcript", []):
            if row["kind"] == "function_call":
                print(f"  [tool] {row.get('tool_name')} {row.get('response_status_code')} {row.get('tool_latency_ms')} ms")
                if row.get("tool_latency_ms"):
                    tools.append(row["tool_latency_ms"])
            else:
                print(f"  {row.get('role') or 'event'}: {row.get('text') or row.get('label')}")
        for turn in flow.get("turns", []):
            if all(p in turn for p in PARTS):
                delays.append(sum(turn[p] for p in PARTS))
    print()
    for name, data in (("Reply delay", delays), ("Tool call", tools)):
        if data:
            print(f"{name}: median {statistics.median(data):.0f} ms, worst {max(data):.0f} ms, n={len(data)}")
        else:
            print(f"{name}: no measured turns yet")
