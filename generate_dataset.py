import pandas as pd
import random
import os

random.seed(42)

# -----------------------------
# Hyderabad Locations
# -----------------------------

localities = {
    "Gachibowli": 8500,
    "Financial District": 9000,
    "Kondapur": 7500,
    "Madhapur": 8200,
    "Kukatpally": 5600,
    "Miyapur": 5000,
    "Manikonda": 5200,
    "Narsingi": 6100,
    "Kokapet": 7800,
    "Tellapur": 5400,
    "Bachupally": 4300,
    "Hitech City": 9000,
    "Jubilee Hills": 12500,
    "Banjara Hills": 11500,
    "Begumpet": 7000,
    "Secunderabad": 4800,
    "Uppal": 4200,
    "LB Nagar": 4000,
    "Kompally": 3900,
    "Shamshabad": 3500
}

# -----------------------------
# Builders
# -----------------------------

builders = [
    "Aparna",
    "My Home",
    "Prestige",
    "Rajapushpa",
    "Ramky",
    "Lodha",
    "Godrej",
    "Brigade",
    "NCC",
    "ASBL",
    "Vasavi",
    "Sumadhura",
    "Vertex",
    "Candeur"
]

# -----------------------------
# Property Names
# -----------------------------

property_names = [
    "Aparna CyberLife",
    "My Home Avatar",
    "Prestige High Fields",
    "Rajapushpa Provincia",
    "My Home Bhooja",
    "Ramky One Genext",
    "Lodha Bellezza",
    "Godrej Icon",
    "Brigade Gateway",
    "NCC Urban One",
    "ASBL Spire",
    "Vasavi Atlantis",
    "Sumadhura Horizon",
    "Vertex Viraat"
]

data = []

# -----------------------------
# Generate 200 Properties
# -----------------------------

for i in range(200):

    property_type = random.choices(
        [
            "Apartment",
            "Villa",
            "Independent House",
            "Open Plot"
        ],
        weights=[60, 15, 15, 10]
    )[0]

    locality = random.choice(list(localities.keys()))

    base_rate = localities[locality]

    # -------------------------
    # Apartment
    # -------------------------

    if property_type == "Apartment":

        bhk = random.choice([1, 2, 2, 3, 3, 4, 5])

        area = random.randint(
            650,
            2800
        )

        bathrooms = min(
            5,
            max(1, bhk)
        )

        age = random.randint(
            0,
            15
        )

        parking = random.choice(
            ["Yes", "No"]
        )

        furnishing = random.choice(
            [
                "Unfurnished",
                "Semi-Furnished",
                "Fully Furnished"
            ]
        )

        price_rate = base_rate * random.uniform(
            0.90,
            1.15
        )

        property_name = random.choice(
            property_names
        )

        builder = random.choice(
            builders
        )

    # -------------------------
    # Villa
    # -------------------------

    elif property_type == "Villa":

        bhk = random.choice(
            [3, 4, 4, 5, 6]
        )

        area = random.randint(
            1800,
            5000
        )

        bathrooms = random.choice(
            [3, 4, 5, 6]
        )

        age = random.randint(
            0,
            12
        )

        parking = "Yes"

        furnishing = random.choice(
            [
                "Semi-Furnished",
                "Fully Furnished"
            ]
        )

        price_rate = base_rate * random.uniform(
            1.20,
            1.50
        )

        property_name = (
            "Luxury Villa " +
            str(i + 1)
        )

        builder = random.choice(
            builders
        )

    # -------------------------
    # Independent House
    # -------------------------

    elif property_type == "Independent House":

        bhk = random.choice(
            [2, 3, 3, 4, 5]
        )

        area = random.randint(
            1000,
            3500
        )

        bathrooms = random.choice(
            [2, 3, 4, 5]
        )

        age = random.randint(
            0,
            20
        )

        parking = random.choice(
            ["Yes", "No"]
        )

        furnishing = random.choice(
            [
                "Unfurnished",
                "Semi-Furnished",
                "Fully Furnished"
            ]
        )

        price_rate = base_rate * random.uniform(
            1.00,
            1.30
        )

        property_name = (
            "Independent House " +
            str(i + 1)
        )

        builder = "Individual"

    # -------------------------
    # Open Plot
    # -------------------------

    else:

        bhk = 0

        area = random.randint(
            900,
            6000
        )

        bathrooms = 0

        age = 0

        parking = "No"

        furnishing = "Unfurnished"

        price_rate = base_rate * random.uniform(
            0.60,
            0.85
        )

        property_name = (
            locality +
            " Open Plot " +
            str(i + 1)
        )

        builder = "Individual"

    # -------------------------
    # Price Calculation
    # -------------------------

    price = (
        area *
        price_rate
    )

    # BHK effect

    if bhk > 1:
        price *= (
            1 +
            (bhk - 1) * 0.025
        )

    # Furnishing effect

    if furnishing == "Fully Furnished":

        price *= 1.08

    elif furnishing == "Semi-Furnished":

        price *= 1.04

    # Parking effect

    if parking == "Yes":

        price *= 1.025

    # Age effect

    price *= (
        1 -
        age * 0.007
    )

    # Small random variation

    price *= random.uniform(
        0.96,
        1.04
    )

    price = max(
        500000,
        int(
            round(
                price / 5000
            ) * 5000
        )
    )

    data.append(
        [
            property_type,
            property_name,
            builder,
            locality,
            "Hyderabad",
            area,
            bhk,
            bathrooms,
            parking,
            age,
            furnishing,
            price
        ]
    )


# -----------------------------
# Create DataFrame
# -----------------------------

columns = [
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

df = pd.DataFrame(
    data,
    columns=columns
)

# Rate per square foot

df["RatePerSqFt"] = (
    df["PriceINR"] /
    df["AreaSqFt"]
).round(2)

# -----------------------------
# Create database folder
# -----------------------------

os.makedirs(
    "database",
    exist_ok=True
)

# -----------------------------
# Save Excel
# -----------------------------

file_path = (
    "database/"
    "Hyderabad_Property_Clean.xlsx"
)

df.to_excel(
    file_path,
    index=False
)

print(
    "Dataset created successfully!"
)

print(
    "Total properties:",
    len(df)
)

print(
    "Saved at:",
    file_path
)