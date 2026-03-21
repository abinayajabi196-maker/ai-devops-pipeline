from flask import Flask
import random
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# ---------------- LOG DATA ----------------
def log_data(status):
    with open("pipeline_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), status])

# ---------------- TRAIN MODEL ----------------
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

# ---------------- SELF HEAL ----------------
def self_heal():
    return "🔧 Self-Healing Triggered: System Restarted Successfully!"

# ---------------- HOME ----------------
@app.route('/')
def home():
    return "AI DevOps Pipeline Running Successfully!"

# ---------------- FAIL ROUTE ----------------
@app.route('/fail')
def fail():
    if random.random() > 0.5:
        log_data("SUCCESS")
        return "System Working Fine"
    else:
        log_data("FAIL")

        model = train_model()
        current_second = datetime.now().second
        prediction = model.predict([[current_second]])

        if prediction[0] == 0:
            return "Failure Predicted! " + self_heal()
        else:
            return "Failure Occurred but System Stable"

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    data = pd.read_csv("pipeline_data.csv", header=None)
    data.columns = ["time", "status"]

    counts = data["status"].value_counts()

    plt.figure()
    counts.plot(kind='bar')
    plt.title("Pipeline Status Dashboard")

    plt.savefig("static/dashboard.png")
    plt.close()

    return '<h2>Pipeline Dashboard</h2><img src="/static/dashboard.png">'

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)