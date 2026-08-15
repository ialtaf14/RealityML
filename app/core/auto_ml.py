from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingClassifier, GradientBoostingRegressor
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, mean_absolute_error, r2_score
import pandas as pd
import shap

class AutoML:
    def __init__(self):
        self.best_model = None
        self.problem_type = None

    def train(self, df: pd.DataFrame, target_col: str, problem_type: str):
        self.problem_type = problem_type
        
        # Split features and target
        X = df.drop(columns=[target_col])
        y = df[target_col]
        
        # Basic Preprocessing Pipeline
        numeric_features = X.select_dtypes(include=['int64', 'float64']).columns
        categorical_features = X.select_dtypes(include=['object', 'category']).columns

        numeric_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler', StandardScaler())
        ])

        categorical_transformer = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
            ('onehot', OneHotEncoder(handle_unknown='ignore'))
        ])

        preprocessor = ColumnTransformer(
            transformers=[
                ('num', numeric_transformer, numeric_features),
                ('cat', categorical_transformer, categorical_features)
            ])

        # Define Models
        models = {}
        if problem_type == "Classification":
            models = {
                "Logistic Regression": LogisticRegression(max_iter=1000),
                "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
                "Gradient Boosting": GradientBoostingClassifier(random_state=42)
            }
        elif problem_type == "Regression":
            models = {
                "Linear Regression": LinearRegression(),
                "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
                "Gradient Boosting": GradientBoostingRegressor(random_state=42)
            }
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        results = {}
        best_score = -float("inf")
        best_model_name = ""
        
        for name, model in models.items():
            clf = Pipeline(steps=[('preprocessor', preprocessor),
                                  ('classifier', model)])
            clf.fit(X_train, y_train)
            
            score = 0
            metrics = {}
            if problem_type == "Classification":
                score = clf.score(X_test, y_test)
                metrics = {"accuracy": score}
            else:
                y_pred = clf.predict(X_test)
                score = r2_score(y_test, y_pred)
                metrics = {"r2": score, "mae": mean_absolute_error(y_test, y_pred)}
            
            results[name] = metrics
            
            if score > best_score:
                best_score = score
                best_model_name = name
                self.best_model = clf
        
        return {
            "top_model": best_model_name,
            "best_score": best_score,
            "all_results": results
        }
    
    def get_feature_importance(self, df: pd.DataFrame, target_col: str):
        # Uses last trained model or trains a quick one for SHAP
        # Note: SHAP with pipelines is complex, simplifying for this MVP by using the step directly
        if not self.best_model:
            return {"error": "Model not trained yet"}
        
        # This is a simplification. Real extraction from pipeline is harder.
        # Returning generic feature names for now or implementing a robust way if requested.
        # For MVP, we will rely on the tree-based importance if available.
        
        model_step = self.best_model.named_steps['classifier']
        if hasattr(model_step, 'feature_importances_'):
            # It's hard to map back to original feature names after OneHot, but we try
            importances = model_step.feature_importances_
            return importances.tolist()
        
        return "Feature importance not available for this model type."
