from sklearn.ensemble import RandomForestClassifier
import numpy as np

# features: [failed_attempts, request_rate]
X = np.array([
    [1, 0.1],
    [2, 0.2],
    [10, 1.5],
    [15, 2.0],
    [3, 0.3],
    [20, 3.0]
])

y = np.array([0, 0, 1, 1, 0, 1])  # 0 = normal, 1 = attack

model = RandomForestClassifier()
model.fit(X, y)

def predict(features):
    return model.predict([features])[0]