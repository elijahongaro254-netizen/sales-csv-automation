import pandas as pd
from pathlib import Path
from datetime import datetime


def clean_and_summarize_sales(input_file: str, output_dir: str = "reports") -> None:
    """
    Automates cleaning of raw branch sales CSV files and exports:
    1. A standardized, deduplicated clean dataset.
    2. A branch-by-branch executive revenue summary.
    """
    input_path = Path(input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    # Load raw data
    df = pd.read_csv(input_path)

    # 1. Standardize column names
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    # 2. Remove exact duplicate transactions and rows missing critical values
    df = df.drop_duplicates()
    df = df.dropna(subset=["branch", "amount"])

    # 3. Clean currency formatting and enforce numeric types
    df["amount"] = (
        df["amount"]
        .astype(str)
        .str.replace(r"[^\d.-]", "", regex=True)
        .astype(float)
    )
    df["branch"] = df["branch"].str.strip().str.title()

    # 4. Generate branch performance summary
    summary = (
        df.groupby("branch", as_index=False)
        .agg(
            total_transactions=("amount", "count"),
            total_revenue=("amount", "sum"),
            average_order_value=("amount", "mean"),
        )
        .sort_values(by="total_revenue", ascending=False)
    )

    # 5. Export clean outputs with timestamp
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")

    clean_file = out_path / f"cleaned_sales_{timestamp}.csv"
    summary_file = out_path / f"executive_summary_{timestamp}.csv"

    df.to_csv(clean_file, index=False)
    summary.to_csv(summary_file, index=False)

    print(f"[SUCCESS] Cleaned data saved to: {clean_file}")
    print(f"[SUCCESS] Summary report saved to: {summary_file}")


if __name__ == "__main__":
    clean_and_summarize_sales("raw_branch_sales.csv")
