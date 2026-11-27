# Module 2 (Part A): Introduction to Machine Learning

## 2.2 What is Machine Learning?

**Machine Learning (ML)** enables computers to learn patterns from data and use those patterns to make predictions or decisions. Instead of writing every decision rule by hand, developers train algorithms using examples.

**Example: diabetes prediction.** A hospital has historical records with age, blood glucose, BMI, blood pressure and diabetes status. An algorithm learns relationships between these variables and diabetes status, then estimates the likelihood of diabetes for new records.

## 2.3 Types of Machine Learning

### A. Supervised learning

The model learns from **labelled data**, where the correct answers are known.

| Age | Glucose | Diabetes status |
|---|---|---|
| 25 | 90 | No |
| 45 | 160 | Yes |
| 38 | 110 | No |
| 55 | 180 | Yes |

Two common tasks:

- **Classification:** predicting categories (diabetic or non-diabetic).
- **Regression:** predicting numerical values (expected blood glucose).

### B. Unsupervised learning

The model receives data **without labels** and looks for patterns or groups.

*Example:* grouping patients by age, blood pressure and glucose using **K-means clustering**.

### C. Reinforcement learning

The system learns through **actions, feedback and rewards**.

*Example:* a robot learns to navigate a hospital, rewarded for successful movements and penalised for mistakes.

## 2.5 Common Machine Learning algorithms

| Algorithm | Application |
|---|---|
| Linear Regression | Predicting numerical values |
| Logistic Regression | Classification |
| Decision Tree | Classification and regression |
| Random Forest | Classification and regression |
| Support Vector Machine | Classification |
| K-means | Clustering |
| Naive Bayes | Classification |
| Gradient Boosting | Prediction |

Next: [03-ai-ml-and-deep-learning.md](03-ai-ml-and-deep-learning.md)
