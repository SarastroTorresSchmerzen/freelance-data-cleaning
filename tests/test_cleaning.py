
import pandas as pd

from src.cleaning import (
    normalize_text_columns,
    convert_numeric_columns,
    parse_date_column
)

from src.quality_checks import (
    generate_quality_flags,
    identify_records_for_review
)

from src.pipeline import run_cleaning_pipeline

from src.export import export_cleaning_results


def test_normalize_text_columns():

    df = pd.DataFrame({
        "customer": ["  juan lopez ", " MARIA GOMEZ "]
    })

    result = normalize_text_columns(
        df,
        ["customer"]
    )

    assert result["customer"].tolist() == [
        "Juan Lopez",
        "Maria Gomez"
    ]


def test_convert_numeric_columns():

    df = pd.DataFrame({
        "unit_price": ["25.50", "15", "invalid"]
    })

    result = convert_numeric_columns(
        df,
        ["unit_price"]
    )

    assert result["unit_price"].iloc[0] == 25.50
    assert result["unit_price"].iloc[1] == 15.0
    assert pd.isna(result["unit_price"].iloc[2])



def test_parse_date_column():

    df = pd.DataFrame({
        "order_date": [
            "2026-09-01",
            "01/09/2026",
            "04-09-2026",
            "invalid"
        ]
    })

    result = parse_date_column(
        df,
        "order_date"
    )

    assert result["order_date"].iloc[0] == pd.Timestamp("2026-09-01")
    assert result["order_date"].iloc[1] == pd.Timestamp("2026-09-01")
    assert result["order_date"].iloc[2] == pd.Timestamp("2026-09-04")
    assert pd.isna(result["order_date"].iloc[3])


def test_generate_quality_flags():

    df = pd.DataFrame({
        "customer": ["Ana Perez", None, "Ana Perez"],
        "product": ["Keyboard", "Mouse", "Keyboard"],
        "quantity": [2, 1, 2],
        "unit_price": [25.50, 15.00, 25.50],
        "order_date": pd.to_datetime([
            "2026-09-01",
            "2026-09-02",
            "2026-09-01"
        ]),
        "city": ["Santiago", "Santiago", "Santiago"]
    })

    flags = generate_quality_flags(df)

    assert flags["missing_customer"].tolist() == [
        False, True, False
    ]

    assert flags["missing_product"].sum() == 0
    assert flags["missing_price"].sum() == 0
    assert flags["invalid_quantity"].sum() == 0
    assert flags["possible_duplicate"].sum() == 2


def test_identify_records_for_review():

    df = pd.DataFrame({
        "customer": [
            "Ana Perez",
            None,
            "Juan Lopez",
            "Juan Lopez"
        ],
        "product": [
            "Keyboard",
            "Mouse",
            "Monitor",
            "Monitor"
        ],
        "quantity": [2, 1, 1, 1],
        "unit_price": [25.50, 15.00, 180.00, 180.00],
        "order_date": pd.to_datetime([
            "2026-09-01",
            "2026-09-02",
            "2026-09-03",
            "2026-09-03"
        ]),
        "city": [
            "Santiago",
            "Santiago",
            "Valparaiso",
            "Valparaiso"
        ]
    })

    quality_flags = generate_quality_flags(df)

    result = identify_records_for_review(
        df,
        quality_flags
    )

    assert result["review_required"].tolist() == [
        False, True, True, True
    ]

    assert result["review_required"].sum() == 3



def test_run_cleaning_pipeline():

    df = pd.DataFrame({
        "order_id": [1001, 1002, 1003],
        "customer": ["Ana Perez", None, "Juan Lopez"],
        "product": ["Keyboard", "Mouse", "Monitor"],
        "quantity": [2, 1, 0],
        "unit_price": ["25.50", "15.00", "180.00"],
        "order_date": [
            "2026-09-01",
            "01/09/2026",
            "2026-09-03"
        ],
        "city": ["Santiago", "Santiago", "Valparaiso"]
    })

    result = run_cleaning_pipeline(df)

    assert result.shape == (3, 13)

    assert result["review_required"].sum() == 2

    assert result["missing_customer"].sum() == 1

    assert result["invalid_quantity"].sum() == 1

    assert pd.api.types.is_datetime64_any_dtype(
        result["order_date"]
    )



def test_export_cleaning_results(tmp_path):

    df = pd.DataFrame({
        "order_id": [1001, 1002],
        "customer": ["Ana Perez", None],
        "product": ["Keyboard", None],
        "quantity": [2, 1],
        "unit_price": [25.50, 15.00],
        "order_date": pd.to_datetime([
            "2026-09-01",
            "2026-09-02"
        ]),
        "city": ["Santiago", "Santiago"],
        "missing_customer": [False, True],
        "missing_product": [False, True],
        "missing_price": [False, False],
        "invalid_quantity": [False, False],
        "possible_duplicate": [False, False],
        "review_required": [False, True]
    })

    # Execute the export function
    clean_path, review_path = export_cleaning_results(
        df,
        output_dir=tmp_path
    )

    # Check that both files exist
    assert clean_path.exists()
    assert review_path.exists()

    # Read the exported files
    df_clean = pd.read_csv(clean_path)
    df_review = pd.read_csv(review_path)

    # Validate the cleaned dataset
    assert df_clean.shape == (2, 7)
    assert df_clean.loc[1, "customer"] == "Unknown"
    assert df_clean.loc[1, "product"] == "Unknown"

    # Validate the quality review dataset
    assert df_review.shape == (2, 13)
    assert df_review["review_required"].sum() == 1
