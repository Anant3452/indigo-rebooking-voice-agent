# Business case: workings

| Input | Value | Source |
|---|---|---|
| IndiGo cancellations in a month | 951 (November 2025) | [Business Today, DGCA order](https://www.businesstoday.in/amp/latest/corporate/story/indigo-flight-chaos-dgca-doubles-carriers-curtailment-to-10-from-5-after-951-cancellations-in-november-505891-2025-12-09) |
| Passengers per flight | 158 | Estimate: 186 seats x 85% full |
| Passengers per booking | 1.7 | Estimate |
| Bookings where someone phones today | 60% | Estimate |
| Human cost per minute | ₹25 (low end of ₹25 to 30) | [Edesy](https://edesy.in/blog/ai-vs-human-call-center-cost-comparison-india-2026). A voice AI vendor, so indicative only |
| Human call length | 4 min | Estimate |
| AI cost per minute | $0.06, India telephony and platform fee included | [Bolna Standard rate](https://www.bolna.ai/docs/pricing/call-pricing) |
| Exchange rate | ₹92 per dollar | Implied by Bolna's own price of 4¢ = ₹3.68 |
| AI call length | 3.5 min | Estimate, replace with the measured value |
| Calls finished without a human | 70% | Estimate, the pilot measures it |
| Setup and integration | ₹15 lakh, one time | Estimate |

**Per call:** human 25 x 4 = ₹100. AI 0.06 x 92 x 3.5 = ₹19.

**Per month:** 951 x 158 / 1.7 = 88,387 bookings. 60% phone = 53,032 human calls = ₹53.0 lakh today.
With the agent: call every booking (₹17.1 lakh) + 30% of those 53,032 still reach a human (₹15.9 lakh) = ₹33.0 lakh.
**Saving ₹20.0 lakh a month. Payback about 3 weeks.**

**If we are wrong:** at 50% finished without a human the saving is ₹9.4 lakh. Break-even is 32%.
