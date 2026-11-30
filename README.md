# TruthLens AI — Fake Detection Application

A clean, modern, professional fake-detection application built with **Python**,
**Streamlit**, and **SQLite**. This release includes a polished frontend with
sample results, SQLite persistence for analysis history, and a clear roadmap
for adding real AI models.

> **Status:** Phase 1 & 2 complete — frontend + SQLite history. Phase 3:
> real AI models coming next.

## Features

- Home dashboard with metrics and feature highlights
- Fake News Detection page (text upload + paste) — results saved to history
- Fake Image Detection page (image upload + preview) — results saved to history
- Deepfake Video Detection page (video upload + preview) — results saved to history
- Analysis History page — reads from local SQLite database, filterable, clearable
- About page with roadmap
- Consistent blue / purple / white theme
- Responsive layout and navigation sidebar

## File overview

| File / folder | Purpose |
|---------------|---------|
| `app.py` | Entry point. Sets page config, injects theme, initializes SQLite, builds navigation, routes between pages. |
| `views/home.py` | Home dashboard page. |
| `views/fake_news.py` | Fake News Detection page — saves results to SQLite. |
| `views/fake_image.py` | Fake Image Detection page — saves results to SQLite. |
| `views/deepfake_video.py` | Deepfake Video Detection page — saves results to SQLite. |
| `views/history.py` | Analysis History page — reads from SQLite, filterable, clearable. |
| `views/about.py` | About page. |
| `utils/database.py` | SQLite database layer — init, save, load, clear analyses. |
| `utils/theme.py` | Theme helpers and shared colour palette. |
| `utils/sample_data.py` | Sample results and seed history data. |
| `utils/components.py` | Reusable UI blocks: headers, cards, badges, metrics, result card. |
| `assets/style.css` | Custom CSS for the blue / purple / white theme. |
| `.streamlit/config.toml` | Streamlit native theme + browser settings. |
| `truthlens.db` | SQLite database file (created automatically on first run). |
| `requirements.txt` | Python dependencies (`streamlit`). |
| `README.md` | This file. |

## How to run

### 1. Install Python
If you don't have Python installed yet:

```powershell
winget install Python.Python.3.12
```

Restart your terminal after installing so `python` and `pip` are on the PATH.

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Launch the app

```powershell
streamlit run app.py
```

Streamlit will open `http://localhost:8501` in your default browser.

### To stop the app

Press `Ctrl + C` in the terminal running Streamlit.

### Database

On first run, a `truthlens.db` SQLite file is created in the project folder.
Sample history is seeded automatically. You can clear history from the
Analysis History page, or delete `truthlens.db` to start completely fresh.

## What's next (backend phases)

1. ✅ Polished frontend with sample results
2. ✅ SQLite persistence for analysis history
3. Connect real AI models for text, image, and video analysis
4. Add explainability, confidence breakdowns, and exports

---

**Note:** All detection results in this release are clearly-labelled sample
data — no real AI models are connected yet.