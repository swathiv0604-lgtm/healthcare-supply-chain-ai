import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression

# Fake training data (real enough for demo)
X = np.array([
    [30, 100, 10],
    [5, 5, 10],
    [-2, 50, 10],
    [3, 2, 10],
])

y = ["OK", "LOW_STOCK", "EXPIRED", "HIGH_RISK"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "inventory_risk_model.pkl")
