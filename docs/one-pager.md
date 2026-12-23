# One-page note: IndiGo flight rebooking agent

**Files:** [Prompt](../agent/prompt.md) | [Tool JSON](../agent/tools) | [Agent config](../agent/config.json) | [Eval set](../tests/eval-set.md) | [Test log](../tests/test-log.md) | [Call the agent, with test script](https://anant3452.github.io/indigo-rebooking-voice-agent/call.html#test)

**What it does.** Calls a passenger whose flight is cancelled, verifies PNR and last name, offers flights with free seats, then rebooks one or raises a full refund after a clear yes. Transfers to a human on request or after two failed verifications.

**Latency (Bolna call logs).** Last four calls (fce2d527, 3ef990a1, 56d75ab3, 38e4d9af; 14 replies with full timings): median 2.6 s, worst 5.4 s. The target is a median under 1.5 s and a worst under 3 s, so it is still too slow. An earlier call (6c048d2e, 2 turns) had 2.2 s and 5.8 s. Before those four we cut the wait after the caller stops talking from 1 s to 0.5 s. These are small samples. Sandbox API replies took 0.15 to 0.33 s when called directly.

**Cost per call.** ₹19 estimated (3.5 min at $0.06). Measured: about ₹12 ($0.14) for a 2 min 3 s call.

**Business case.** ₹100 per human call against ₹19. About ₹20 lakh saved a month at 951 cancellations, payback about 3 weeks. Break-even if 32% of calls finish without a human. Workings and sources: [business-case.md](business-case.md).

**Buyer.** Head of customer support.

**Tests.** API contract 13 of 13. Agent tests: 18 pass, 1 fail, 3 not yet run, out of 22. Details: [test-log.md](../tests/test-log.md).

**Known limits.**
- The sandbox accepted two rebookings on the same PNR when called directly. Only the agent's rules prevent double actions. A production API needs an idempotency key and a booking-state check.
- The two-attempt verification limit is also a prompt rule. Production should enforce it on the server.
- Bolna cannot transfer a web call. The agent asks for the transfer correctly, but it has not yet been tested on a phone call.
- The IndiGo pack has no notify endpoint, so no Telegram or email confirmation is sent.
- English only.
