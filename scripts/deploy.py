"""Create the Bolna agent, or update it if BOLNA_AGENT_ID is set.
   python3 scripts/deploy.py            deploy
   python3 scripts/deploy.py --dry-run  build the body and check it, send nothing"""
import json, sys
from common import BOLNA, ROOT, env, fill, http, need

TOOLS = ["get_booking", "get_alternative_flights", "rebook_flight", "refund_booking", "transfer_call"]


def build(values):
    config = json.loads((ROOT / "agent/config.json").read_text())
    tools, params = [], {}
    for name in TOOLS:
        tool = json.loads(fill((ROOT / f"agent/tools/{name}.json").read_text(), values))
        params[name] = tool.pop("value")
        tools.append(tool)
    config["tasks"][0]["tools_config"]["api_tools"] = {"tools": tools, "tools_params": params}
    prompt = (ROOT / "agent/prompt.md").read_text()
    return {"agent_config": config, "agent_prompts": {"task_1": {"system_prompt": prompt}}}


if __name__ == "__main__":
    values = env()
    if "--dry-run" in sys.argv:
        body = build({**values, "MESA_API_KEY": "x", "TRANSFER_NUMBER": "x"})
        assert "${" not in json.dumps(body)
        print("OK:", len(body["agent_config"]["tasks"][0]["tools_config"]["api_tools"]["tools"]), "tools, prompt",
              len(body["agent_prompts"]["task_1"]["system_prompt"]), "characters")
        raise SystemExit
    need(values, "BOLNA_API_KEY", "MESA_API_KEY", "TRANSFER_NUMBER")
    agent_id = values.get("BOLNA_AGENT_ID")
    method, url = ("PUT", f"{BOLNA}/v2/agent/{agent_id}") if agent_id else ("POST", f"{BOLNA}/v2/agent")
    status, reply = http(method, url, values["BOLNA_API_KEY"], build(values))
    print(status, reply)
    if status >= 400:
        raise SystemExit(1)
    if not agent_id:
        with open(ROOT / ".env", "a") as f:
            f.write(f"\nBOLNA_AGENT_ID={reply['agent_id']}\n")
        print("Saved BOLNA_AGENT_ID to .env")
