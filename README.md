# Student Performance Prediction

A beginner-friendly machine-learning demonstration that predicts a student's result category (Pass/Fail) from marks and attendance percentage.

## Important data note
The CSV included in this repository is **synthetic demonstration data**, not real student records and not a record of a completed academic project. Replace it with an appropriate, permissioned dataset before making claims about real-world performance.

## Technology used
- Python
- Pandas
- Scikit-learn
- Random Forest Classifier
- Streamlit
- Git and GitHub

## Project workflow
1. Load the student dataset using Pandas.
2. Separate input features (`marks`, `attendance_percentage`) from the target (`result`).
3. Split the data into training and testing sets.
4. Train a Random Forest classification model.
5. Evaluate it using test accuracy.
6. Use Streamlit to accept inputs and display a Pass/Fail prediction.

## Run locally (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Run locally (macOS/Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
## **Live Demo:**-[Open Application](https://student-performance-prediction-4jwaxappbkprzsvvwiziwe6.streamlit.app/)
## Files
- `app.py` — Streamlit user interface
- `model.py` — data loading, train/test split, model training and evaluation
- `data/student_performance.csv` — synthetic demo dataset
- `requirements.txt` — required Python packages

## Limitations
This is a learning prototype. Its labels are generated from a simple illustrative rule with noise, so its accuracy does not demonstrate performance on real students. Real deployment would require a suitable real dataset, careful validation, privacy safeguards, and review for bias.
