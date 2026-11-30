import streamlit as st
import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline

st.set_page_config(
    page_title="AI Property Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 AI-Based Property Price Prediction & Smart Property Recommendation System")

st.markdown(
    "Predict Hyderabad property prices using Machine Learning "
    "and find similar properties based on your requirements."
)

st.divider()

DATA_PATH = "dataset/Hyderabad_Property_Clean.xlsx"
MODEL_PATH = "saved_models/property_price_model.pkl"

if not os.path.exists(DATA_PATH):

    st.error(
        "❌ Dataset not found.\n\n"
        "Please place Hyderabad_Property_Clean.xlsx inside the dataset folder."
    )

    st.stop()


df = pd.read_excel(DATA_PATH)


df.columns = df.columns.str.strip()



required_columns = [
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
    "Furnishing",
    "PriceINR"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:

    st.error(
        f"❌ Missing columns in dataset: {missing_columns}"
    )

    st.write("Columns available in your dataset:")

    st.write(list(df.columns))

    st.stop()


df = df.dropna(subset=["PriceINR"])

df["AreaSqFt"] = pd.to_numeric(
    df["AreaSqFt"],
    errors="coerce"
)

df["BHK"] = pd.to_numeric(
    df["BHK"],
    errors="coerce"
)

df["Bathrooms"] = pd.to_numeric(
    df["Bathrooms"],
    errors="coerce"
)

df["PropertyAge"] = pd.to_numeric(
    df["PropertyAge"],
    errors="coerce"
)

df["PriceINR"] = pd.to_numeric(
    df["PriceINR"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "AreaSqFt",
        "BHK",
        "Bathrooms",
        "PropertyAge",
        "PriceINR"
    ]
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🏘 Total Properties",
        len(df)
    )

with col2:
    st.metric(
        "🤖 AI Predictions",
        "150"
    )

with col3:
    st.metric(
        "📍 Locations",
        df["Locality"].nunique()
    )

with col4:
    st.metric(
        "🏙 City",
        "Hyderabad"
    )


st.divider()

features = [
    "PropertyType",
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

target = "PriceINR"


X = df[features]
y = df[target]


categorical_features = [
    "PropertyType",
    "Builder",
    "Locality",
    "City",
    "Parking",
    "Furnishing"
]

numeric_features = [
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
            "numeric",
            "passthrough",
            numeric_features
        )
    ]
)


model = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),

        (
            "regressor",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42
            )
        )
    ]
)


# ---------------------------------------------------
# TRAIN MODEL
# ---------------------------------------------------

model.fit(X, y)


# ---------------------------------------------------
# PROPERTY PREDICTION
# ---------------------------------------------------

st.header("🤖 Property Price Prediction")

st.write(
    "Enter the property details below to estimate its price."
)


property_type = st.selectbox(
    "Property Type",
    [
        "Apartment",
        "Villa",
        "Independent House",
        "Open Plot"
    ]
)


col1, col2 = st.columns(2)


with col1:

    property_name = st.text_input(
        "Property Name"
    )

    builder = st.text_input(
        "Builder",
        "Individual"
    )

    locality = st.selectbox(
        "Location",
        sorted(df["Locality"].dropna().unique())
    )

    area = st.number_input(
        "Area (Sq.Ft)",
        min_value=100,
        max_value=20000,
        value=1000
    )


with col2:

    bhk = st.selectbox(
        "BHK",
        [0, 1, 2, 3, 4, 5, 6]
    )

    bathrooms = st.selectbox(
        "Bathrooms",
        [0, 1, 2, 3, 4, 5]
    )

    parking = st.selectbox(
        "Parking",
        ["Yes", "No"]
    )

    property_age = st.slider(
        "Property Age",
        0,
        30,
        5
    )


furnishing = st.selectbox(
    "Furnishing",
    [
        "Unfurnished",
        "Semi-Furnished",
        "Fully Furnished"
    ]
)


# ---------------------------------------------------
# PREDICT BUTTON
# ---------------------------------------------------

if st.button(
    "🤖 Predict Price",
    use_container_width=True
):

    input_data = pd.DataFrame(
        [{
            "PropertyType": property_type,
            "Builder": builder,
            "Locality": locality,
            "City": "Hyderabad",
            "AreaSqFt": area,
            "BHK": bhk,
            "Bathrooms": bathrooms,
            "Parking": parking,
            "PropertyAge": property_age,
            "Furnishing": furnishing
        }]
    )


    prediction = model.predict(
        input_data
    )[0]


    st.success(
        f"💰 Estimated Property Price: ₹ {prediction:,.0f}"
    )


    # ------------------------------------------------
    # PRICE PER SQ FT
    # ------------------------------------------------

    price_per_sqft = prediction / area


    col1, col2, col3 = st.columns(3)


    with col1:
        st.metric(
            "Estimated Price",
            f"₹ {prediction:,.0f}"
        )


    with col2:
        st.metric(
            "Area",
            f"{area:,} Sq.Ft"
        )


    with col3:
        st.metric(
            "Price / Sq.Ft",
            f"₹ {price_per_sqft:,.0f}"
        )


    # ------------------------------------------------
    # SIMILAR PROPERTY RECOMMENDATIONS
    # ------------------------------------------------

    st.subheader(
        "🏡 Similar Properties"
    )


    recommendation_df = df[
        (df["Locality"] == locality)
    ].copy()


    if bhk > 0:

        recommendation_df = recommendation_df[
            recommendation_df["BHK"] == bhk
        ]


    recommendation_df["AreaDifference"] = abs(
        recommendation_df["AreaSqFt"] - area
    )


    recommendation_df = recommendation_df.sort_values(
        "AreaDifference"
    )


    recommendation_df = recommendation_df.head(5)


    if recommendation_df.empty:

        st.warning(
            "No similar properties found."
        )

    else:

        for _, row in recommendation_df.iterrows():

            st.markdown("---")

            st.markdown(
                f"### 🏠 {row['PropertyName']}"
            )

            st.write(
                f"📍 Location: {row['Locality']}"
            )

            st.write(
                f"🏢 Builder: {row['Builder']}"
            )

            st.write(
                f"📐 Area: {row['AreaSqFt']:,.0f} Sq.Ft"
            )

            st.write(
                f"🛏️ BHK: {int(row['BHK'])}"
            )

            st.write(
                f"🚿 Bathrooms: {int(row['Bathrooms'])}"
            )

            st.write(
                f"💰 Price: ₹ {row['PriceINR']:,.0f}"
            )