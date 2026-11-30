from pathlib import Path
import pandas as pd
import sklearn
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "apartments.csv")

# Exercise 1
print("Exercise 1:")
print("sklearn:", sklearn.__version__)
print("pandas:", pd.__version__)


# Exercise 2
print("\nExercise 2:")
print("Shape:", df.shape)
print("First 5 rows:\n", df.head())


# Exercise 3:
print("\nExercise 3:")
prices = df["price_kr"].describe()
print(prices)
print("Smallest:", prices["min"])
print("Largest:", prices["max"])
print("Average:", prices["mean"])


# Exercise 4
print("\nExercise 4:")
avg_price_by_district = df.groupby("district")["price_kr"].mean().sort_values(ascending=False)
print(avg_price_by_district)
print("Most expensive: Centrum (about 3 410 000 kr), cheapest: Sävja")


# Exercise 5
# y (label): price_kr
# X (features): area_m2, rooms, distance_center_km
# Regression, because price is a number, not a category.


# Exercise 6
# a) Supervised, regression       (temperature is a number)
# b) Supervised, classification   (spam / not spam = 2 categories, binary)
# c) Unsupervised, clustering     (no labels, find groups)
# d) Supervised, regression       (minutes is a number)
# e) Supervised, classification   (cat / dog = 2 categories, binary)
# f) Unsupervised, anomaly detection (no fraud labels, find the odd ones)


# Exercise 7
plt.scatter(df["area_m2"], df["price_kr"])
plt.xlabel("Area m2")
plt.ylabel("Price (kr)")
plt.title("Price vs area m2")
plt.show()

# Pattern: points go up to the right (positive correlation), roughly a straight line.
# Bigger apartments cost more, but with a lot of spread, so area alone doesn't explain the whole price.


# Exercise 8
print("\nExercise 8:")
X = df[["area_m2"]]
y = df["price_kr"]

model = LinearRegression()      # gives you an empty, untrained model.
model.fit(X, y)                 # This is training. The model learns coef_ and intercept_ from the 400 apartments.

print("coef_:", model.coef_)
print("intercept_:", model.intercept_)

# coef_ ≈ 38 172: every extra 1 m² adds about 38000 kr to the predicted price (the slope).
# intercept_ ≈ 494 000: predicted price at 0 m², just where the line starts, not a real apartment.


# Exercise 9
print("\nExercise 9:")
new_apartment = pd.DataFrame({"area_m2": [70]})
# building a brand-new table with column area_m2
# using same column name that used for training the model,
# because the model remembers the column name it was trained on.

print(model.predict(new_apartment))
# It uses the trained model to guess the price of the new apartment.

# Predicted price for a 70 m² apartment ≈ 3 166 000 kr


# Exercise 10
print("\nExercise 10:")
three_apartments = pd.DataFrame({"area_m2": [30, 70, 120]})
print(model.predict(three_apartments))

# 30 m² ≈ 1 639 000, 70 m² ≈ 3 166 000, 120 m² ≈ 5 075 000 kr
# Yes, the differences match the coefficient:
# 30 -> 70 m²: 40 × 38 172 ≈ 1 527 000 kr more
# 70 -> 120 m²: 50 × 38 172 ≈ 1 909 000 kr more (about 1.9 million)


# Exercise 11
print("\nExercise 11:")
X2 = df[["area_m2", "distance_center_km"]]
y2 = df["price_kr"]
model2 = LinearRegression()
model2.fit(X2,y2)
two_apartments = pd.DataFrame({"area_m2": [70, 70], "distance_center_km": [1, 8]})
print(model2.predict(two_apartments))

# 70 m², 1 km from centre ≈ 3 503 000 kr
# 70 m², 8 km from centre ≈ 2 714 000 kr
# Difference ≈ 789 000 kr cheaper 8 km out (about 113 000 kr less per km).
# Same area, so the difference comes only from distance.
