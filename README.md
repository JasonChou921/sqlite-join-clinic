# SQLite Join Clinic

Two orders come in for $30 each. One customer receives two partial refunds. Why does a dashboard suddenly report $90 in sales? And why does SUM(DISTINCT price) make it worse?

Run **python clinic.py** with Python 3.9+ and its built-in SQLite. No installation, network calls or accounts. All data is synthetic. The program displays the joined rows and checks your query against five cases.

## Try it

1. Predict the three totals for the sample. Run the program to compare.
2. Copy solution.sql to answer.sql and replace its contents with your own single SELECT. Run the program again. All amounts are integer cents. Return exactly one row with gross and net, including zeros for an empty store.
3. Try filtering refunds with WHERE r.cents > 0 after the LEFT JOIN. Which test catches the lost sale? Try adding another refund equal to the first. Should that event count?

## What changed?

| order | order cents | refund cents |
|---|---:|---:|
| 1 | 3000 | 500 |
| 1 | 3000 | 1000 |
| 2 | 3000 | NULL |

Summing the middle column gives 9000. Deduplicating prices leaves 3000 because the two genuine orders have the same price. The order IDs distinguish them. Group refund events by order ID first, then join the one-row summaries. Both orders survive, giving gross 6000 and net 4500.

This exercise assumes one currency, positive refund events and valid order IDs. It excludes fees and chargebacks.

[Try a different example in the browser](https://digital-asset-lab-demos.tinywatermelon16.chatgpt.site/sqlite-join-duplicates/?utm_source=github&utm_medium=readme&utm_campaign=join_clinic)

Maintained by Digital Asset Lab. Optional paid practice from the same author: [Refund Lab, six exercises with 1,000 synthetic orders](https://hunterly863.gumroad.com/l/refund-lab-sqlite?utm_source=github&utm_medium=readme&utm_campaign=join_clinic).
