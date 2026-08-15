from fpdf import FPDF
import pandas as pd
from datetime import datetime
import io

def sanitize_pdf_text(text: str) -> str:
    if not text:
        return ""
    # Strip non-latin-1 characters to avoid FPDF font encoding issues
    return text.encode('latin-1', 'ignore').decode('latin-1')

class ReportGenerator:
    def __init__(self):
        pass

    def generate_report(self, business_analysis, data_analysis, reality_analysis) -> bytes:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.set_margins(15, 15, 15)
        
        # --- HEADER ---
        pdf.set_font("Helvetica", "B", 18)
        pdf.cell(0, 10, "NovaReality: AI Feasibility & Executive Report", ln=True, align="C")
        
        pdf.set_font("Helvetica", "I", 10)
        pdf.cell(0, 8, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True, align="C")
        pdf.ln(4)
        
        # --- OVERALL INDEX SUMMARY ---
        biz_score = (business_analysis.ml_suitability_score * 100) if business_analysis else 0.0
        data_score = data_analysis['score'] if data_analysis else 0.0
        
        has_reality = reality_analysis and "error" not in reality_analysis
        reality_score = 0.0
        if has_reality:
            sig = reality_analysis.get('signal_strength', 'Moderate')
            reality_score = 90.0 if sig == 'Strong' else 65.0 if sig == 'Moderate' else 30.0

        if has_reality:
            overall_index = (biz_score * 0.35) + (data_score * 0.35) + (reality_score * 0.30)
            formula_str = "Formula: (Business 35%) + (Data Quality 35%) + (Model Reality Signal 30%)"
        else:
            overall_index = (biz_score * 0.40) + (data_score * 0.60)
            formula_str = "Formula: (Business 40%) + (Data Quality 60%) [Step 3 Reality Check Pending]"

        pdf.set_font("Helvetica", "B", 13)
        pdf.set_fill_color(15, 23, 42)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 9, f"  Overall NovaReality Index: {overall_index:.1f} / 100", ln=True, fill=True)
        pdf.set_font("Helvetica", "I", 9)
        pdf.cell(0, 6, f"  {formula_str}", ln=True, fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(6)

        # --- SECTION 1: BUSINESS FEASIBILITY ---
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_fill_color(99, 102, 241)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 8, "  1. Business Feasibility Analysis", ln=True, fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(3)
        
        pdf.set_font("Helvetica", "", 10)
        if business_analysis:
            pdf.cell(0, 6, sanitize_pdf_text(f"Problem Type: {business_analysis.problem_type}"), ln=True)
            pdf.cell(0, 6, f"Suitability Score: {biz_score:.1f}/100", ln=True)
            pdf.cell(0, 6, sanitize_pdf_text(f"Suggested Target Variable: {business_analysis.target_variable_suggestion}"), ln=True)
            pdf.cell(0, 6, sanitize_pdf_text(f"Primary Evaluation Metric: {business_analysis.main_metric}"), ln=True)
            pdf.ln(2)
            if hasattr(business_analysis, 'score_breakdown') and business_analysis.score_breakdown:
                pdf.set_font("Helvetica", "B", 9)
                pdf.cell(0, 5, "Score Breakdown:", ln=True)
                pdf.set_font("Helvetica", "", 9)
                for item in business_analysis.score_breakdown:
                    pdf.cell(0, 5, sanitize_pdf_text(f"  * {item}"), ln=True)
        else:
            pdf.cell(0, 6, "Business analysis not performed yet.", ln=True)
        pdf.ln(4)

        # --- SECTION 2: DATA HEALTH ---
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_fill_color(168, 85, 247)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 8, "  2. Data Health & Risk Assessment", ln=True, fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(3)
        
        pdf.set_font("Helvetica", "", 10)
        if data_analysis:
            pdf.cell(0, 6, sanitize_pdf_text(f"Data Health Score: {data_score:.1f}/100 ({data_analysis['risk_level']} Risk)"), ln=True)
            pdf.cell(0, 6, f"Dataset Dimensions: {data_analysis['details']['rows']} rows | {data_analysis['details']['columns']} columns", ln=True)
            pdf.cell(0, 6, f"Total Missing Cell %: {data_analysis['details'].get('total_missing_pct', 0.0)}%", ln=True)
            pdf.cell(0, 6, f"Duplicate Rows Detected: {data_analysis['details']['duplicates_count']}", ln=True)
            
            risks = data_analysis['details']['sensitive_columns_detected']
            if risks:
                pdf.set_text_color(220, 38, 38)
                pdf.cell(0, 6, sanitize_pdf_text(f"[WARNING] Sensitive / Bias Columns Detected: {', '.join(risks)}"), ln=True)
                pdf.set_text_color(0, 0, 0)
        else:
            pdf.cell(0, 6, "Data health analysis not performed yet.", ln=True)
        pdf.ln(4)
        
        # --- SECTION 3: REALITY CHECK ---
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_fill_color(14, 165, 233)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 8, "  3. Signal-to-Noise Reality Estimator", ln=True, fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(3)
        
        pdf.set_font("Helvetica", "", 10)
        if has_reality:
            pdf.cell(0, 6, sanitize_pdf_text(f"Signal Strength: {reality_analysis.get('signal_strength', 'N/A')}"), ln=True)
            pdf.cell(0, 6, sanitize_pdf_text(f"Strategic Recommendation: {reality_analysis.get('recommendation', 'N/A')}"), ln=True)
            
            baseline = reality_analysis.get('baseline_accuracy', reality_analysis.get('baseline_mae', 0))
            complex_mod = reality_analysis.get('complex_model_accuracy', reality_analysis.get('complex_model_mae', 0))
            metric = reality_analysis.get('metric', 'Metric')
            
            pdf.cell(0, 6, sanitize_pdf_text(f"Baseline Performance ({metric}): {baseline} | Complex Model: {complex_mod}"), ln=True)
        else:
            pdf.cell(0, 6, "Reality estimation not performed yet.", ln=True)
            
        pdf.ln(4)

        # --- SECTION 4: SPECIFIC ACTIONABLE GUIDANCE ---
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_fill_color(16, 185, 129)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 8, "  4. Specific Action Items & Next Steps", ln=True, fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(3)

        pdf.set_font("Helvetica", "", 9)
        actions = []
        if biz_score < 60:
            actions.append("Refine problem statement with explicit action verbs and clear numerical target variable.")
        if data_analysis:
            rows = data_analysis['details']['rows']
            if rows < 500:
                actions.append(f"Collect more data samples (current: {rows} rows, recommended minimum: 1,000+).")
            missing_cols = data_analysis['details'].get('missing_columns_critical', [])
            if missing_cols:
                actions.append(f"Impute or drop columns with >30% missing data: {', '.join(missing_cols)}.")
            if data_analysis['details']['duplicates_count'] > 0:
                actions.append(f"Remove {data_analysis['details']['duplicates_count']} duplicate records prior to model training.")
        if has_reality:
            if reality_analysis.get('signal_strength') == 'Weak':
                actions.append("Feature engineering required: Baseline model matches complex model performance.")
            elif reality_analysis.get('overfitting_risk', 0) > 0.15:
                actions.append("High overfitting risk detected: Apply regularization or reduce tree max-depth.")
                
        if not actions:
            actions.append("All checks passed cleanly! Proceed to model prototyping & feature pipeline construction.")
            
        for a in actions:
            pdf.cell(0, 5, sanitize_pdf_text(f"  * {a}"), ln=True)

        # --- FOOTER ---
        pdf.set_y(-25)
        pdf.set_font("Helvetica", "I", 8)
        pdf.cell(0, 10, "Generated by NovaReality - AI Decisions before Data Science.", align="C")
        
        return bytes(pdf.output())
