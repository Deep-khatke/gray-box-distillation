import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# 1. Create data for the law: y = 2*x0 + x1
X = np.random.uniform(-5, 5, (100, 2))
y = 2 * X[:, 0] + X[:, 1]

# 2. Train a Black Box (Random Forest)
print("Training Random Forest...")
model = RandomForestRegressor(n_estimators=10, random_state=42)
model.fit(X, y)

# 3. Save it
joblib.dump(model, 'blackbox_model.pkl')
print("✅ 'blackbox_model.pkl' created! Upload this to the website.")