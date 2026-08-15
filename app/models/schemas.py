from pydantic import BaseModel
from typing import List, Optional, Dict

class BusinessProblemRequest(BaseModel):
    problem_statement: str
    context: Optional[str] = None

class BusinessProblemAnalysis(BaseModel):
    problem_type: str  # Classification, Regression, Forecasting, Clustering, or NOT_ML
    target_variable_suggestion: str
    main_metric: str
    ml_suitability_score: float  # 0.0 to 1.0
    score_breakdown: List[str] = []
    reasoning: List[str]
    clarifying_questions: List[str]
    complexity_warning: str
