![Kishor Y — Data Engineering and Analytics. Python, SQL, PostgreSQL and Power BI.](./assets/kishor-portrait.svg)

I'm a Computer Science student specializing in Data Science. I build data pipelines and dashboards, and I'm looking for **data engineering and analytics internships**.

## ReturnIQ-360 · E-commerce returns

**What does a return cost beyond the refund?** I used historical Olist orders and simulated returns to explore how pickup, inspection and repair costs add up. Python generates the cases, PostgreSQL stores them and Power BI displays the results through DirectQuery.

[![Sample return for order 1042, item 2. Pickup costs R$15, inspection R$5 and repair R$10, for a total of R$30 excluding the refund.](./assets/returniq.svg)](https://github.com/Kishor2220/Kishor2220/tree/main/examples)

[Explore the Python demo](https://github.com/Kishor2220/Kishor2220/blob/main/examples/demo.py) · [Read the SQL query](https://github.com/Kishor2220/Kishor2220/blob/main/examples/eligible.sql)

<details>
<summary><b>Try it locally · Can the same item be returned twice?</b></summary>

This small example uses synthetic orders and an in-memory SQLite database. All you need is Python 3 and Git.

```sh
git clone https://github.com/Kishor2220/Kishor2220.git
cd Kishor2220
python examples/demo.py
```

Order 1042 has two items. Item 1 already has a return, so the first pass selects item 2. The second pass finds nothing eligible. Matching both IDs lets the items in one order have separate returns.

```text
Order #1042, item 2
Pickup 15 + inspection 5 + repair 10 = R$ 30
No eligible items left.
```

Try changing the status of order 1043 from `in transit` to `delivered` in the sample data. Run the script again to see which item the second pass selects.

</details>

## More projects

| Project | What I built |
| --- | --- |
| [GlobeNER 2.0](https://github.com/Kishor2220/GlobeNER-2.O) | A local text analysis tool that finds people, places and organizations in documents and maps their relationships in a graph. |
| [PawLife](https://github.com/Kishor2220/Dog) | A dog and cat skin screening prototype that checks the species first and flags uncertain predictions for review. |
| **Drive Sentinel** · Private prototype | A driving test review dashboard that matches simulated pedal events to footage from two cameras using a shared clock. |
