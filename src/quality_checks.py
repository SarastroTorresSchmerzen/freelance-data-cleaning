
import pandas as pd


def generate_quality_flags(df):
    """
    Generate data quality flags for a sales dataset.
    """
    quality_flags = pd.DataFrame(index=df.index)

    quality_flags["missing_customer"] = df["customer"].isna()

    quality_flags["missing_product"] = df["product"].isna()

    quality_flags["missing_price"] = df["unit_price"].isna()

    quality_flags["invalid_quantity"] = df["quantity"] <= 0

    duplicate_columns = [
        "customer",
        "product",
        "quantity",
        "unit_price",
        "order_date",
        "city"
    ]

    quality_flags["possible_duplicate"] = df.duplicated(
        subset=duplicate_columns,
        keep=False
    )

    return quality_flags



def identify_records_for_review(df, quality_flags):
    """
    Add quality flags and identify records requiring review.
    """
    df_review = df.copy()

    df_review = df_review.join(quality_flags)

    df_review["review_required"] = quality_flags.any(axis=1)

    return df_review
