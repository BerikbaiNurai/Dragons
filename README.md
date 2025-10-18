Moon – FastAPI (Catalog & Service)

Run locally

1) Create venv and install:
```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
```

2) Start server:
```bash
uvicorn app.main:app --reload
```
Open: http://127.0.0.1:8000/catalog and http://127.0.0.1:8000/service

Project structure
```
app/main.py
templates/base.html
templates/catalog.html
templates/service.html
static/css/styles.css
static/img/placeholder.svg
```

Replace images in `static/img/` with real photos.


