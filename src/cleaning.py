
import pandas as pd


def normalize_text_columns(df, columns):
    """
    Standardize text columns by removing extra whitespace
    and applying title case.
    """
    df = df.copy()

    for column in columns:
        df[column] = (
            df[column]
            .str.strip()
            .str.title()
        )

    return df


def convert_numeric_columns(df, columns):
    """
    Convert specified columns to numeric values.
    Invalid values are replaced with NaN.
    """
    df = df.copy()

    for column in columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    return df


def parse_date_column(df, column):
    """
    Parse dates using explicitly defined date formats.
    Invalid dates are converted to NaT.
    """
    df = df.copy()

    raw_dates = df[column].astype("string").str.strip()

    parsed_dates = pd.Series(
        pd.NaT,
        index=df.index,
        dtype="datetime64[ns]"
    )

    date_formats = [
        (r"^\d{4}-\d{2}-\d{2}$", "%Y-%m-%d"),
        (r"^\d{2}/\d{2}/\d{4}$", "%d/%m/%Y"),
        (r"^\d{2}-\d{2}-\d{4}$", "%d-%m-%Y")
    ]

    for pattern, date_format in date_formats:
        mask = raw_dates.str.match(pattern, na=False)

        parsed_dates.loc[mask] = pd.to_datetime(
            raw_dates.loc[mask],
            format=date_format,
            errors="coerce"
        )

    df[column] = parsed_dates

    return df


def clean_sales_data(df):
    """
    Apply the complete cleaning workflow to a sales dataset.
    """
    df = normalize_text_columns(
        df,
        ["customer", "product", "city"]
    )

    df = convert_numeric_columns(
        df,
        ["unit_price"]
    )

    df = parse_date_column(
        df,
        "order_date"
    )

    return df
