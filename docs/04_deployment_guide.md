# 04. Deployment & User Guide

## Local Deployment (Streamlit)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run pipeline (if `models/price_model.joblib` is not present):**
   ```bash
   python3 src/eda.py
   python3 src/train.py
   ```
3. **Launch the web app:**
   ```bash
   streamlit run app/streamlit_app.py
   ```
4. **Open in browser:** `http://localhost:8501`.

## Cloud Deployment (Streamlit Community Cloud)
1. Push this repository to GitHub (include `models/price_model.joblib`, `app/streamlit_app.py`, and `requirements.txt`).
2. Visit [share.streamlit.io](https://share.streamlit.io), connect your GitHub repository, and set the main file path to `app/streamlit_app.py`.
3. Click **Deploy** to publish your live portfolio app.
