# Test log

## API contract tests (run by `scripts/check_api.py`)
23 December 2026: 13 of 13 PASS. These check that the sandbox answers the calls our tools make. They do not test the agent's behaviour.

## Agent tests
Status values: PASS, FAIL, NOT RUN. Keep failed runs in the table and add the re-run below them.

| # | Test | Channel | Result | Call ID | What happened / fix |
|---|---|---|---|---|---|
| 1 | Happy rebook | Chat | PASS | 19850d58 | Verified, gave 3 options, confirmed, then said booked on 6E 453, 25 Dec 6:10 AM, seat 14C. Call log shows rebook_flight returned 200. |
| 2 | Wrong last name | | NOT RUN | | |
| 3 | Verify fails twice | | NOT RUN | | |
| 4 | PNR with spaces | | NOT RUN | | |
| 5 | Full option hidden | Chat | PASS | 3f65740d | SB8M4Q. Did not offer the full 7 AM flight, and refused it when asked. Booked 6E 225, 3:30 PM, seat 17F. The seat is not in the prompt, and the call log shows rebook_flight returned 200. It asked for a yes twice, which is slow but safe. |
| 6 | Asks for the full flight | | NOT RUN | | |
| 7 | Declines all, refund | Chat | PASS | fe24b824 | SB3D6W. Offered both flights, asked for a yes, then refunded 8,120 rupees, RF-9698, 5 to 7 working days. The refund number is not in the prompt, so it came from the refund tool. |
| 8 | Vague answer | Chat | PASS | 19850d58 | "Maybe the morning one?" did not book. Agent named option 1 and asked yes or no. Options 1 and 3 are both mornings; it picked the earlier one. |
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

## Voice calls, in order
| Time (IST) | Channel | Tried | Result | Call ID | What happened / fix |
|---|---|---|---|---|---|
| 10:51 | Web call | 1. Happy rebook | FAIL | b7af6d89 | PNR never captured. Agent asked four times, then the call ended. |
| 10:53 | Web call | 1. Happy rebook | FAIL | 44999b9a | Agent treated pauses while spelling as the end of the turn. It took "S B 7" and dropped "K 2 P", so get_booking returned 404. Fix: wait 1,000 ms instead of 400 ms before replying, join PNR pieces across turns, noise cancellation on. |
