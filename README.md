# Kishor Y · Data Engineering & Analytics

![Kishor Y — Data Engineering and Analytics](./assets/kishor-portrait.svg)

Computer Science & Engineering (Data Science) student at Adichunchanagiri Institute of Technology, graduating in 2028. I build Python and SQL data pipelines, validate the underlying records, and turn the results into Power BI reports that support decisions.

**Open to data engineering and data analytics internships.**

**[Portfolio & interactive demos](https://kishor2220.github.io/) · [Résumé](./Kishor-Y-Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/kishor-y-00175b325/)**

## Selected projects

### [ReturnIQ-360 — E-commerce returns analytics](https://github.com/Kishor2220/ReturnIQ-360-Analytics)

**Business question:** What does a product return cost beyond the refund?

- Built a Python and PostgreSQL ELT pipeline for **99,441 historical Olist orders and 112,650 line items**. Kept historical sales separate from simulated returns.
- Used the order ID and item number together to exclude previously processed items from new simulator batches. The saved demonstration retains older repeated cases for transparency.
- Created six Power BI report pages using DirectQuery and DAX to explore return costs, risk, financial reconciliation, lifecycle, hypothetical savings and data quality.

The return cases and outcomes are **simulated**, not actual customer returns. [Read the data-quality limitations and verification evidence](https://github.com/Kishor2220/ReturnIQ-360-Analytics/blob/main/KNOWN_LIMITATIONS.md).

[![Example: pickup, inspection and repair cost R$30, excluding the refund.](./assets/returniq.svg)](https://kishor2220.github.io/#returniq)

**[Source code](https://github.com/Kishor2220/ReturnIQ-360-Analytics) · [Power BI report walkthrough](https://kishor2220.github.io/#returniq) · [Python demo](./examples/demo.py) · [SQL query](./examples/eligible.sql)**

<details>
<summary>See how the composite item key prevents duplicate return cases</summary>

The SQL query checks both the order ID and item number. Item 1 already has a return, so the first pass selects item 2. The second pass finds no eligible items. This standalone example uses SQLite and synthetic data.

![Python demo showing R$30 in handling costs and no eligible items in the second pass.](./assets/demo.gif)

</details>

### [Drive Sentinel — Driving test review prototype](https://github.com/Kishor2220/drive-sentinel)

**Engineering question:** What evidence can a reviewer inspect if one camera misses an event?

- Used Python and OpenCV to associate simulated brake and clutch events with nearby frames from two camera feeds.
- Built a FastAPI and SQLite event pipeline with signed checkpoints for tamper-evident session logs.
- Flagged missing footage instead of silently substituting evidence.

This is a stationary mock-test prototype. The timestamp example uses synthetic data; physical camera timing and biometric accuracy are not established.

**[Source code](https://github.com/Kishor2220/drive-sentinel) · [Python demo](./examples/sync.py) · [Reliability report](https://github.com/Kishor2220/drive-sentinel/blob/main/RELIABILITY_REPORT.md)**

<details>
<summary>See what happens when a camera frame is missing</summary>

![Both cameras have a frame for the brake event; the cabin stream has no matching frame for the clutch event.](./assets/sync.gif)

</details>

### [GlobeNER 2.0 — Local named entity recognition](https://github.com/Kishor2220/GlobeNER-2.O)

Worked on named entity recognition during my AI/ML internship at Capulus Technologies (October 2025–April 2026). The project combines a local NER model with pattern rules to extract entities from English text and recognize currency written with multiple numeral scripts. A knowledge graph visualizes document-level entity co-occurrence, not verified real-world relationships.

**[Source code and evaluation](https://github.com/Kishor2220/GlobeNER-2.O)**

## Technical skills

![Tools: Python, SQL, PostgreSQL, Power BI, Git and SQLite](./assets/skills.svg)

| Area | Tools and methods |
| --- | --- |
| Data engineering | Python, SQL, PostgreSQL, SQLite, ELT, data validation |
| Analytics | Power BI, DAX, DirectQuery, data modeling, financial reconciliation |
| Development | Git, GitHub Actions, FastAPI, Flask, OpenCV, Node.js |

## Experience and achievements

- **Software Engineering Intern, AI/ML** — Capulus Technologies Private Limited, October 2025–April 2026.
- **Third place, AIgnite 2.0 TECHXHIBIT** — Eco for Change, October 2025.
- **Hackathon prototypes** — StackPulse (website/API monitoring) and SmartVerify (OCR-assisted product label review). [Try the portfolio demos](https://kishor2220.github.io/#hackathons).

## Reproduce the examples

[![Verify Python demos](https://github.com/Kishor2220/Kishor2220/actions/workflows/verify-demos.yml/badge.svg)](https://github.com/Kishor2220/Kishor2220/actions/workflows/verify-demos.yml)

Run two small, offline Python examples with Python 3.11+ (standard library only):

```bash
git clone https://github.com/Kishor2220/Kishor2220.git
cd Kishor2220
python examples/demo.py
python examples/sync.py
python -m unittest discover -s examples
```

[Example walkthrough and expected outputs](./examples/README.md)

## GitHub activity

[![GitHub contributions, active days and public repositories, updated daily](./assets/activity.svg)](https://github.com/Kishor2220/Kishor2220/actions/workflows/profile.yml)
