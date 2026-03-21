from flask import Flask
import random
import csv
from datetime import datetime
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

def log_data(status):
    with open("pipeline_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), status])

def train_model():
    data = pd.read_csv("pipeline_data.csv", header=None)
    data.columns = ["time", "status"]

    data["time"] = pd.to_datetime(data["time"])
    data["second"] = data["time"].dt.second
    data["status"] = data["status"].map({"SUCCESS": 1, "FAIL": 0})

    X = data[["second"]]
    y = data["status"]

    model = RandomForestClassifier()
    model.fit(X, y)
    return model

def self_heal():
    return "🔧 Self-Healing Triggered: System Restarted Successfully!"

@app.route('/')
def home():
    return "AI DevOps Pipeline Running Successfully!"

@app.route('/fail')
def fail():
    if random.random() > 0.5:
        log_data("SUCCESS")
        return "System Working Fine"
    else:
        log_data("FAIL")

        model = train_model()
        import datetime
        current_second = datetime.datetime.now().second
        prediction = model.predict([[current_second]])

        if prediction[0] == 0:
            return "Failure Predicted! " + self_heal()
        else:
            return "Failure Occurred but System Stable"

if __name__ == '__main__':
    app.run(debug=True)