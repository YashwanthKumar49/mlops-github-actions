from sklearn.linear_model import LinearRegression
import numpy as np
import pickle

X = np.array([[1], [2], [3], [4], [5]])
y = np.array([100, 200, 300, 400, 500])

model = LinearRegression()

model.fit(X, y)

with open("model/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved!")
