import numpy as np
import pandas as pd

# Generate 100 rows of data
rng = np.random.RandomState(42)
X = rng.uniform(-5, 5, (100, 2)) # Two features: X0 and X1

# THE HIDDEN LAW: y = X0^2 + X1
y = X[:, 0]**2 + X[:, 1] 

# Save to CSV
df = pd.DataFrame(X, columns=['Feature_1', 'Feature_2'])
df['Target'] = y
df.to_csv('test_data.csv', index=False)

print("✅ 'test_data.csv' created! Upload this to your website.")