![Kishor Y — Data Engineering and Analytics](./assets/kishor-portrait.svg)

I'm a Computer Science student specializing in Data Science. I build data pipelines and dashboards, and I'm looking for **data engineering and analytics internships**.

**[LinkedIn](https://www.linkedin.com/in/kishor-y-00175b325/) · [One-page résumé](https://github.com/Kishor2220/Kishor2220/blob/main/Kishor-Y-Resume.pdf) · [Run both demos](https://github.com/Kishor2220/Kishor2220/tree/main/examples)**

![Tools I use — Python, SQL, PostgreSQL, Power BI, Git and SQLite](./assets/skills.svg)

## ReturnIQ-360 · What does a return cost beyond the refund?

I loaded **99,441 historical Olist orders** into PostgreSQL and kept simulated returns separate from the original sales. Python generates the cases. Power BI reads the reporting views through DirectQuery.

[![Sample return for order 1042, item 2. Pickup, inspection and repair total R$30, excluding the refund.](./assets/returniq.svg)](https://github.com/Kishor2220/Kishor2220/tree/main/examples)

**[Python demo](https://github.com/Kishor2220/Kishor2220/blob/main/examples/demo.py) · [SQL query](https://github.com/Kishor2220/Kishor2220/blob/main/examples/eligible.sql)**

<details>
<summary><b>Watch the demo · Can two items from one order have separate returns?</b></summary>

Yes. The SQL query checks both the order and item IDs. Item 1 already has a return, so the first pass selects item 2. The second pass finds no eligible items. This example runs locally with SQLite and synthetic data.

![Python demo output showing R$30 in handling costs and no eligible items left on the next pass.](./assets/demo.gif)

</details>

## Drive Sentinel · Matching pedal events to two cameras

A reviewer can select a simulated brake or clutch event and inspect nearby footage. The prototype uses a shared clock and signed checkpoints. This [standalone Python example](https://github.com/Kishor2220/Kishor2220/blob/main/examples/sync.py) shows how to flag missing footage using synthetic timestamps.

![Drive Sentinel example output. Both cameras have a frame for the brake event. The cabin stream has no matching frame for the clutch event.](./assets/sync.gif)

[Run the examples and tests](https://github.com/Kishor2220/Kishor2220/tree/main/examples)

## More projects

| Project | What I built |
| --- | --- |
| [GlobeNER 2.0](https://github.com/Kishor2220/GlobeNER-2.O) | A local text analysis tool that extracts people, places and organizations from documents and maps their relationships in a graph. |
| [PawLife](https://github.com/Kishor2220/Dog) | A Flask app that checks the animal species before running a dog or cat skin screening model and withholds uncertain predictions. |

## GitHub activity

[![GitHub contributions, active days and public repositories, updated daily](./assets/activity.svg)](https://github.com/Kishor2220/Kishor2220/actions/workflows/profile.yml)
