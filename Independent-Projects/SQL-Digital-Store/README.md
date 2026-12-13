# Digital Store Sales and Customer Analysis

**Status:** Practice project in development. Results and queries are prepared for review and a personal rerun before I add this to my completed portfolio.

**Business question:** Which markets drive revenue, how does sales performance change over time, and what does customer purchase frequency show?

**Dataset:** [Chinook](https://github.com/lerocha/chinook-database), a sample digital media store database by Luis Rocha, distributed under the MIT license. The reference figures below were calculated from the upstream SQLite script identified as version 1.4.5, covering 2021 to 2025. The dataset is fictional and should not be treated as a real business.

## Reference results

| KPI | Value |
| :--- | ---: |
| Invoice count | 412 |
| Purchasing customers | 59 |
| Recorded invoice revenue | 2,328.60 |
| Average invoice value | 5.65 |
| Customers with multiple invoices | 59 |

The USA accounts for 523.06 of revenue (22.5%), followed by Canada (303.96) and France (195.10). Annual revenue ranges from 449.46 to 481.45 in this sample. All purchasing customers have multiple invoices, which reflects the sample design and limits the usefulness of the repeat-purchase measure.

## Approach

- Reconcile invoice totals with line-item totals.
- Calculate revenue, order counts, average order value and repeat purchase rate.
- Compare markets and monthly revenue.
- Join sales lines to tracks and genres to assess product performance.
- Use a window function to compare each month's revenue with the prior month.

## Reproduce

1. Download the [SQLite database or SQL script from the upstream release](https://github.com/lerocha/chinook-database/releases).
2. If using a SQL script, create the database with SQLite. Place the resulting database in this folder as `chinook.sqlite`.
3. Run `python run_queries.py` using Python 3.10 or later. No third-party libraries are required.
4. Review the exported CSV files in `output/`. Compare the totals with the reference figures above. Other versions may contain different dates or data.

The reference figures were cross-checked against upstream invoice and line-item records. The SQL runner has not yet been executed against the downloaded database in this workspace.

## Next steps

I will rerun the queries, explain the joins and window functions, review the genre results and create a Tableau dashboard from the exported tables. I will update this case study with my own observations after reviewing the results.
