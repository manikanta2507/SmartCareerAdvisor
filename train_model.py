import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import pickle

data = pd.read_csv("dataset/career_data.csv")  # type: ignore

edu = LabelEncoder()
interest = LabelEncoder()
career = LabelEncoder()

data["Education"] = edu.fit_transform(data["Education"])
data["Interest"] = interest.fit_transform(data["Interest"])
data["Career"] = career.fit_transform(data["Career"])

yn = {"Yes": 1, "No": 0}
for c in ["Python","SQL","Java","Azure","ML"]:
    data[c] = data[c].map(yn)

X = data[["Education","Python","SQL","Java","Azure","ML","Interest"]]
y = data["Career"]

model = DecisionTreeClassifier()
model.fit(X, y)  # type: ignore

pickle.dump({
    "model": model,
    "edu": edu,
    "interest": interest,
    "career": career
}, open("model/career_model.pkl","wb"))

print("Model trained successfully")