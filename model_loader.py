import joblib
import numpy as np
import pandas as pd

class ModelHandler:
    def __init__(self, model_file):
        """
        Loads a scikit-learn model from a .pkl file.
        """
        try:
            self.model = joblib.load(model_file)
        except Exception as e:
            raise ValueError(f"Could not load model: {e}")

    def infer_feature_count(self):
        """
        Tries to guess how many inputs (features) the model expects.
        """
        # Scikit-learn models usually store this attribute
        if hasattr(self.model, "n_features_in_"):
            return self.model.n_features_in_
        
        # If not, we might have to ask the user (defaulting to 2 for now)
        return None 

    def generate_probe_data(self, n_features, n_samples=200):
        """
        Generates random 'Probe Data' to test the black box.
        We assume standard normalized data (-3 to 3) for now.
        """
        rng = np.random.RandomState(42)
        # Generate random inputs
        X_probe = rng.uniform(-3, 3, (n_samples, n_features))
        
        # Ask the Black Box for predictions
        try:
            y_probe = self.model.predict(X_probe)
        except Exception as e:
            raise ValueError(f"Model failed to predict on probe data: {e}")
            
        return X_probe, y_probe

# --- TEST CODE ---
if __name__ == "__main__":
    # We can't easily test this without a saved model, 
    # but this structure is correct.
    pass