# One-page note: IndiGo flight rebooking agent

**What it does.** Calls a passenger whose flight is cancelled, verifies PNR and last name, offers flights with free seats, then rebooks one or raises a full refund after a clear yes. Transfers to a human on request or after two failed verifications.

**Latency (Bolna call logs).** Call 6c048d2e had two turns with full timings: 2.2 s and 5.8 s. Both miss the target (median under 1.5 s, worst under 3 s). Part of this is deliberate: the agent waits 1 s of silence so it does not cut people off while they spell a PNR. Sandbox API replies took 0.15 to 0.33 s when called directly.

**Cost per call.** ₹19 estimated (3.5 min at $0.06). Measured: about ₹12 ($0.14) for a 2 min 3 s call.

**Business case.** ₹100 per human call against ₹19. About ₹20 lakh saved a month at 951 cancellations, payback about 3 weeks. Break-even if 32% of calls finish without a human. Workings and sources: [business-case.md](business-case.md).

**Buyer.** Head of customer support.

**Tests.** API contract 13 of 13. Agent tests: see [test-log.md](../tests/test-log.md).

**Known limits.**
- The sandbox accepted two rebookings on the same PNR when called directly. Only the agent's rules prevent double actions. A production API needs an idempotency key and a booking-state check.
- The two-attempt verification limit is also a prompt rule. Production should enforce it on the server.
- Transfer works on phone calls only, not on the web-call link.
- The IndiGo pack has no notify endpoint, so no Telegram or email confirmation is sent.
- English only.
