# Breast-Cancer-Diagnosis-Prediction
Breast cancer diagnosis prediction using Machine Learning and Logistic Regression to classify tumours as benign or malignant.
Breast Cancer Diagnosis Prediction Using Machine Learning

Project Overview

This project focuses on predicting breast cancer diagnoses using Machine Learning techniques. It uses the Logistic Regression algorithm to classify tumours as either Benign (B) or Malignant (M) based on various diagnostic features.

The main objective is to explore how machine learning can analyse breast cancer data and distinguish between benign and malignant tumours.

Dataset Information

The project uses the data-cancer.csv dataset.

Total records: 569

Target variable: diagnosis

Diagnosis categories:

B – Benign

M – Malignant

Features: 30 diagnostic measurements

The dataset includes measurements such as:

Radius

Texture

Perimeter

Area

Smoothness

Compactness

Concavity

Concave Points

Symmetry

Fractal Dimension

Technologies and Libraries Used

Python

Pandas

NumPy

Scikit-learn

Matplotlib

Logistic Regression

Project Workflow

Data Loading: Import the breast cancer dataset using Pandas.

Data Exploration: Examine the dataset, columns, data types, and missing values.

Data Preprocessing: Remove unnecessary columns and encode the diagnosis labels.

Feature Selection: Select relevant diagnostic features for model training.

Data Splitting: Divide the dataset into training and testing sets.

Model Training: Train a Logistic Regression classification model.

Model Evaluation: Evaluate performance using accuracy, precision, recall, F1-score, and a confusion matrix.

Machine Learning Algorithm

Logistic Regression

Logistic Regression is a supervised machine learning algorithm used for classification problems. In this project, it predicts whether a tumour is benign or malignant based on the selected diagnostic features.

Model Performance

The original Jupyter Notebook achieved the following results:

Evaluation Metric

Score

Accuracy

96.49%

Precision

97.56%

Recall

93.02%

F1-Score

95.24%

Confusion Matrix



Predicted Benign

Predicted Malignant

Actual Benign

70

1

Actual Malignant

3

40

These results indicate strong classification performance on the original notebook's test dataset.

Note: Results may differ if preprocessing, feature scaling, or train-test splitting methods are changed.

Installation and Setup

1. Clone the Repository

https://github.com/anjalivyassharma19-sys/Breast-Cancer-Diagnosis-Prediction

2. Navigate to the Project Folder

cd Breast-Cancer-Diagnosis-Prediction

3. Install Required Libraries

pip install -r requirements.txt

4. Run the Python Script

python breast_cancer_prediction.py

Make sure data-cancer.csv is available in the project folder.

Project Files

breast_cancer_prediction.py – Python script containing the machine learning implementation.

data-cancer.csv – Dataset used for model training and testing.

requirements.txt – Required Python libraries.

.gitignore – Specifies files Git should ignore.

README.md – Project documentation.

Conclusion

This project demonstrates the application of supervised machine learning for breast cancer diagnosis classification. The Logistic Regression model achieved 96.49% accuracy in the original notebook, showing how machine learning techniques can be used to analyse diagnostic data.

Disclaimer

This project is developed for educational and learning purposes only. It is not intended to replace professional medical advice, clinical testing, or diagnosis.
