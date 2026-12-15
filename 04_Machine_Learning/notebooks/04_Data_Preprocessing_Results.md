<div align="center">

  # 🛠️ Data Preprocessing Results

  ![Phase](https://img.shields.io/badge/Phase-Machine_Learning-0078D4?style=for-the-badge)
  ![Pipeline](https://img.shields.io/badge/Pipeline-Data_Preprocessing-success?style=for-the-badge)

</div>

<br>

# Notebook 04: Data Preprocessing

## 🎯 Business Objective

Prepare the feature-engineered dataset for machine learning by selecting predictive features, splitting the dataset into training and testing sets, standardizing numerical variables, balancing the training dataset using SMOTE, and exporting the final datasets for model training.

---

## 📥 Dataset Input

The feature-engineered dataset generated during the previous phase was loaded for preprocessing.

### 📊 Dataset Information
- Records Processed: **6,362,620**
- Total Features: **24**

---

## 🔄 Data Preprocessing Workflow

The following preprocessing steps were performed before machine learning model development.

---

### 1. Feature Selection
The target variable (**IsFraud**) was separated from the predictor variables.

The following identifier columns were excluded from model training:
- TransactionID
- SourceAccountID
- DestinationAccountID

This produced the final feature matrix used for machine learning.

---

### 2. Train-Test Split
The dataset was divided into:
- **80% Training Dataset**
- **20% Testing Dataset**

A **stratified split** was used to preserve the original fraud distribution in both datasets.

#### 📈 Output
![Train-Test Split](../images/pp_01_train_test_split.png)

---

### 3. Feature Scaling
Numerical variables were standardized using **StandardScaler**.

This ensures that features with large monetary values do not dominate the learning process and improves overall model performance.

---

### 4. SMOTE Class Balancing
Because fraudulent transactions represented only **0.13%** of the dataset, the training data was balanced using **SMOTE (Synthetic Minority Over-sampling Technique)**.

SMOTE was applied **only to the training dataset**, preventing data leakage into the testing dataset.

#### 📈 Output
![SMOTE Balancing](../images/pp_02_smote_balancing.png)

---

### 5. Dataset Validation
After preprocessing, the datasets were validated to confirm:
- Correct dataset dimensions
- Successful preprocessing
- Zero missing values

#### 📈 Output
![Dataset Validation](../images/pp_03_final_dataset_verification.png)

---

### 6. Final Preprocessing Summary
The final preprocessing pipeline completed successfully and exported all datasets required for machine learning model training.

#### 📈 Output
![Preprocessing Summary](../images/pp_04_preprocessing_summary.png)

---

## 🧠 Business Interpretation

The preprocessing pipeline transformed the engineered analytical dataset into a machine learning-ready dataset through feature selection, dataset partitioning, feature standardization, class balancing, and validation.

Applying StandardScaler improved numerical consistency, while SMOTE corrected the severe fraud class imbalance without introducing data leakage. The exported datasets are now suitable for reliable machine learning model development and evaluation.

---

## 💡 Key Insights

- Selected relevant predictive features for fraud detection.
- Performed an **80/20 stratified train-test split**.
- Standardized numerical variables using **StandardScaler**.
- Balanced the minority fraud class using **SMOTE**.
- Preserved an untouched testing dataset for unbiased evaluation.
- Verified zero missing values after preprocessing.
- Exported finalized datasets for machine learning model training.

---

## ⚠️ Known Limitation: SMOTE on Binary and One-Hot Columns

`StandardScaler` and plain `SMOTE` were applied to all 20 features, including the binary and one-hot columns (`IsFlaggedFraud`, `HighValueTransaction`, `PeriodOfDay_*`, `TransactionType_*`). SMOTE creates each synthetic fraud by interpolating between two real frauds, so some synthetic rows have fractional values in these columns (for example, partly TRANSFER and partly CASH_OUT), or a fractional hour or day. This notebook does not correct for that.

- **Evaluation is not affected:** the test set was split off before scaling and SMOTE and contains only real transactions, so the reported test metrics are measured on real data.
- **Training data quality is affected:** some synthetic training rows describe transactions that cannot exist. Tree models split each column at a threshold, so the effect is likely limited, but it was not measured here.
- **The deployed model avoids it:** notebook `06C_Corrected_Model_SHAP_and_App_Package.ipynb` trains the app model on real rows only, using `class_weight="balanced_subsample"` instead of SMOTE.
- **In a rebuild:** use `SMOTENC` (SMOTE for mixed numeric and categorical data) on the original category columns before one-hot encoding, or use class weights, and scale only the continuous columns.

---

## ✅ Business Recommendation

A robust preprocessing pipeline is essential for enterprise fraud detection systems. Proper feature selection, feature scaling, balanced training data, and strict prevention of data leakage significantly improve model stability, predictive performance, and real-world deployment readiness.