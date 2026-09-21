<div align="center">

  # 🔍 Fraud Spike Investigation
  ## Business Case Study 01

  ![Case Study](https://img.shields.io/badge/Case_Study-Fraud_Spike-blue?style=for-the-badge)
  ![Focus](https://img.shields.io/badge/Focus-Root_Cause_Analysis-success?style=for-the-badge)
  ![Domain](https://img.shields.io/badge/Domain-FinTech%20Payments-orange?style=for-the-badge)
  ![Role](https://img.shields.io/badge/Role-Business%20Analyst-purple?style=for-the-badge)

</div>

<br>

# 📑 Executive Summary

A sudden increase in fraudulent transactions can expose payment platforms to significant financial losses and operational risks. Early identification of fraud spikes enables organizations to respond quickly and strengthen fraud prevention strategies.

This investigation analyzes fraud activity within the PaySim dataset to identify periods with the highest concentration of fraudulent transactions and recommend appropriate business actions.

---

# ⚠️ Business Problem

The fraud monitoring team observed an increase in suspicious transaction activity.

The objective of this investigation is to identify when fraud activity was highest and understand its potential business impact.

---

# 🏢 Background

Digital payment platforms process millions of transactions daily. Fraud patterns often vary across time, transaction types, and customer behavior.

Understanding when fraud spikes occur enables better allocation of monitoring resources and supports proactive fraud prevention.

---

# 🎯 Business Objective

The investigation aims to:
- Identify the day with the highest number of fraudulent transactions.
- Quantify the associated fraud amount.
- Assess the operational impact.
- Recommend improvements to fraud monitoring.

---

# 💻 SQL Investigation

**Reference**

~~~text
06_SQL_Business_Case_Studies.sql

Case Study 1
Fraud Spike Investigation
~~~

The SQL analysis calculated:
- Fraud Transactions by Day
- Total Fraud Amount by Day

The results identified the day with the highest concentration of fraudulent activity. **Day 17 recorded the highest number of fraudulent transactions (320), with fraud losses exceeding $636.93 million** — the highest fraud spike observed across the entire simulation period.

---

# 🤖 Machine Learning Findings

The fraud prediction model identified fraudulent transactions using historical transaction patterns.

Machine learning can assist fraud analysts by prioritizing high-risk transactions for investigation before manual review.

---

# 📊 Product Analytics Findings

Relevant KPIs include:
- Fraud Rate
- Fraud Transactions
- Fraud Amount
- High-Value Fraud Transactions

These KPIs help product teams continuously monitor fraud performance.

---

# 🔍 Root Cause Analysis

The investigation suggests that fraud activity is concentrated during specific operational periods rather than being uniformly distributed.

Potential contributing factors include:
- Increased transaction volume.
- High-value transfers.
- Transaction type characteristics.
- Abnormal payment behavior.

---

# 💡 Business Recommendation

Recommended actions include:
- Increase fraud monitoring during high-risk periods.
- Prioritize investigation of high-value transactions.
- Deploy machine learning risk scoring for suspicious payments.
- Configure automated fraud alerts for abnormal transaction spikes.
- Continuously monitor fraud KPIs through Power BI dashboards.

---

# 💎 Expected Business Impact

Implementing these recommendations can:
- Reduce fraud losses.
- Improve fraud detection efficiency.
- Strengthen operational monitoring.
- Improve executive visibility into fraud trends.
- Support faster business decisions.

---

# 🔄 Project Alignment

This investigation combines results from multiple project phases.

| Phase | Contribution |
| :--- | :--- |
| **SQL Analytics** | Fraud trend analysis |
| **Machine Learning** | Fraud prediction |
| **Product Analytics** | Business recommendations |
| **Power BI** | Fraud monitoring dashboards |

---

# 🚫 Limitations

This investigation is based on the simulated PaySim dataset.

The dataset does not contain:
- Real customer identities.
- Device information.
- Geographic location.
- Payment gateway responses.
- Customer feedback.

Therefore, conclusions are limited to the available transaction data.

---

# 🏁 Conclusion

The Fraud Spike Investigation demonstrates how SQL analytics, machine learning, and product analytics can be combined to identify periods of elevated fraud risk. The findings support proactive fraud monitoring and provide actionable recommendations that strengthen fraud prevention strategies within modern fintech platforms.