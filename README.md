# Heart Disease Prediction

## 🚀 [Open the Heart Disease Prediction App](https://heart-disease-prediction-mohdabiodun.streamlit.app/)

## Introduction
Preventing heart disease has become more than necessary. Good data-driven systems for predicting heart disease can improve the entire research and prevention process, helping more people live healthy lives.

## Project overview
This project analyses a heart disease patient dataset with proper data processing. Different machine learning models were trained, and predictions were made with each, using a Jupyter notebook and the dataset I used for my Kaggle work, "Binary Classification with Sklearn".

The algorithms were implemented in Python to predict the presence of heart disease in a patient. This is a classification problem: the input features are a variety of patient parameters, and the target is a binary variable showing whether heart disease is present.

## Machine learning algorithms
1. Logistic Regression (Scikit-learn)
2. Naive Bayes (Scikit-learn)
3. Support Vector Machine, linear (Scikit-learn)
4. K-Nearest Neighbours (Scikit-learn)
5. Decision Tree (Scikit-learn)
6. Random Forest (Scikit-learn)
7. XGBoost (XGBoost library, Scikit-learn interface)

## Conclusion
The models were compared on accuracy, precision, recall and F1 score. **Logistic Regression** was chosen for the final implementation, with 87.0% accuracy, 84.0% precision, 87.5% recall and an F1 score of 0.857 on 54 test patients. The aim is to streamline heart disease prediction and support research into early detection.

## Project files
- [Analysis notebook](Heart_Disease_Prediction.ipynb)
- [Dataset description](DATASET.md)
- [Dataset](Heart_Disease_Prediction.csv)
- [App code](app.py)

> **Note:** This is a study project and must not be used for medical diagnosis.
