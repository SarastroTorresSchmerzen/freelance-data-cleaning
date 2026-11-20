
from src.cleaning import clean_sales_data
from src.quality_checks import (
    generate_quality_flags,
    identify_records_for_review
)


def run_cleaning_pipeline(df):
    """
    Execute the complete data cleaning and quality assessment workflow.
    """

    # Step 1: Clean and normalize the dataset
    df_clean = clean_sales_data(df)

    # Step 2: Generate data quality flags
    quality_flags = generate_quality_flags(df_clean)

    # Step 3: Identify records requiring review
    df_review = identify_records_for_review(
        df_clean,
        quality_flags
    )

    return df_review
