import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor


def train_model(data):

    features = [
        "PropertyType",
        "PropertyName",
        "Builder",
        "Locality",
        "City",
        "AreaSqFt",
        "BHK",
        "Bathrooms",
        "Parking",
        "PropertyAge",
        "Furnishing"
    ]

    categorical_features = [
        "PropertyType",
        "PropertyName",
        "Builder",
        "Locality",
        "City",
        "Parking",
        "Furnishing"
    ]

    numerical_features = [
        "AreaSqFt",
        "BHK",
        "Bathrooms",
        "PropertyAge"
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(
                    handle_unknown="ignore"
                ),
                categorical_features
            ),
            (
                "numerical",
                "passthrough",
                numerical_features
            )
        ]
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        max_depth=12,
        min_samples_leaf=2
    )

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor
            ),
            (
                "model",
                model
            )
        ]
    )

    X = data[features]

    y = data["PriceINR"]

    pipeline.fit(
        X,
        y
    )

    return pipeline


def predict_price(
    model,
    property_data
):

    prediction = model.predict(
        property_data
    )[0]

    return prediction