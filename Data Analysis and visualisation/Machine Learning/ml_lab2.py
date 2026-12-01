from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

DATA = Path(__file__).parent / "data"
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")



# Exercise 1
y = apartments["price_kr"]
X = apartments.drop(columns=["price_kr"])
# x is everything except price_kr so drop gives the table without the mentioned columns

# turn text to numbers
X = pd.get_dummies(X, dtype=int)
print(X.columns)


# Exercise 2
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

print("Training rows:", len(X_train))
print("Test rows:", len(X_test))


# Exercise 3
reg = LinearRegression()
reg.fit(X_train, y_train)

print("R² on test data:", reg.score(X_test, y_test))


# Exercise 4
coefs = pd.Series(reg.coef_, index=X.columns)
print(coefs)

# A balcony makes the apartment about 146 000 kr more expensive.
# Every km further from the centre makes it about 109 000 kr cheaper.
# More rooms gives a lower price, which looks strange at first. But if the size is the same,
# more rooms just means smaller rooms, so people pay a bit less.
# Each number shows what happens when only that one thing changes and everything else stays the same.


# Exercise 5
new_apartment = pd.DataFrame({
    "area_m2": [65],
    "rooms": [3],
    "floor": [2],
    "year_built": [1995],
    "distance_center_km": [1.8],
    "balcony": [1],
    "monthly_fee_kr": [3500],
    "district_Centrum": [0],
    "district_Eriksberg": [0],
    "district_Gottsunda": [0],
    "district_Luthagen": [1],
    "district_Sävja": [0],
})

print(reg.predict(new_apartment))
# Predicted price: about 3 297 000 kr


# Exercise 6
print(churn["churned"].value_counts())
# 834 stayed (0)
# 166 churned (1), about 17 % churn.
# Always guessing "stays" would give 0.83 accuracy.
