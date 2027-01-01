# Heart Disease Dataset

## Overview
This dataset is used to predict whether heart disease is present in a patient. It is a binary classification problem.

| Item | Value |
|---|---|
| File | `Heart_Disease_Prediction.csv` |
| Total records (patients) | 270 |
| Total columns | 14 (13 input features and 1 target) |
| Records with heart disease | 120 (44.4%) |
| Records without heart disease | 150 (55.6%) |
| Missing values | 0 |
| Duplicate rows | 0 |

## Column descriptions

| Column name | Full name | Description | Values in this data |
|---|---|---|---|
| Age | Age | Age of the patient in years | 29 to 77 (average 54.4) |
| Sex | Sex | Biological sex of the patient | 0 = female (87), 1 = male (183) |
| Chest pain type | Type of chest pain | Category of chest pain reported | 1 = typical angina (20), 2 = atypical angina (42), 3 = non-anginal pain (79), 4 = asymptomatic, meaning no symptoms (129) |
| BP | Resting Blood Pressure | Blood pressure at rest, in millimetres of mercury (mmHg) | 94 to 200 (average 131.3) |
| Cholesterol | Serum Cholesterol | Cholesterol in the blood, in milligrams per decilitre (mg/dL) | 126 to 564 (average 249.7) |
| FBS over 120 | Fasting Blood Sugar above 120 mg/dL | Whether blood sugar after fasting exceeds 120 mg/dL | 0 = no (230), 1 = yes (40) |
| EKG results | Resting Electrocardiogram Results | Electrical activity of the heart at rest | 0 = normal (131), 1 = ST-T wave abnormality (2), 2 = probable or definite left ventricular hypertrophy, a thickened main pumping chamber (137) |
| Max HR | Maximum Heart Rate Achieved | Highest heart rate reached during testing, in beats per minute | 71 to 202 (average 149.7) |
| Exercise angina | Exercise-Induced Angina | Whether exercise brought on chest pain | 0 = no (181), 1 = yes (89) |
| ST depression | Exercise-Induced ST Segment Depression | Drop in the ST segment of the electrocardiogram during exercise compared with rest | 0.0 to 6.2 (average 1.05) |
| Slope of ST | Slope of the Peak Exercise ST Segment | Direction of the ST segment at peak exercise | 1 = upsloping (130), 2 = flat (122), 3 = downsloping (18) |
| Number of vessels fluro | Number of Major Vessels Coloured by Fluoroscopy | Count of major blood vessels seen using fluoroscopy, a moving X-ray | 0 (160), 1 (58), 2 (33), 3 (19) |
| Thallium | Thallium Stress Test Result | Result of a scan showing blood flow to the heart muscle | 3 = normal (152), 6 = fixed defect (14), 7 = reversible defect (104) |
| Heart Disease | Heart Disease Status (target) | The outcome to be predicted | Absence (150), Presence (120) |

## Data preparation
- The target is recoded as Absence = 0 and Presence = 1.
- Continuous features and the vessel count are standardised.
- Chest pain type, electrocardiogram results, ST slope and thallium result are one-hot encoded.
- Extreme values, such as cholesterol of 564 mg/dL, are retained.
- The data is split into 216 training records (80%) and 54 test records (20%).

## Source
The structure matches the Statlog (Heart) dataset from the UCI Machine Learning Repository, which is licensed under CC BY 4.0. The target labels in this file are written as Absence and Presence instead of the original 1 and 2.

Citation: Statlog (Heart) [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C57303

## Limitations
- The sample is small, and some categories have very few patients.
- The results may not apply to other populations.
- This project is for study only and must not be used for medical diagnosis.
