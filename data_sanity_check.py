import pandas as pd


def run_sanity_check(
    df: pd.DataFrame,
    dataset_name: str = "Dataset",
    primary_key: str | None = None,
    expected_dtypes: dict[str, str] | None = None,
) -> dict:
    """
    Runs a standardized pre-analysis data quality audit on a Pandas DataFrame.
    Prints a structured console report and returns a summary dictionary.
    """
    separator = "=" * 60
    print(f"\n{separator}")
    print(f"DATA SANITY CHECK REPORT: {dataset_name}")
    print(separator)

    # 1. Dimensions & Grain
    row_count, col_count = df.shape
    print(f"[1] SHAPE: {row_count:,} rows x {col_count} columns")

    if row_count == 0:
        print("    [CRITICAL] DataFrame is empty (0 rows). Halting audit.")
        return {"status": "EMPTY", "rows": 0, "columns": col_count}

    # 2. Exact Row Duplicates
    exact_dupes = int(df.duplicated().sum())
    dupe_pct = (exact_dupes / row_count) * 100
    print(f"[2] EXACT DUPLICATE ROWS: {exact_dupes:,} ({dupe_pct:.2f}%)")

    # 3. Primary Key Integrity (Join Safety)
    pk_dupes = None
    pk_nulls = None
    if primary_key:
        if primary_key not in df.columns:
            print(f"[3] PRIMARY KEY ('{primary_key}'): [ERROR] Column not found in DataFrame.")
        else:
            pk_nulls = int(df[primary_key].isna().sum())
            pk_dupes = int(df[primary_key].duplicated().sum())
            status = "PASS" if (pk_nulls == 0 and pk_dupes == 0) else "FAIL"
            print(
                f"[3] PRIMARY KEY ('{primary_key}'): {status} "
                f"(Nulls: {pk_nulls:,} | Duplicate IDs: {pk_dupes:,})"
            )
    else:
        print("[3] PRIMARY KEY: Not specified (skipped)")

    # 4. Missing Values (Null Audit)
    null_counts = df.isna().sum()
    null_cols = null_counts[null_counts > 0].sort_values(ascending=False)
    print(f"[4] MISSING VALUES: {len(null_cols)} of {col_count} columns contain nulls")
    for col, count in null_cols.items():
        pct = (count / row_count) * 100
        print(f"    - {col}: {count:,} nulls ({pct:.2f}%)")

    # 5. Zero-Variance / Constant Columns
    constant_cols = [col for col in df.columns if df[col].nunique(dropna=True) <= 1]
    print(f"[5] CONSTANT COLUMNS (<=1 unique value): {len(constant_cols)}")
    if constant_cols:
        print(f"    - Flagged: {', '.join(constant_cols)}")

    # 6. Schema & Expected Data Type Validation
    print("[6] SCHEMA & DTYPE AUDIT:")
    dtype_mismatches = []
    if expected_dtypes:
        for col, expected in expected_dtypes.items():
            if col not in df.columns:
                dtype_mismatches.append(f"{col} (MISSING COLUMN)")
            else:
                actual = str(df[col].dtype)
                if actual != expected:
                    dtype_mismatches.append(f"{col} (expected '{expected}', got '{actual}')")
        if dtype_mismatches:
            print("    - [WARNING] Schema mismatches detected:")
            for mismatch in dtype_mismatches:
                print(f"      * {mismatch}")
        else:
            print("    - All expected column dtypes matched.")
    else:
        for col, dtype in df.dtypes.items():
            print(f"    - {col}: {dtype}")

    # 7. Numeric Range Sanity Check (Min / Median / Max)
    numeric_cols = df.select_dtypes(include="number").columns
    print(f"[7] NUMERIC RANGE CHECK ({len(numeric_cols)} numeric columns):")
    for col in numeric_cols:
        col_min = df[col].min()
        col_med = df[col].median()
        col_max = df[col].max()
        print(f"    - {col}: min={col_min:,.2f} | median={col_med:,.2f} | max={col_max:,.2f}")

    print(f"{separator}\n")

    return {
        "dataset": dataset_name,
        "rows": row_count,
        "columns": col_count,
        "exact_duplicates": exact_dupes,
        "pk_nulls": pk_nulls,
        "pk_duplicates": pk_dupes,
        "columns_with_nulls": len(null_cols),
        "constant_columns": constant_cols,
        "dtype_mismatches": dtype_mismatches,
    }


if __name__ == "__main__":
    # Example usage with sample synthetic data
    sample_data = pd.DataFrame(
        {
            "customer_id":,
            "age": [34, 52, 52, -5],
            "spend": [450.0, 1200.5, 1200.5, None],
            "country": ["US", "US", "US", "US"],
        }
    )

    run_sanity_check(
        df=sample_data,
        dataset_name="Sample_Ingestion_Check",
        primary_key="customer_id",
        expected_dtypes={"customer_id": "int64", "age": "int64", "spend": "float64"},
    )
