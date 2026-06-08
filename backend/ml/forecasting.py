from sklearn.linear_model import LinearRegression
import numpy as np


def forecast_sales(monthly_sales, future_months=3):
    y = monthly_sales.values

    X = np.arange(len(y)).reshape(-1, 1)

    model = LinearRegression()
    model.fit(X, y)

    future_X = np.arange(
        len(y),
        len(y) + future_months
    ).reshape(-1, 1)

    predictions = model.predict(future_X)

    return predictions