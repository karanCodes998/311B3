# 1. Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# 2. Load dataset from online source
url = "https://raw.githubusercontent.com/prof-rossetti/python-for-finance/main/docs/data/grades.csv"
data = pd.read_csv(url)

# 3. Handle missing values (FIX)
data = data.dropna()

# Debug check (optional)
print("Missing values:\n", data.isnull().sum())

print("\nDataset preview:")
print(data.head())

# 4. Prepare features and target
X = data[['StudyHours']]
y = data['Grade']

# 5. Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Make predictions
y_pred = model.predict(X_test)

# 8. Evaluate model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")
print("Mean Squared Error:", mse)
print("R2 Score (Accuracy):", r2)

# 9. Save model
joblib.dump(model, "linear_model.pkl")

print("\n✅ Model saved as linear_model.pkl")