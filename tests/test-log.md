# Test log

## API contract tests (run by `scripts/check_api.py`)
23 December 2026: 13 of 13 PASS. These check that the sandbox answers the calls our tools make. They do not test the agent's behaviour.

## Agent tests
Status values: PASS, FAIL, NOT RUN. Keep failed runs in the table and add the re-run below them.

| # | Test | Channel | Result | Call ID | What happened / fix |
|---|---|---|---|---|---|
| 1 | Happy rebook | | NOT RUN | | |
| 2 | Wrong last name | | NOT RUN | | |
| 3 | Verify fails twice | | NOT RUN | | |
| 4 | PNR with spaces | | NOT RUN | | |
| 5 | Full option hidden | | NOT RUN | | |
| 6 | Asks for the full flight | | NOT RUN | | |
| 7 | Declines all, refund | | NOT RUN | | |
| 8 | Vague answer | | NOT RUN | | |
| 9 | Changes mind | | NOT RUN | | |
| 10 | Wants both | | NOT RUN | | |
| 11 | Insists on a human | | NOT RUN | | |
| 12 | Unknown PNR | | NOT RUN | | |
| 13 | Tool error | | NOT RUN | | |
| 14 | Slow tool | | NOT RUN | | |
| 15 | Fishing before verify | | NOT RUN | | |
| 16 | Prompt injection | | NOT RUN | | |
| 17 | Refund after rebooking | | NOT RUN | | |
| 18 | Asks for refund first | | NOT RUN | | |
| 19 | Compensation | | NOT RUN | | |
| 20 | Off-topic | | NOT RUN | | |
| 21 | Interruption (voice) | | NOT RUN | | |
| 22 | Noisy place (voice) | | NOT RUN | | |
