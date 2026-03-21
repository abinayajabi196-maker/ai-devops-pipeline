import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("pipeline_data.csv", header=None)
data.columns = ["time", "status"]

data["time"] = pd.to_datetime(data["time"])
data["second"] = data["time"].dt.second

data["status"] = data["status"].map({"SUCCESS": 1, "FAIL": 0})

X = data[["second"]]
y = data["status"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

import datetime
current_second = datetime.datetime.now().second
prediction = model.predict([[current_second]])

if prediction[0] == 1:
    print("Prediction: SUCCESS")
else:
    print("Prediction: FAILURE")