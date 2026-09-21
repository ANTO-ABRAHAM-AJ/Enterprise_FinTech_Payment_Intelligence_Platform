<div align="center">

  # 📅 Project Timeline
  ## Enterprise FinTech Payment Intelligence Platform

  ![Domain](https://img.shields.io/badge/Domain-FinTech%20Payments-blue?style=for-the-badge)
  ![Focus](https://img.shields.io/badge/Focus-Project%20Lifecycle-success?style=for-the-badge)
  ![Impact](https://img.shields.io/badge/Impact-Execution%20Strategy-orange?style=for-the-badge)
  ![Role](https://img.shields.io/badge/Role-Business%20Analyst-purple?style=for-the-badge)

</div>

<br>

# 📖 Overview

The Enterprise FinTech Payment Intelligence Platform was developed using a structured, phase-based approach that mirrors the software development lifecycle (SDLC) followed in enterprise analytics projects.

The project was divided into multiple phases, beginning with business understanding and progressing through data engineering, SQL analytics, machine learning, business intelligence, product analytics, and business case studies. Each phase produced specific deliverables that contributed to the overall solution.

---

# 🗺️ Project Roadmap

~~~text
Business Context
          │
          ▼
   Data Engineering
          │
          ▼
    SQL Analytics
          │
          ▼
    Advanced SQL
          │
          ▼
   Machine Learning
        (incl. Explainable AI)
          │
          ▼
  Business Intelligence
          │
          ▼
   Product Analytics
          │
          ▼
Business Case Studies
          │
          ▼
     Presentation
~~~

---

# 📌 Phase 00: Business Context

### **Objective**
Understand the business problem, identify stakeholders, define objectives, and establish the project scope.

### **Activities**
- Studied the FinTech payment ecosystem
- Defined business problems
- Identified key stakeholders
- Established business objectives
- Defined project scope
- Documented business KPIs
- Understood fraud detection requirements

### **Deliverables**
- Executive Summary
- Business Problem Document
- Business Objectives
- Stakeholder Analysis
- Payment Domain Documentation
- Business KPIs
- Project Scope

---

# 📌 Phase 01: Data Engineering

### **Objective**
Prepare clean, reliable data and design a scalable SQL data warehouse for analytics and machine learning.

### **Activities**
- Imported payment transaction dataset
- Performed data exploration
- Removed inconsistencies
- Handled missing values
- Feature engineering
- Data validation
- Prepared modeling dataset
- Designed Star Schema
- Created Fact Table and Dimension Tables
- Implemented SQL Server database
- Loaded processed data
- Created indexes and optimized queries

### **Deliverables**
- Clean Dataset
- Feature Engineered Dataset
- Data Preparation Notebook
- Exploratory Data Analysis Notebook
- SQL Database
- Star Schema
- Fact Table
- Dimension Tables
- Data Dictionary
- ER Diagram

---

# 📌 Phase 02: SQL Analytics

### **Objective**
Generate business insights using SQL against the enterprise data warehouse.

### **Activities**
- Business KPI calculations
- Fraud analysis
- Transaction trend analysis
- Customer/account behavior analysis
- Payment type analysis
- Daily transaction analysis
- High-value transaction analysis

### **Deliverables**
- SQL Scripts
- Business Queries
- Analytical Reports
- KPI Calculations

---

# 📌 Phase 03: Advanced SQL

### **Objective**
Apply advanced SQL Server techniques to solve complex analytical and reporting problems.

### **Activities**
- Built Views, Stored Procedures, and User Defined Functions
- Applied Window Functions, CTEs, and CASE expressions
- Applied EXISTS / NOT EXISTS, UNION ALL, and CROSS APPLY
- Computed running totals, moving averages, and rankings

### **Deliverables**
- Reusable SQL Views and Procedures
- Advanced SQL Demo Scripts
- Advanced SQL Results Documentation

---

# 📌 Phase 04: Machine Learning & Explainable AI

### **Objective**
Develop predictive models for fraud detection, verify their reliability, and make their predictions transparent.

### **Activities**
**Data Preparation**
- Dataset preparation
- Train-test split
- Feature scaling
- SMOTE class balancing

**Model Development**
Developed multiple classification models:
- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

**Model Evaluation**
Compared models using:
- Accuracy, Precision, Recall, F1 Score, ROC-AUC
- Confusion Matrix, Precision-Recall Curve

**Leakage Sensitivity Check**
- Identified 4 engineered features potentially encoding a PaySim simulator artifact
- Retrained the champion model with these features removed and compared results
- Adopted the corrected, lower (but honest) performance figures as the reported ones

**Champion Model Selection**
- Selected **Random Forest** based on overall business and technical performance, confirmed after the leakage sensitivity check

**Explainable AI**
- Generated SHAP values
- Feature importance analysis
- Local prediction explanation
- Global model explanation
- Business interpretation

### **Deliverables**
- ML Pipeline
- Trained Models
- Model Evaluation Report
- Leakage Sensitivity Check Notebook and Results
- Champion Model
- SHAP Analysis
- Feature Importance Report
- Explainability Visualizations

---

# 📌 Phase 05: Business Intelligence

### **Objective**
Develop interactive dashboards for different stakeholder groups.

### **Dashboard 1: Executive Dashboard**
**Features:**
- Total Transactions
- Transaction Value
- Fraud Rate
- High-Value Transactions
- Daily Trends
- Business KPIs

### **Dashboard 2: Fraud Analytics Dashboard**
**Features:**
- Fraud Trends
- Fraud by Transaction Type
- Fraud by Time of Day
- High-Value Fraud
- Investigation Table
- Fraud Insights

### **Dashboard 3: Explainable AI Dashboard**
**Features:**
- Champion Model
- Precision, Recall, ROC-AUC
- Feature Importance
- SHAP Explanation
- Business Recommendations

### **Deliverables**
- Power BI Report (.pbix)
- Executive Dashboard
- Fraud Dashboard
- Explainable AI Dashboard
- DAX Measures Documentation

---

# 📌 Phase 06: Product Analytics

### **Objective**
Convert analytical findings into product strategy and business decisions.

### **Activities**
- Defined the North Star Metric (Fraud Loss Prevention) and its supporting proxy metrics
- Built a KPI Tree connecting the North Star Metric to measurable product metrics
- Translated findings into product recommendations
- Prioritized initiatives using an Impact vs. Effort framework
- Designed a conceptual experiment (Risk-Based Transaction Verification)
- Quantified expected business impact

### **Deliverables**
- Business Problem Definition
- North Star Metric Document
- KPI Tree
- Product Metrics
- Product Recommendations
- Feature Prioritization
- Experiment Design
- Business Impact Analysis

---

# 📌 Phase 07: Business Case Studies

### **Objective**
Apply the platform to practical fraud investigation scenarios, translating SQL findings into business narratives.

### **Case Studies**
- Fraud Spike Investigation
- Top Fraud Contributors Investigation
- Suspicious High-Value Accounts Investigation
- Transaction Velocity Analysis
- Fraud Hotspot Detection
- Customer Activity Segmentation
- Running Fraud Amount Analysis
- Transaction Type Risk Ranking

Each case study follows: Business Problem → SQL Investigation → ML/Product Analytics Findings → Root Cause Analysis → Business Recommendation → Expected Impact.

### **Deliverables**
- 8 Business Case Study Documents, each referencing its source SQL query from Phase 02

---

# 📌 Phase 08: Presentation *(Planned)*

### **Objective**
Prepare the project for public presentation as an enterprise portfolio and for interview readiness.

### **Planned Activities**
- Repository organization and final review
- Documentation consistency review
- README optimization
- Version control finalization
- Interview preparation materials

### **Planned Deliverables**
- Professional Documentation
- Portfolio Project
- Interview-ready Artifacts

---

# 🎯 Project Milestones

| Milestone | Status |
| :--- | :--- |
| **00 — Business Context** | ✅ Completed |
| **01 — Data Engineering** | ✅ Completed |
| **02 — SQL Analytics** | ✅ Completed |
| **03 — Advanced SQL** | ✅ Completed |
| **04 — Machine Learning & Explainable AI** | ✅ Completed |
| **05 — Business Intelligence** | ✅ Completed |
| **06 — Product Analytics** | ✅ Completed |
| **07 — Business Case Studies** | ✅ Completed |
| **08 — Presentation** | ⏳ Planned |

---

# 📦 Project Deliverables Summary

| Phase | Deliverables |
| :--- | :--- |
| **00 — Business Context** | Business Context Documents |
| **01 — Data Engineering** | Clean Dataset, EDA, Feature Engineering, SQL Database, Star Schema |
| **02 — SQL Analytics** | SQL Queries, KPI Reports |
| **03 — Advanced SQL** | Views, Stored Procedures, UDFs, Advanced SQL Demos |
| **04 — Machine Learning & Explainable AI** | Trained Models, Champion Model, Leakage Sensitivity Check, SHAP Analysis |
| **05 — Business Intelligence** | Power BI Dashboards, DAX Measures |
| **06 — Product Analytics** | North Star Metric, KPI Tree, Product Recommendations, Feature Prioritization |
| **07 — Business Case Studies** | 8 Business Case Study Documents |
| **08 — Presentation** | *(Planned)* |

---

# 🛠️ Technologies Used Throughout the Project

| Category | Technology |
| :--- | :--- |
| **Programming** | Python |
| **Database** | Microsoft SQL Server |
| **Query Language** | T-SQL |
| **Data Processing** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn, XGBoost |
| **Explainability** | SHAP |
| **Visualization** | Power BI |
| **Documentation** | Markdown |
| **Version Control** | Git & GitHub |

---

# 💎 Key Outcomes

The project successfully demonstrates:
- End-to-end enterprise analytics workflow
- SQL-based data warehousing and advanced SQL technique coverage
- Machine learning fraud detection, verified through a dedicated leakage sensitivity check
- Explainable Artificial Intelligence
- Interactive business intelligence dashboards
- Product analytics and business-focused case studies
- Professional technical documentation

---

# 🏁 Conclusion

The Enterprise FinTech Payment Intelligence Platform was executed using a structured, phase-driven approach that reflects industry-standard software and analytics development practices.

From understanding the business problem to building a scalable SQL data warehouse, developing and rigorously verifying machine learning models, implementing Explainable AI, delivering interactive Power BI dashboards, and translating findings into product strategy and business case studies, each phase contributed to a comprehensive enterprise solution.

The completed project showcases expertise in business analysis, data engineering, SQL, machine learning, business intelligence, product analytics, and technical documentation, making it a strong portfolio project for roles in Business Analytics, Data Analytics, and FinTech.
