# Telco Churn Prediction

A machine learning project where I predict which customers of a phone and internet company are going to leave (churn), so the company can give them an offer before they go.

The data has 7043 customers with their contract, services, monthly charges, how long they have been a customer and if they left or not.

## Results

| Model | Test accuracy | Recall (leavers found) |
|---|---|---|
| Always says "stays" | 73.5% | 0% |
| Logistic regression | 80.6% | 55.9% |
| Decision tree (max_depth=5) | 79.9% | 58.3% |
| KNN (k=15, scaled) | 77.1% | 53.5% |
| Logistic regression (balanced) | 74.0% | 78.6% |

I picked the balanced logistic regression. It has lower accuracy, but it finds 294 of the 374 customers who left in the test data. For this problem missing a customer who leaves is worse than giving a discount to someone who would stay, so I focused on recall.

Customers on a month-to-month contract, with fiber optic, paying by electronic check or who are new leave the most. Customers with a two year contract almost never leave.

## Steps in the notebook

1. Understand the task
2. Clean the data (TotalCharges was text with 11 blanks, "No internet service" changed to "No")
3. Charts: churn count, churn by contract, churn by tenure
4. One-hot encoding and train/test split (80/20)
5. Baseline model: logistic regression
6. Decision tree and KNN
7. Evaluation: confusion matrix, recall, overfitting check
8. Explaining the model with coefficients
9. Conclusion and limitations

## How to run

    pip install -r requirements.txt
    jupyter notebook churn_project.ipynb

Keep `telco_churn.csv` in the same folder and run all cells.

## Tools

Python, pandas, matplotlib, seaborn, scikit-learn

Main repo: https://github.com/Krithika-15/telco-churn-prediction
