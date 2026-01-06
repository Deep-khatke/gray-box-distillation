import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.utils.validation import check_X_y, check_array

# --- COMPATIBILITY FIX FOR PYTHON 3.13 & SKLEARN 1.6+ ---
# gplearn tries to call a function '_validate_data' that was removed in new sklearn.
# We manually add it back so gplearn doesn't crash.
import gplearn.genetic
def _validate_data_patch(self, X, y=None, **kwargs):
    # Remove arguments that check_X_y doesn't understand
    if "y_numeric" in kwargs: kwargs.pop("y_numeric")
    
    if y is not None:
        return check_X_y(X, y, **kwargs)
    return check_array(X, **kwargs)

# Apply the patch to the library
gplearn.genetic.BaseSymbolic._validate_data = _validate_data_patch
# --------------------------------------------------------

from gplearn.genetic import SymbolicRegressor

class FormulaExtractor:
    def __init__(self):
        # We configure the genetic algorithm here.
        self.model = SymbolicRegressor(
            population_size=5000,
            generations=20,
            stopping_criteria=0.01,
            p_crossover=0.7,
            p_subtree_mutation=0.1,
            p_hoist_mutation=0.05,
            p_point_mutation=0.1,
            max_samples=0.9,
            verbose=1,
            parsimony_coefficient=0.01,
            random_state=42,
            # We restrict functions to basic math for readability
            function_set=('add', 'sub', 'mul', 'div', 'sin', 'cos', 'log') 
        )

    def fit(self, X, y):
        print(f"🔍 Searching for formula for {len(X)} data points...")
        self.model.fit(X, y)
        
        # --- FIX: Manually record feature count to prevent crash ---
        # (Handling both Numpy arrays and Pandas DataFrames)
        if hasattr(X, "shape"):
            self.model.n_features_in_ = X.shape[1]
        else:
            self.model.n_features_in_ = len(X[0])
        # -----------------------------------------------------------
        
        return self.model

    def get_formula(self):
        return str(self.model._program)

    def score(self, X, y):
        return self.model.score(X, y)

# --- TESTING THE ENGINE ---
if __name__ == "__main__":
    # 1. Generate Synthetic Data (Ground Truth: y = X0**2 + sin(X1))
    print("Generating synthetic data...")
    rng = np.random.RandomState(0)
    X_train = rng.uniform(-1, 1, 100).reshape(50, 2) 
    
    # The Hidden Law: Column 0 is squared, Column 1 is passed through Sin
    y_train = X_train[:, 0]**2 + np.sin(X_train[:, 1]) 

    # 2. Initialize Engine
    engine = FormulaExtractor()

    # 3. Run search
    engine.fit(X_train, y_train)

    # 4. Results
    print("\n" + "="*40)
    print("🎉 DISCOVERY COMPLETE")
    print("="*40)
    print(f"True Formula:  y = x0^2 + sin(x1)")
    print(f"Found Formula: {engine.get_formula()}")
    print(f"Accuracy (R^2): {engine.score(X_train, y_train):.4f}")