from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

DATA_PATH = Path(__file__).parent / "data" / "student_performance.csv"

def train_model():
    data = pd.read_csv(DATA_PATH)

    # Features are the inputs used for prediction.
    X = data[["marks", "attendance_percentage"]]
    # Target is the result we want the model to predict.
    y = data["result"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    return model, accuracy

if __name__ == "__main__":
    model, accuracy = train_model()
    print(f"Model trained. Test accuracy: {accuracy:.2%}")
