import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("pipeline_data.csv", header=None)
data.columns = ["time", "status"]

counts = data["status"].value_counts()

plt.figure()
counts.plot(kind='bar')
plt.title("Pipeline Status Dashboard")
plt.xlabel("Status")
plt.ylabel("Count")

plt.show()