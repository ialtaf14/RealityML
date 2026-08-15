import re
from app.models.schemas import BusinessProblemAnalysis

class BusinessIntelligenceEngine:
    def __init__(self):
        pass

    def analyze(self, problem_statement: str) -> BusinessProblemAnalysis:
        raw_text = problem_statement.lower().strip()
        
        problem_type = self._detect_problem_type(raw_text)
        domain = self._detect_domain(raw_text)
        suitability_score, reasoning, score_breakdown = self._calculate_suitability(raw_text, problem_type, domain)
        questions = self._generate_questions(raw_text, problem_type, domain)
        target, metric = self._suggest_target_metric(problem_type, raw_text, domain)
        
        complexity = "Low Complexity"
        if suitability_score < 0.4:
            complexity = "High Risk / Low Feasibility"
        elif "real-time" in raw_text or "sub-second" in raw_text or "streaming" in raw_text:
            complexity = "Medium (Latency & Real-Time Infrastructure Required)"
        elif problem_type == "Forecasting":
            complexity = "Medium (Seasonal & Time-Series Modeling Required)"

        return BusinessProblemAnalysis(
            problem_type=problem_type,
            target_variable_suggestion=target,
            main_metric=metric,
            ml_suitability_score=round(suitability_score, 2),
            score_breakdown=score_breakdown,
            reasoning=reasoning,
            clarifying_questions=questions,
            complexity_warning=complexity
        )

    def _detect_problem_type(self, text: str) -> str:
        # RPA / Non-ML Rule Intent
        if any(x in text for x in ["automate workflow", "copy paste", "data extraction from pdf", "rule-based", "rpa"]):
            return "RPA / Automation (Not ML)"
            
        # Clustering Intent
        if any(x in text for x in ["segmentation", "segment", "cluster", "customer profiles", "cohort analysis", "grouping"]):
            return "Clustering"

        # Classification Indicators (Binary or Categorical Outcomes take precedence)
        classification_keywords = [
            "risk", "readmission", "readmit", "churn", "cancel", "default", "fraud", "failure", "fail", 
            "defect", "attrition", "dropout", "disease", "diagnosis", "mortality", "conversion", "no-show", 
            "spam", "compliance", "breach", "eligibility", "approval", "high-risk", "low-risk", "propensity", 
            "will ", "whether ", "binary", "category", "classify", "categorize", "label", "flag"
        ]
        if any(w in text for w in classification_keywords):
            return "Classification"

        # Time Series / Forecasting Intent (e.g. Sales, Demand, Inventory stock over time)
        if any(x in text for x in ["forecast", "predict future", "time series", "demand forecast", "sales over time", "future sales", "quarterly trend", "over time"]):
            return "Forecasting"
        if "stock" in text or "inventory" in text or "demand" in text:
            return "Forecasting"

        # Regression Indicators (Continuous Quantitative Outcomes across ALL domains)
        regression_keywords = [
            "price", "cost", "value", "amount", "length of stay", "duration", "time to", "days to", 
            "hours", "temperature", "salary", "revenue", "yield", "score", "rating", "distance", 
            "quantity", "volume", "estimate value", "predict price", "how much"
        ]
        if any(w in text for w in regression_keywords):
            return "Regression"

        # Predictive intent fallback
        if any(x in text for x in ["predict", "estimate", "forecast", "assess", "identify", "detect", "determine"]):
            return "Regression"
            
        return "Unknown / Needs Clarification"

    def _detect_domain(self, text: str) -> str:
        if any(w in text for w in ["hospital", "patient", "readmission", "clinical", "diagnosis", "medical", "doctor", "nurse", "lab", "length of stay", "medication", "mortality", "health", "disease"]):
            return "Healthcare & Clinical"
        if any(w in text for w in ["employee", "attrition", "turnover", "hiring", "resume", "hr", "staff", "workforce", "salary"]):
            return "HR & Talent"
        if any(w in text for w in ["equipment", "machine", "sensor", "vibration", "defect", "maintenance", "factory", "yield", "failure", "manufacturing"]):
            return "Manufacturing & Maintenance"
        if any(w in text for w in ["shipment", "delivery", "carrier", "route", "transit", "freight", "logistics", "shipping"]):
            return "Logistics & Supply Chain"
        if any(w in text for w in ["out of stock", "stockout", "inventory", "sku", "reorder", "warehouse", "shelf"]):
            return "Retail & Inventory"
        if any(w in text for w in ["loan", "credit", "borrower", "default", "underwriting", "banking", "finance"]):
            return "Banking & Credit"
        if any(w in text for w in ["churn", "subscriber", "mrr", "saas", "subscription", "user engagement"]):
            return "SaaS & Subscriptions"
        if any(w in text for w in ["house", "property", "rent", "sqft", "real estate"]):
            return "Real Estate"
        if any(w in text for w in ["student", "gpa", "dropout", "exam", "school", "course", "education"]):
            return "Education & EdTech"
            
        return "General Business"

    def _calculate_suitability(self, text: str, problem_type: str, domain: str):
        base_score = 0.50
        score = base_score
        reasoning = []
        score_breakdown = []

        score_breakdown.append(f"Base Supervised Machine Learning Feasibility: +{base_score*100:.0f} pts")

        # Action / Predictive Intent
        action_words = ["predict", "forecast", "estimate", "detect", "classify", "reduce", "identify", "assess", "determine", "evaluate", "flag", "prevent"]
        if any(w in text for w in action_words):
            score += 0.20
            score_breakdown.append("Clear Predictive Action Verb: +20 pts")
            reasoning.append(f"Well-defined predictive objective identified for {domain} domain.")
        else:
            score -= 0.10
            score_breakdown.append("Vague Action Verbs: -10 pts")
            reasoning.append("Statement lacks explicit predictive action verbs.")

        # Domain Feature Specification Richness
        feature_indicators = [
            "based on", "using", "given", "features", "attributes", "including", "data", "history", "records",
            "age", "gender", "tenure", "usage", "price", "location", "diagnosis", "length of stay", "lab results",
            "medication", "sensors", "temperature", "scores", "history", "admissions", "disposition", "distance", "weight"
        ]
        feature_matches = [w for w in feature_indicators if w in text]
        if len(feature_matches) >= 3 or "based on" in text or "using" in text:
            score += 0.15
            score_breakdown.append("Rich Feature & Context Specification: +15 pts")
            reasoning.append("Input provides specific feature variables and domain context.")
        elif any(w in text for w in ["data", "history", "records", "historical"]):
            score += 0.10
            score_breakdown.append("Historical Data Indicator: +10 pts")
        else:
            score += 0.05
            score_breakdown.append("Implicit Data Assumptions: +5 pts")

        # Specific Target Variable Identified
        target_words = ["risk", "readmission", "churn", "default", "price", "sales", "failure", "stockout", "cost", "attrition", "duration"]
        if any(w in text for w in target_words):
            score += 0.10
            score_breakdown.append("Explicit Prediction Target Concept: +10 pts")

        # Disambiguate Financial Random Walk vs Domain Prediction
        financial_stock_terms = ["stock market", "stock price", "stock trading", "shares", "wall street", "crypto", "equity market", "lottery", "gambling", "option trading"]
        inventory_stock_terms = ["out of stock", "stock level", "stockout", "inventory", "warehouse", "reorder", "sku", "retail stock", "product stock", "supply chain"]

        is_financial_stock = any(t in text for t in financial_stock_terms)
        is_inventory_stock = any(t in text for t in inventory_stock_terms)

        if is_financial_stock and not is_inventory_stock:
            score -= 0.60
            score_breakdown.append("Financial Market Random Walk Penalty: -60 pts")
            reasoning.append("Financial market price prediction exhibits strong random-walk characteristics (Efficient Market Hypothesis).")
        elif is_inventory_stock:
            score += 0.05
            score_breakdown.append("Inventory Demand Domain Match: +5 pts")

        # Unrealistic Expectation Check
        if "100%" in text or "perfect" in text or "zero error" in text:
            score -= 0.25
            score_breakdown.append("Unrealistic 100% Accuracy Penalty: -25 pts")
            reasoning.append("Unrealistic expectations of perfection penalize production ML success.")

        if problem_type == "RPA / Automation (Not ML)":
            score = 0.15
            score_breakdown.append("Rule-Based Automation Penalty: Set to 15 pts")
            reasoning.append("This process is better handled by rule-based software automation.")
        elif problem_type == "Unknown / Needs Clarification":
            score -= 0.30
            score_breakdown.append("Vague Problem Scope Penalty: -30 pts")
            reasoning.append("Problem scope requires further clarification before building.")

        score = max(0.05, min(0.98, score))

        if not reasoning:
            reasoning.append(f"Problem statement aligns well with supervised Machine Learning in {domain}.")

        return score, reasoning, score_breakdown

    def _generate_questions(self, text: str, problem_type: str, domain: str) -> list[str]:
        questions = []
        if not any(w in text for w in ["data", "history", "records", "database"]):
            questions.append("How many historical rows/records of data are available?")

        if domain == "Healthcare & Clinical":
            questions.append("Are patient records anonymized and HIPAA / privacy compliant?")
            questions.append("What is the cost/clinical risk of a false negative (missing a high-risk patient)?")
        elif domain == "HR & Talent":
            questions.append("Are employee features compliant with anti-discrimination employment laws?")
            questions.append("What exit survey or engagement signals are captured in historical data?")
        elif domain == "Manufacturing & Maintenance":
            questions.append("What is the sampling frequency of machine sensor telemetries?")
            questions.append("Are equipment failure events explicitly timestamped in logs?")
        elif domain == "Retail & Inventory":
            questions.append("What is the lead time required for supplier reordering?")
            questions.append("Are promotions and seasonal holidays tracked alongside inventory?")
        elif problem_type == "Classification":
            questions.append("Is your historical training data already labeled with ground truth?")
            questions.append("What is the relative business cost of a false positive vs false negative?")
        elif problem_type == "Forecasting":
            questions.append("What is the time granularity of data collection (hourly, daily, weekly)?")
        else:
            questions.append("What key feature variables correlate most strongly with the target outcome?")

        questions.append("What is the current manual or baseline rule accuracy?")
        return questions

    def _suggest_target_metric(self, problem_type: str, text: str, domain: str):
        # Domain-aware target and metric suggestions for ANY domain
        if domain == "Healthcare & Clinical":
            if "readmission" in text or "readmit" in text:
                return "30Day_Hospital_Readmission_Flag (0/1)", "ROC-AUC & Sensitivity (Recall @ 90%)"
            if "stay" in text:
                return "Expected_Length_Of_Stay_Days", "RMSE & MAE (Days)"
            return "Patient_Clinical_Outcome_Risk (0/1)", "ROC-AUC & F1-Score"

        if domain == "HR & Talent":
            return "Employee_Attrition_Flag (0/1)", "ROC-AUC & Precision @ Top 10%"

        if domain == "Manufacturing & Maintenance":
            return "Equipment_Failure_Next_7Days (0/1)", "Recall (Minimize Unexpected Downtime)"

        if domain == "Logistics & Supply Chain":
            return "Delivery_Transit_Duration_Hours", "RMSE & MAE (Hours)"

        if domain == "Retail & Inventory":
            return "Days_Until_Stockout / Reorder_Qty", "MAPE (Mean Abs Pct Error) & Service Level %"

        if domain == "Banking & Credit":
            return "Loan_Default_Status (0/1)", "KS-Statistic & ROC-AUC"

        if domain == "SaaS & Subscriptions":
            return "Will_Churn_30Days (0/1)", "ROC-AUC & F1-Score"

        if domain == "Real Estate":
            return "Target_Property_Price_USD", "RMSE & MAE"

        if problem_type == "Classification":
            return "Target_Class_Label (0/1)", "ROC-AUC & F1-Score"
        if problem_type == "Regression":
            return "Continuous_Target_Value", "RMSE & MAE"
        if problem_type == "Forecasting":
            return "Future_Period_Value", "MAPE & MASE"

        return "Target_Variable", "Standard Accuracy / Loss"
