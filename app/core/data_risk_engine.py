import pandas as pd
import numpy as np
from io import StringIO, BytesIO

class DataRiskEngine:
    def __init__(self):
        pass
    
    def analyze_file(self, file_content: bytes, filename: str):
        try:
            filename_lower = filename.lower()
            if filename_lower.endswith('.csv'):
                try:
                    df = pd.read_csv(StringIO(file_content.decode('utf-8')))
                except UnicodeDecodeError:
                    df = pd.read_csv(StringIO(file_content.decode('latin-1')))
            elif filename_lower.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(BytesIO(file_content))
            else:
                return {"error": "Unsupported file format. Please upload a CSV or Excel file."}
            
            return self.analyze_dataframe(df)
        except Exception as e:
            return {"error": f"Failed to parse file: {str(e)}"}

    def analyze_dataframe(self, df: pd.DataFrame):
        if df is None or df.empty:
            return {
                "score": 0.0,
                "risk_level": "Critical",
                "error": "Empty or invalid dataset",
                "details": {
                    "rows": 0,
                    "columns": 0,
                    "total_missing_pct": 100.0,
                    "missing_by_column": {},
                    "missing_columns_critical": [],
                    "duplicates_count": 0,
                    "sensitive_columns_detected": [],
                    "dtypes": {}
                }
            }

        n_rows, n_cols = df.shape
        missing_counts = df.isnull().sum()
        missing_stats = df.isnull().mean()
        total_missing_cells = missing_counts.sum()
        total_missing_pct = float(total_missing_cells / (n_rows * n_cols) * 100) if (n_rows * n_cols) > 0 else 0.0
        
        missing_by_col = {col: int(cnt) for col, cnt in missing_counts.items() if cnt > 0}
        high_missing_cols = missing_stats[missing_stats > 0.3].index.tolist()
        
        # Duplicate detection (full row duplicates + ID key duplicates)
        full_duplicates = int(df.duplicated().sum())
        
        id_cols = [c for c in df.columns if c.lower() in ['id', 'customer_id', 'user_id', 'account_id', 'transaction_id'] or c.lower().endswith('_id')]
        key_duplicates = 0
        if id_cols:
            key_duplicates = int(df.duplicated(subset=[id_cols[0]]).sum())
        
        total_duplicates = max(full_duplicates, key_duplicates)
        
        # Bias / Sensitive data check
        sensitive_keywords = ['gender', 'race', 'ethnicity', 'religion', 'age', 'salary', 'income', 'ssn', 'zip']
        sensitive_cols = [col for col in df.columns if any(s in col.lower() for s in sensitive_keywords)]
        
        # Health Score Calculation
        score = 100.0
        
        # Penalties
        if n_rows < 50:
            score -= 40.0  # Extremely small for ML
        elif n_rows < 500:
            score -= 20.0
        elif n_rows < 1000:
            score -= 10.0
        
        # Missing values penalty
        if n_cols > 0:
            missing_impact = (len(high_missing_cols) / n_cols) * 30.0
            score -= missing_impact
            score -= min(15.0, total_missing_pct * 0.5)
        
        # Duplicates penalty
        dup_ratio = total_duplicates / n_rows if n_rows > 0 else 0
        if dup_ratio > 0.1:
            score -= 25.0
        elif dup_ratio > 0.01:
            score -= 10.0
        
        # Bias risk penalty
        if sensitive_cols:
            score -= min(20.0, 5.0 * len(sensitive_cols))
        
        # Cap score
        score = max(0.0, min(100.0, score))
        
        risk_level = "Low"
        if score < 50:
            risk_level = "Critical"
        elif score < 75:
            risk_level = "High"
        elif score < 90:
            risk_level = "Medium"

        return {
            "score": round(score, 1),
            "risk_level": risk_level,
            "details": {
                "rows": n_rows,
                "columns": n_cols,
                "total_missing_pct": round(total_missing_pct, 1),
                "missing_by_column": missing_by_col,
                "missing_columns_critical": high_missing_cols,
                "duplicates_count": total_duplicates,
                "full_duplicates_count": full_duplicates,
                "key_duplicates_count": key_duplicates,
                "sensitive_columns_detected": sensitive_cols,
                "dtypes": {str(k): str(v) for k, v in df.dtypes.items()}
            }
        }
