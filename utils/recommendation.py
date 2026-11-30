def recommend_properties(
    data,
    property_type,
    locality,
    area,
    bhk,
    number_of_properties=5
):

    # Filter by property type

    recommendations = data[
        data["PropertyType"] ==
        property_type
    ].copy()

    # First preference:
    # Same locality

    same_locality = recommendations[
        recommendations["Locality"].str.lower()
        ==
        locality.lower()
    ]

    if not same_locality.empty:

        recommendations = same_locality

    # Difference in area

    recommendations["AreaDifference"] = (
        recommendations["AreaSqFt"] -
        area
    ).abs()

    # Difference in BHK

    recommendations["BHKDifference"] = (
        recommendations["BHK"] -
        bhk
    ).abs()

    # Sort by closest BHK
    # and closest area

    recommendations = recommendations.sort_values(
        by=[
            "BHKDifference",
            "AreaDifference"
        ]
    )

    recommendations = recommendations.head(
        number_of_properties
    )

    recommendations = recommendations.drop(
        columns=[
            "AreaDifference",
            "BHKDifference"
        ]
    )

    return recommendations