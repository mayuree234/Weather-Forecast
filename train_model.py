from sklearn.ensemble import RandomForestClassifier
import numpy as np

X = np.array([
    [30, 80],
    [35, 40],
    [25, 90],
    [40, 20]
])

y = np.array([1, 0, 1, 0])

model = RandomForestClassifier()

model.fit(X, y)

print("Model Trained")