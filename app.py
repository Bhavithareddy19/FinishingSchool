import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
y = np.array([3, 5, 7, 9, 11])

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict for 6 years experience
years = np.array([[6]])   # 2D array
predicted_salary = model.predict(years)

print(f"Predicted salary for 6 years of experience: {predicted_salary[0]:.2f} lakhs")