import random

class DeploymentReadiness:
    def __init__(self):
        pass

    def check_readiness(self, data_freshness_hours: int, latency_requirement_ms: int):
        score = 100
        risks = []
        
        if data_freshness_hours > 24:
            score -= 10
            risks.append("Data might be stale if updated less than daily.")
        
        if latency_requirement_ms < 50:
            score -= 20
            risks.append("Ultra-low latency (<50ms) requires specialized infrastructure (C++, ONNX). Python API might be too slow.")
            
        return {
            "deployment_score": score,
            "risks": risks
        }

class DriftSimulator:
    def __init__(self):
        pass

    def simulate_drift(self, initial_accuracy: float, months: int = 6):
        # Simulation of performance decay
        # Assumption: 2-5% degradation per month without retraining
        
        decay_curve = []
        current_acc = initial_accuracy
        
        for m in range(1, months + 1):
            decay = random.uniform(0.01, 0.04) * current_acc
            current_acc -= decay
            decay_curve.append({
                "month": m,
                "expected_accuracy": round(current_acc, 3),
                "status": "Safe" if current_acc > (initial_accuracy * 0.9) else "Needs Retraining"
            })
            
        return decay_curve
