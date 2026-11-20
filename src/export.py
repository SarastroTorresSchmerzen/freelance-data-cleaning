
from pathlib import Path


def export_cleaning_results(df_review, output_dir=None):
    """
    Export cleaned data and data quality review files.
    """

    # Define the output directory
    if output_dir is None:
        output_dir = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "processed"
        )
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Select the original dataset columns
    original_columns = [
        "order_id",
        "customer",
        "product",
        "quantity",
        "unit_price",
        "order_date",
        "city"
    ]

    # Prepare the cleaned dataset
    df_clean = df_review[original_columns].copy()

    df_clean["customer"] = df_clean["customer"].fillna("Unknown")
    df_clean["product"] = df_clean["product"].fillna("Unknown")

    # Export both files
    clean_path = output_dir / "sales_cleaned.csv"
    review_path = output_dir / "sales_quality_review.csv"

    df_clean.to_csv(clean_path, index=False)
    df_review.to_csv(review_path, index=False)

    return clean_path, review_path
