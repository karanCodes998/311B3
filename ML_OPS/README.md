#  MLOps Unit 1 - Linear Regression Project

##  Overview

This project demonstrates a simple Machine Learning workflow using Linear Regression.
It includes data loading, preprocessing, model training, evaluation, and saving the trained model.

---

##  Project Structure

```
mlops-unit1/
│
├── data/                # Dataset files (optional)
├── src/                 # Source code
│   └── train_model.py   # Main training script
├── models/              # Saved models
├── requirements.txt     # Dependencies
└── README.md            # Project documentation
```

---

##  Requirements

Install dependencies using:

python -m pip install -r requirements.txt
##  How to Run

1. Navigate to project folder:

cd mlops-unit1

2. Run the training script:

python src/train_model.py


##  What the Code Does

* Loads dataset from an online source
* Handles missing values
* Splits data into training and testing sets
* Trains a Linear Regression model
* Evaluates model using:

  * Mean Squared Error (MSE)
  * R² Score
* Saves the trained model using joblib

---

##  Output

* Console output showing model performance
* Saved model file:

```
models/linear_model.pkl
```

---

##  Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib

---

##  Notes

* Missing values are handled using `dropna()`
* Dataset is fetched from an online CSV source
* Model can be reused later for predictions

---

##  Future Improvements

* Add data visualization
* Use advanced models
* Create API using Flask or FastAPI
* Implement full MLOps pipeline

---

##  Author

KARAN KUMAR SAHA

---
