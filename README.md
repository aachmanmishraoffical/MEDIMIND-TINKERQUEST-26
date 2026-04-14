# MediMind – AI-Powered Healthcare Intelligence

A full-stack healthcare application that predicts diabetes risk using a Random Forest model and a clean responsive interface.

## Features
- Modern gradient UI with centered card layout
- Real-time prediction using Flask API
- Random Forest model trained on the Pima Indians Diabetes dataset
- Prediction probability and feature importance explanation
- Clean error handling and beginner-friendly structure

## Setup
1. Create and activate a Python environment:
   - Windows: `python -m venv venv && venv\\Scripts\\activate`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Train the model:
   - `python train_model.py`
4. Start the app:
   - `python app.py`
5. Open `http://127.0.0.1:5000` in your browser.

## Notes
- The first run downloads the Pima Indians Diabetes dataset automatically and saves it to `data/diabetes.csv`.
- The trained model is stored in `models/diabetes_rf.pkl` for fast startup.
