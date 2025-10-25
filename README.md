# streamlit-annotator

Mini Annotation App + IAA

**What it proves:** You can operationalize labeling (multi-annotator), calculate agreement, and produce adjudicated gold.

## Highlights

* Simple web UI to annotate tasks (classification + short generation).
* User accounts, roles (annotator, reviewer).
* Inter-annotator agreement (Cohen’s κ / Krippendorff’s α) dashboard.
* Adjudication flow to resolve conflicts; export gold JSONL.

## Stack

* FastAPI + SQLite (or Postgres)
* Streamlit (or minimal React)
* Auth (JWT)
* Pandas
* Plotly

## Layout

```
streamlit-annotator/
  app.py                  # UI
  backend/
    main.py               # FastAPI
    models.py             # SQLAlchemy
    routes.py
  data/
  exports/                # gold-standard jsonl
  metrics/
    iaa.py
  tests/
  README.md
```

## MVP

* Login, load 200 tasks, 2 annotators produce labels.
* IAA chart + CSV export.
* “Adjudicate” screen to pick final label.

## Stretch

* Hotkeys, guideline side-panel, inline policy hints.
* Import/Export Label Studio or Labelbox JSON.
