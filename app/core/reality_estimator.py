from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer
import pandas as pd
import numpy as np

class RealityEstimator:
    def __init__(self):
        pass

    def estimate_reality(self, df: pd.DataFrame, target_col: str, problem_type: str):
        try:
            if df is None or df.empty:
                return {"error": "Dataset is empty."}
                
            if target_col not in df.columns:
                return {"error": f"Target column '{target_col}' not found in dataset."}

            # Drop missing values only in target column
            df_work = df.dropna(subset=[target_col]).copy()
            if len(df_work) < 20:
                return {"error": f"Not enough rows ({len(df_work)}) with valid '{target_col}' to evaluate models."}

            X = df_work.drop(columns=[target_col])
            y = df_work[target_col]

            if problem_type == "Regression":
                # Ensure numeric target
                if not pd.api.types.is_numeric_dtype(y):
                    y_converted = pd.to_numeric(y, errors='coerce')
                    valid_idx = y_converted.notna()
                    if valid_idx.sum() < 20:
                        return {"error": f"Target '{target_col}' contains non-numeric data unsuitable for Regression."}
                    X = X[valid_idx]
                    y = y_converted[valid_idx]
            else:
                # Classification target encoding if needed
                if y.dtype == 'object' or not pd.api.types.is_numeric_dtype(y):
                    y = LabelEncoder().fit_transform(y.astype(str))
                
                # Verify at least 2 unique classes
                n_classes = len(np.unique(y))
                if n_classes < 2:
                    return {"error": f"Target '{target_col}' has only 1 unique class ({np.unique(y)[0]}). Classification requires at least 2 classes."}

            # Feature Encoding & Simple Imputation
            X_encoded = pd.DataFrame()
            for col in X.columns:
                col_data = X[col]
                if pd.api.types.is_numeric_dtype(col_data):
                    X_encoded[col] = col_data.fillna(col_data.median() if not np.isnan(col_data.median()) else 0)
                else:
                    encoded_col = LabelEncoder().fit_transform(col_data.astype(str).fillna("missing"))
                    X_encoded[col] = encoded_col

            if X_encoded.shape[1] == 0:
                return {"error": "No feature columns available to train models."}

            X_train, X_test, y_train, y_test = train_test_split(
                X_encoded, y, test_size=0.2, random_state=42
            )

            results = {}
            
            if problem_type == "Classification":
                # Baseline
                dummy = DummyClassifier(strategy="most_frequent")
                dummy.fit(X_train, y_train)
                baseline = dummy.score(X_test, y_test)
                
                # Simple Linear
                linear = LogisticRegression(max_iter=500)
                linear.fit(X_train, y_train)
                linear_score = linear.score(X_test, y_test)
                
                # Complex (Random Forest)
                rf = RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42)
                rf.fit(X_train, y_train)
                rf_train = rf.score(X_train, y_train)
                rf_test = rf.score(X_test, y_test)
                
                overfit_risk = max(0.0, float(rf_train - rf_test))
                
                results = {
                    "baseline_accuracy": round(float(baseline), 3),
                    "simple_model_accuracy": round(float(linear_score), 3),
                    "complex_model_accuracy": round(float(rf_test), 3),
                    "overfitting_risk": round(float(overfit_risk), 3),
                    "metric": "Accuracy"
                }
                
            elif problem_type == "Regression":
                # Baseline
                dummy = DummyRegressor(strategy="mean")
                dummy.fit(X_train, y_train)
                baseline = mean_absolute_error(y_test, dummy.predict(X_test))
                
                # Simple Linear
                linear = LinearRegression()
                linear.fit(X_train, y_train)
                linear_score = mean_absolute_error(y_test, linear.predict(X_test))
                
                # Complex
                rf = RandomForestRegressor(n_estimators=50, max_depth=5, random_state=42)
                rf.fit(X_train, y_train)
                rf_train = mean_absolute_error(y_train, rf.predict(X_train))
                rf_test = mean_absolute_error(y_test, rf.predict(X_test))
                
                overfit_risk = max(0.0, float((rf_test - rf_train) / (rf_test + 1e-9)))
                
                results = {
                    "baseline_mae": round(float(baseline), 3),
                    "simple_model_mae": round(float(linear_score), 3),
                    "complex_model_mae": round(float(rf_test), 3),
                    "overfitting_risk": round(float(overfit_risk), 3),
                    "metric": "MAE"
                }
                
            # Signal-to-Noise Interpretation
            signal = 0.0
            if "accuracy" in results.get("metric", "").lower():
                signal = results["complex_model_accuracy"] - results["baseline_accuracy"]
            else: # MAE
                signal = (results["baseline_mae"] - results["complex_model_mae"]) / (results["baseline_mae"] + 1e-9)

            recommendation = ""
            if signal < 0.05:
                recommendation = "🚫 NO ML RECOMMENDED. The data has no signal stronger than the baseline."
            elif results.get("overfitting_risk", 0) > 0.20:
                recommendation = "⚠️ HIGH OVERFITTING RISK. Collect more data or reduce model complexity."
            elif (results.get("complex_model_accuracy", 0) - results.get("simple_model_accuracy", 0) < 0.02) if "accuracy" in results.get("metric", "").lower() else (results.get("simple_model_mae", 0) - results.get("complex_model_mae", 0) < 0.02 * results.get("baseline_mae", 1)):
                recommendation = "⚡ USE SIMPLE LINEAR MODEL. Complex models provide negligible gain."
            else:
                recommendation = "🚀 PROCEED WITH ML. Strong signal detected for Random Forest / XGBoost."

            results["recommendation"] = recommendation
            results["signal_strength"] = "Weak" if signal < 0.1 else "Strong" if signal > 0.3 else "Moderate"
            
            return results
        except Exception as e:
            return {"error": f"Error running reality check: {str(e)}"}
