import pandas as pd
import numpy as np
import random

class RealEstateGenerator:
    def __init__(self):
        self.locations = {
            "Mumbai": ["Andheri", "Bandra", "Juhu", "Powai", "Goregaon"],
            "Gurgaon": ["Sector 57", "Cyber City", "Golf Course Rd", "Sohna Rd"],
            "Bangalore": ["Indiranagar", "Koramangala", "Whitefield", "Hebbal"]
        }
        self.base_prices = {
            "Mumbai": 18000,
            "Gurgaon": 11000,
            "Bangalore": 9000
        }

    def generate_real_estate(self, n_samples=1000) -> pd.DataFrame:
        data = []
        for _ in range(n_samples):
            city = random.choice(list(self.locations.keys()))
            area = random.choice(self.locations[city])
            loc_str = f"{city}-{area}"
            
            # Area (sqft)
            area_sqft = int(np.random.triangular(800, 1500, 5000))
            
            # Features
            bedrooms = random.choices([1, 2, 3, 4, 5], weights=[0.1, 0.4, 0.4, 0.08, 0.02])[0]
            total_floors = random.randint(4, 50)
            floor_num = random.randint(1, total_floors)
            
            # Condition (1-5)
            condition = random.choices([1, 2, 3, 4, 5], weights=[0.05, 0.1, 0.3, 0.4, 0.15])[0]
            
            # Amenities
            metro_dist = round(random.uniform(0.1, 15.0), 1)
            parking = 1 if random.random() > 0.3 else 0
            lift = 1 if total_floors > 3 else 0
            facing = random.choice(["North", "East", "South", "West"])
            
            # Date
            year = random.choice([2023, 2024, 2025])
            quarter = random.randint(1, 4)
            
            # Price Calculation
            base = self.base_prices[city] * random.uniform(0.8, 1.2)
            if "Bandra" in area or "Juhu" in area or "Golf Course" in area: base *= 1.5
            if condition >= 4: base *= 1.15
            if metro_dist < 2.0: base *= 1.1
            if floor_num > 20: base *= 1.1
            if parking: base *= 1.05
            
            price_sqft = int(base)
            total_price = price_sqft * area_sqft * random.uniform(0.95, 1.05)
            
            data.append({
                "Location_Area": loc_str,
                "Area_sqft": area_sqft,
                "Price": int(total_price),
                "Price_per_sqft": int(total_price / area_sqft),
                "Property_Condition_Score": condition,
                "Bedrooms": bedrooms,
                "Floor_Number": floor_num,
                "Total_Floors": total_floors,
                "Distance_to_Metro_km": metro_dist,
                "Parking_Available": parking,
                "Lift_Available": lift,
                "Facing": facing,
                "Year_of_Sale": year,
                "Quarter_of_Sale": quarter
            })
        return pd.DataFrame(data)

    def generate_customer_churn(self, n_samples=1000) -> pd.DataFrame:
        data = []
        
        # Hardcoded accurate City to Region Mapping
        city_region_map = {
            "Bangalore": "South",
            "Mumbai": "West",
            "New York": "East",
            "Berlin": "Central Europe",
            "Tokyo": "Asia-Pacific"
        }
        
        for i in range(n_samples):
            # --- A. Customer Profile (Logical Consistency Constraints) ---
            cust_id = 1000000 + i
            gender = random.choice(['Male', 'Female', 'Non-binary'])
            city = random.choice(list(city_region_map.keys()))
            region = city_region_map[city]
            
            segment = random.choice(['Student', 'Professional', 'Business', 'Retiree'])
            
            if segment == 'Student':
                age = random.randint(18, 24)
                acc_type = 'Basic'
                income_bracket = 'Low'
            elif segment == 'Retiree':
                age = random.randint(60, 80)
                acc_type = random.choice(['Basic', 'Premium'])
                income_bracket = random.choice(['Medium', 'High'])
            elif segment == 'Business':
                age = random.randint(28, 65)
                acc_type = random.choice(['Premium', 'Enterprise'])
                income_bracket = random.choice(['High', 'Ultra-High'])
            else: # Professional
                age = random.randint(23, 58)
                acc_type = random.choice(['Basic', 'Premium', 'Enterprise'])
                income_bracket = random.choice(['Medium', 'High'])
                
            channel = random.choice(['Organic', 'Referral', 'Ads', 'Social_Media'])
            
            # --- B. Tenure & Contract ---
            tenure_months = random.randint(1, 120)
            contract_type = random.choice(['Month-to-Month', '1 Year', '2 Year'])
            contract_days = random.randint(-15, 730)
            renewal_days = contract_days
            auto_renew = 1 if random.random() > 0.3 else 0
            last_plan_change = 1 if random.random() > 0.8 else 0
            plan_upgrades = random.choices([0, 1, 2], weights=[0.7, 0.2, 0.1])[0]
            plan_downgrades = random.choices([0, 1], weights=[0.9, 0.1])[0]
            plan_price = 9.99 if acc_type == 'Basic' else 49.99 if acc_type == 'Premium' else 149.99
            price_increase = 1 if random.random() > 0.7 else 0
            
            # --- C. Usage Behavior ---
            monthly_usage = round(np.random.normal(50, 20), 1); monthly_usage = max(0, monthly_usage)
            daily_usage = round(monthly_usage / 30 * 60, 1) # mins
            peak_hours = random.choice(['Morning', 'Afternoon', 'Evening', 'Night'])
            usage_drop = int(np.random.normal(5, 15)) # % drop
            usage_var = round(random.uniform(0.1, 0.9), 2)
            days_active = random.randint(1, 30)
            last_login = random.randint(0, 45)
            session_duration = round(np.random.exponential(10), 1) + 1
            sessions_week = random.randint(0, 50)
            feat_usage_count = random.randint(5, 50)
            feat_adoption = round(feat_usage_count / 50 * 100, 1)
            inactive_streak = random.randint(0, 10)
            weekend_ratio = round(random.uniform(0, 0.5), 2)
            night_ratio = round(random.uniform(0, 0.3), 2)
            devices = random.randint(1, 5)
            
            # --- D. Engagement ---
            email_open = round(random.uniform(0.05, 0.8), 2)
            email_click = round(email_open * random.uniform(0.1, 0.5), 2)
            push_sent = random.randint(5, 50)
            push_click = int(push_sent * random.uniform(0.01, 0.2))
            sms_resp = round(random.uniform(0, 0.3), 2)
            in_app_view = random.randint(0, 100)
            marketing_resp = 1 if random.random() > 0.9 else 0
            survey_count = random.choices([0, 1, 2], weights=[0.8, 0.15, 0.05])[0]
            feedback = 1 if survey_count > 0 else 0
            referrals = random.choices([0, 1, 2, 5], weights=[0.8, 0.1, 0.05, 0.05])[0]
            
            # --- E. Support ---
            tickets_3m = random.choices([0, 1, 2, 5], weights=[0.6, 0.2, 0.1, 0.1])[0]
            unresolved = random.randint(0, tickets_3m)
            supp_resp_time = round(np.random.exponential(12), 1) # hours
            complaint_score = random.choices([1,2,3,4,5], weights=[0.4, 0.25, 0.2, 0.1, 0.05])[0]
            escalation = 1 if complaint_score == 5 else 0
            supp_channel = random.choice(['Chat', 'Email', 'Phone'])
            repeat_issue = 1 if unresolved > 0 else 0
            res_time = round(random.uniform(1, 72), 1)
            neg_feedback = random.randint(0, 5)
            supp_sat_score = random.randint(1, 5) if tickets_3m > 0 else 5
            
            # --- F. Billing ---
            monthly_charge = plan_price + random.uniform(0, 20)
            total_rev = round(monthly_charge * tenure_months, 2)
            pay_method = random.choice(['Credit Card', 'PayPal', 'Bank Transfer'])
            pay_delays = random.randint(0, 5)
            pay_failures = random.randint(0, 3)
            autopay = 1 if random.random() > 0.4 else 0
            autopay_disabled = 1 if (autopay == 0 and random.random() > 0.8) else 0
            balance = round(random.uniform(0, 200), 2)
            refunds = 1 if random.random() > 0.95 else 0
            discount_3m = 1 if random.random() > 0.8 else 0
            
            # --- G. Service Quality ---
            crashes = random.randint(0, 5)
            outage_hrs = round(random.uniform(0, 10), 1)
            load_time = round(random.uniform(0.5, 4.0), 1)
            error_rate = round(random.uniform(0, 5), 1)
            downtime_incidents = random.randint(0, 3)
            bugs = random.randint(0, 5)
            sla_breach = 1 if outage_hrs > 5 else 0
            qos = random.randint(60, 100)
            perf_deg = 1 if load_time > 3.0 else 0
            ver_update_issue = 1 if crashes > 3 else 0
            
            # --- H. Competition & Risk ---
            comp_seen = 1 if random.random() > 0.7 else 0
            price_comp = 1 if random.random() > 0.6 else 0
            cancel_visits = random.randint(0, 3)
            unsubscribe = 1 if random.random() > 0.9 else 0
            churn_risk_score = random.randint(0, 100)
            neg_social = 1 if complaint_score == 5 else 0
            listing_rating = random.randint(1, 5)
            sent_score = round(random.uniform(-1, 1), 2)
            intent_leave = 1 if cancel_visits > 0 else 0
            retention_offer = 1 if intent_leave == 1 else 0
            
            # --- I. Satisfaction ---
            nps = random.randint(0, 10)
            csat = random.randint(1, 5)
            loyalty_pts = random.randint(0, 10000)
            rewards = random.randint(0, 10)
            tier = random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'])
            anniversary = 1 if tenure_months % 12 == 0 else 0
            personalization = random.randint(0, 100)
            trust = random.randint(0, 100)
            affinity = random.randint(0, 100)
            retent_prob = round(random.uniform(0, 1), 2)
            clv = round(total_rev * 1.5, 2)
            
            # --- J. Time & Target ---
            year = 2025
            month = random.randint(1, 12)
            quarter = (month - 1) // 3 + 1
            week = random.randint(1, 52)
            
            # Calculation of Churn Label
            score = 0
            if nps <= 6: score += 3
            if complaint_score >= 4: score += 2
            if last_login > 14: score += 2
            if cancel_visits > 0: score += 4
            if pay_failures > 0: score += 2
            if crashes > 2: score += 2
            if price_increase == 1: score += 1
            if contract_type == 'Month-to-Month': score += 1
            if comp_seen == 1: score += 1
            
            if tenure_months > 24: score -= 2
            if autopay == 1: score -= 1
            if sent_score > 0.5: score -= 2
            if supp_sat_score >= 4: score -= 1
            if tier == 'Platinum': score -= 2
            
            churn_target = 1 if (score + random.normalvariate(0, 2)) > 5 else 0
            
            row = {
                "Customer_ID": cust_id, "Age": age, "Gender": gender, "Location_City": city, "Location_Region": region,
                "Account_Type": acc_type, "Customer_Segment": segment, "Signup_Channel": channel, 
                "Income_Bracket": income_bracket, "Customer_Lifetime_Value": clv,
                "Tenure_Months": tenure_months, "Contract_Type": contract_type, "Contract_Remaining_Days": contract_days,
                "Contract_Renewal_Due_Days": renewal_days, "Auto_Renew_Enabled": auto_renew, "Last_Plan_Change": last_plan_change,
                "Plan_Upgrade_Count": plan_upgrades, "Plan_Downgrade_Count": plan_downgrades, "Plan_Price": plan_price,
                "Plan_Price_Increase_Last_6M": price_increase,
                "Monthly_Usage_Hours": monthly_usage, "Avg_Daily_Usage_Min": daily_usage, "Peak_Usage_Hours": peak_hours,
                "Usage_Drop_Percentage_30D": usage_drop, "Usage_Variance": usage_var, "Days_Active_Last_30D": days_active,
                "Last_Login_Days_Ago": last_login, "Avg_Session_Duration_Min": session_duration, "Sessions_Per_Week": sessions_week,
                "Feature_Usage_Count": feat_usage_count, "Feature_Adoption_Rate": feat_adoption, "Inactive_Days_Streak": inactive_streak,
                "Weekend_Usage_Ratio": weekend_ratio, "Night_Usage_Ratio": night_ratio, "Device_Count": devices,
                "Email_Open_Rate": email_open, "Email_Click_Rate": email_click, "Push_Notifications_Received_30D": push_sent,
                "Push_Notification_Clicks_30D": push_click, "SMS_Response_Rate": sms_resp, "In_App_Messages_Viewed": in_app_view,
                "Marketing_Campaign_Response": marketing_resp, "Survey_Response_Count": survey_count, "Feedback_Submitted": feedback,
                "Referral_Count": referrals,
                "Support_Tickets_Last_3M": tickets_3m, "Tickets_Unresolved_Count": unresolved, "Avg_Support_Response_Time_Hours": supp_resp_time,
                "Customer_Complaint_Score": complaint_score, "Escalation_Flag": escalation, "Support_Channel_Used": supp_channel,
                "Repeat_Issue_Flag": repeat_issue, "Complaint_Resolution_Time_Hours": res_time, "Negative_Feedback_Count": neg_feedback,
                "Support_Satisfaction_Score": supp_sat_score,
                "Monthly_Charges": round(monthly_charge, 2), "Total_Revenue_To_Date": total_rev, "Payment_Method": pay_method,
                "Payment_Delays_Last_6M": pay_delays, "Payment_Failure_Count_6M": pay_failures, "AutoPay_Enabled": autopay,
                "AutoPay_Disabled_Recently": autopay_disabled, "Outstanding_Balance": balance, "Refund_Request_Count": refunds,
                "Discount_Received_Last_3M": discount_3m,
                "App_Crash_Count_30D": crashes, "Service_Outage_Hours_30D": outage_hrs, "Avg_Load_Time_Seconds": load_time,
                "Error_Rate_Percentage": error_rate, "Downtime_Incidents_Count": downtime_incidents, "Bug_Report_Count": bugs,
                "SLA_Breach_Count": sla_breach, "QoS_Score": qos, "Performance_Degradation_Flag": perf_deg,
                "Version_Update_Issues": ver_update_issue,
                "Competitor_Offer_Seen": comp_seen, "Price_Comparison_Flag": price_comp, "Account_Cancellation_Page_Visits": cancel_visits,
                "Unsubscribe_Clicked": unsubscribe, "Churn_Risk_Score_Internal": churn_risk_score, "Negative_Social_Mention": neg_social,
                "Review_Rating": listing_rating, "Review_Sentiment_Score": sent_score, "Intent_to_Leave_Signal": intent_leave,
                "Retention_Offer_Shown": retention_offer,
                "NPS_Score": nps, "CSAT_Score": csat, "Loyalty_Points": loyalty_pts, "Rewards_Redeemed_Count": rewards,
                "Membership_Tier": tier, "Anniversary_Engagement": anniversary, "Personalization_Score": personalization,
                "Trust_Score": trust, "Brand_Affinity_Index": affinity, "Retention_Probability_Prev_Model": retent_prob,
                "Year": year, "Month": month, "Quarter": quarter, "Week_Of_Year": week, "Churn_Next_Month": churn_target
            }
            data.append(row)
        return pd.DataFrame(data)
