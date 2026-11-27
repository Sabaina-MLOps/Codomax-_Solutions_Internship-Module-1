# Module 8: Final Healthcare AI Project: Diabetes Prediction Using Machine Learning

> **Educational use only.** This is a learning project trained on the Pima Indians dataset. It is NOT a clinical tool and must not be used for diagnosis.

## 8.1 Aim

To develop a basic machine learning model that uses selected patient characteristics to predict diabetes status.

## 8.2 Objectives

1. Identify a suitable diabetes dataset.
2. Explore and understand the dataset.
3. Clean and preprocess the data.
4. Identify relevant features.
5. Train a machine learning model.
6. Evaluate model performance.
7. Generate predictions.
8. Present the results.

## 8.3 Tools and technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| VS Code | Development environment |
| Pandas | Dataset analysis |
| NumPy | Numerical operations |
| Matplotlib | Visualisation |
| Scikit-learn | Machine learning |
| Streamlit | Simple user interface |
| MySQL | Optional structured data storage |

## 8.4 Dataset

Start with the **Pima Indians Diabetes Database** (768 records, 8 features, outcome column `Outcome`, widely available, for example on Kaggle and the UCI repository). It contains data on female patients of Pima Indian heritage and is a common introductory classification dataset.

It is useful for learning but **is not representative of the Ghanaian population**. A real-world application for Ghana would require appropriate local data, validation and ethical approval.

Columns: `Pregnancies`, `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, `BMI`, `DiabetesPedigreeFunction`, `Age`, `Outcome`.

**Data-quality note:** in this dataset, zeros in `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin` and `BMI` are physiologically impossible and represent missing values. Treat them as missing during preprocessing.

Save the downloaded file as `data/diabetes.csv`.

## 8.5 Development stages

| Stage | Activity |
|---|---|
| 1. Problem identification | Define the problem and prediction objective |
| 2. Dataset acquisition | Download the dataset and inspect files and metadata |
| 3. Data exploration | Understand variables, distributions and missing values |
| 4. Data preprocessing | Clean the data and prepare the features |
| 5. Model development | Train Logistic Regression, Decision Tree and Random Forest |
| 6. Model evaluation | Compare accuracy, precision, recall, F1-score and others |
| 7. Application development | Build a simple interface with Streamlit |
| 8. Documentation and presentation | Explain methodology, findings, limitations, recommendations |

## 8.6 Project structure

```
05-final-project-diabetes-prediction/
├── data/
│   └── diabetes.csv
├── notebooks/
│   └── data_exploration.ipynb
├── models/
│   └── diabetes_model.pkl
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Read, run and improve the starter code. Make sure you can explain each section.

## 8.10 Project deliverables

At the end you should have:

- A cleaned dataset
- A documented data exploration process
- A trained machine learning model
- Model evaluation results
- A basic interactive prediction application
- A project report (methodology, findings, limitations, recommendations)
- A presentation explaining your work

## 8.11 Reflection questions for the report

1. Why is accuracy alone not enough for a healthcare model?
2. Would a false negative or a false positive be more harmful in diabetes screening? Why?
3. Why can this model not be used directly in Ghana?
4. What local data, validation and ethical approvals would be needed?

**Module 8 outcome:** you have built and documented a basic healthcare prediction application.

## Security note

Only load `.pkl` files you created yourself. Unpickling files from untrusted sources can execute malicious code.
