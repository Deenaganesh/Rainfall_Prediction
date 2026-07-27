# Rainfall Prediction Hub

`Rainfall Prediction Hub` is a Django-based machine learning web application that predicts whether it will rain tomorrow using pre-trained classification models.

The project combines a user-friendly web interface with machine learning models such as:

- Random Forest
- Logistic Regression
- Decision Tree

Users can sign up, sign in, choose a data row, select an algorithm, and instantly view the rainfall prediction result through a clean dashboard.

## Features

- User authentication with sign up and sign in
- Protected dashboard access
- Rainfall prediction using trained ML models
- Random Forest set as the recommended default algorithm
- Modern responsive frontend with dark/light theme
- Prediction result page with probability summary
- Recent request history stored in the browser
- VS Code debug configuration included

## Tech Stack

- `Python`
- `Django`
- `HTML`
- `CSS`
- `JavaScript`
- `scikit-learn`
- `pandas`
- `numpy`

## Project Demo Flow

1. Create an account or sign in
2. Open the dashboard
3. Enter a row ID from the dataset
4. Choose a prediction algorithm
5. Click `Run Prediction`
6. View the rain probability and prediction result

## Project Structure

```text
Rain_Fall_Prediction/
├── new_app/                 # Django app logic
├── new_project/             # Django project settings and URL config
├── static/                  # CSS, JS, images, and assets
├── templates/               # HTML templates
├── rainfall_log.pkl         # Logistic Regression model
├── rainfall_dt.pkl          # Decision Tree model
├── rainfall_rf.pkl          # Random Forest model
├── test_data.csv            # Input data used for predictions
├── db.sqlite3               # SQLite database
├── requirements.txt         # Python dependencies
└── manage.py                # Django entry point
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Rain_Fall_Prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

### 7. Open the project in your browser

```text
http://127.0.0.1:8000/
```

## How to Use

### Authentication

- Open the app in your browser
- Sign up for a new account or sign in with an existing account
- After login, you will be redirected to the dashboard

### Prediction

- Enter a valid row ID between `0` and `1999`
- Select one of the available algorithms
- Click `Run Prediction`
- Review the result page for:
  - prediction message
  - rain probability
  - no-rain probability
  - risk level

## Available Algorithms

### Random Forest

- Recommended default option
- Usually gives strong performance for classification problems

### Logistic Regression

- Simple baseline model
- Useful for quick linear classification comparison

### Decision Tree

- Easy to understand model logic
- Useful for rule-based classification behavior

## VS Code Support

This project includes VS Code configuration files for easy execution.

Use:

- `Run and Debug` -> `Django: Run Server`

You can also run these tasks directly in the VS Code terminal:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Screenshots

You can add screenshots here before uploading to GitHub, for example:

- Login page
- Sign up page
- Dashboard page
- Prediction result page

Example:

```md
![Dashboard Screenshot](screenshots/dashboard.png)
```

## Troubleshooting

| Problem | Solution |
|---|---|
| `No module named 'django'` | Run `pip install -r requirements.txt` |
| Server not starting | Make sure dependencies are installed and migrations are applied |
| Login redirects repeatedly | Run `python manage.py migrate` |
| Port already in use | Run `python manage.py runserver 8080` |
| Prediction not working | Check that `rainfall_log.pkl`, `rainfall_dt.pkl`, `rainfall_rf.pkl`, and `test_data.csv` exist in the project root |

## Future Improvements

- Add live weather API integration
- Add model comparison on a single result page
- Store prediction history in the database
- Add charts and analytics for rainfall trends
- Improve model explainability

## Author

Created as a machine learning + Django web project for rainfall prediction.
