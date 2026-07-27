# Rainfall Prediction Hub

Machine learning web app to predict tomorrow's rainfall using Logistic Regression, Decision Tree, and Random Forest models.

## Requirements

- Python 3.10 or newer
- pip

## Quick Start (VS Code / Terminal)

1. Open this folder in VS Code:
   `FRONT END/Rain_Fall_Prediction`

2. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```

3. Apply database migrations:
   ```
   python manage.py migrate
   ```

4. Run the server:
   ```
   python manage.py runserver
   ```

5. Open in browser:
   ```
   http://127.0.0.1:8000/
   ```

## Usage

1. **Sign up** at `/signup/` or **Sign in** at `/`
2. Go to the **Dashboard** at `/home/`
3. Enter a **Row ID** (0–1999) and choose an algorithm (Random Forest recommended)
4. Click **Run Prediction** to see the result

## VS Code Debug

Use **Run and Debug → Django: Run Server** (`.vscode/launch.json`).

## Project Structure

- `new_app/` — Django app (views, models, prediction logic)
- `new_project/` — Django settings and URLs
- `templates/` — HTML pages (login, signup, dashboard, results)
- `static/` — CSS and assets
- `rainfall_*.pkl` — Trained ML models
- `test_data.csv` — Dataset used for predictions

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `No module named 'django'` | Run `pip install -r requirements.txt` |
| Login redirect loop | Run `python manage.py migrate` |
| Port 8000 in use | Use `python manage.py runserver 8080` |
