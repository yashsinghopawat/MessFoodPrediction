import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Load data
data = pd.read_csv("mess_data.csv")

# Convert day to number
day_map = {
    "Mon": 1, "Tue": 2, "Wed": 3,
    "Thu": 4, "Fri": 5, "Sat": 6, "Sun": 7
}

data["day"] = data["day"].map(day_map)

# Features and target
X = data.drop("rating", axis=1)
y = data["rating"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Print results
print("Actual:", list(y_test))
print("Predicted:", y_pred)

# Error
error = mean_absolute_error(y_test, y_pred)
print("Mean Absolute Error:", error)

plt.scatter(y_test, y_pred)
plt.xlabel("Actual Ratings")
plt.ylabel("Predicted Ratings")
plt.title("Mess Food Prediction")
plt.show()