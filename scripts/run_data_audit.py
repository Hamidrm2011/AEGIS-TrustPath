from pathlib import Path
import json
import pandas as pd

DATA_PATH = Path("data/raw/synthetic_human_risk_dataset.csv")
OUTPUT_PATH = Path("outputs/metrics/data_audit_summary.json")

def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)
    summary = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "dtypes": {k: str(v) for k, v in df.dtypes.items()},
        "missing_values": {k: int(v) for k, v in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_values": {k: int(v) for k, v in df.nunique(dropna=False).items()},
    }

    if "risk_label" in df.columns:
        summary["risk_label_distribution"] = {
            str(k): int(v) for k, v in df["risk_label"].value_counts(dropna=False).items()
        }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
