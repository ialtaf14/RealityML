from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
from app.models.schemas import BusinessProblemAnalysis, BusinessProblemRequest
from app.core.business_intelligence import BusinessIntelligenceEngine
from app.core.data_risk_engine import DataRiskEngine
from app.core.reality_estimator import RealityEstimator
from app.core.auto_ml import AutoML
from app.core.deployment import DeploymentReadiness, DriftSimulator
import pandas as pd
from io import StringIO

router = APIRouter()

# Initialize Engines
biz_engine = BusinessIntelligenceEngine()
risk_engine = DataRiskEngine()
reality_engine = RealityEstimator()
deployment_engine = DeploymentReadiness()
drift_engine = DriftSimulator()

@router.post("/analyze-problem", response_model=BusinessProblemAnalysis)
async def analyze_problem(request: BusinessProblemRequest):
    return biz_engine.analyze(request.problem_statement)

@router.post("/analyze-data")
async def analyze_data(file: UploadFile = File(...)):
    content = await file.read()
    return risk_engine.analyze_file(content, file.filename)

@router.post("/estimate-reality")
async def estimate_reality(file: UploadFile = File(...), target_col: str = Form(...), problem_type: str = Form(...)):
    content = await file.read()
    if file.filename.endswith('.csv'):
        df = pd.read_csv(StringIO(content.decode('utf-8')))
    else:
        raise HTTPException(status_code=400, detail="Only CSV supported for reality check")
        
    return reality_engine.estimate_reality(df, target_col, problem_type)

@router.post("/simulate-drift")
async def simulate_drift(accuracy: float):
    return drift_engine.simulate_drift(accuracy)
