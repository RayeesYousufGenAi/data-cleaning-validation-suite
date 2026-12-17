# Interview Preparation — `data-cleaning-validation-suite`

- **Category:** Data Analytics and Research
- **Target Role:** Data Analyst
- **Problem Solved:** Audits tabular datasets for missing required fields, duplicate IDs, and statistical Z-score numeric outliers.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
