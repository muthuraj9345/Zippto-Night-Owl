#!/usr/bin/env python3
"""Reproducible Zippto Night Owl cleaning pipeline.
Usage: python scripts/clean_dataset.py path/to/source.zip [output_directory]
"""
import sys, zipfile, json
from pathlib import Path
import pandas as pd

CITY_MAP = {
    "bengaluru": "Bengaluru", "bangalore": "Bengaluru", "blr": "Bengaluru",
    "mumbai": "Mumbai", "bombay": "Mumbai",
    "gurugram": "Gurugram", "gurgaon": "Gurugram",
    "hyderabad": "Hyderabad", "hyd": "Hyderabad",
}

def standardize_city(series):
    original = series.astype(str).str.strip()
    return original.str.lower().map(CITY_MAP).fillna(original.str.title())

def main(zip_path, output_dir):
    output = Path(output_dir)
    data_dir, report_dir = output / "data", output / "reports"
    data_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as zf:
        orders = pd.read_csv(zf.open("orders.csv"))
        customers = pd.read_csv(zf.open("customers.csv"))
        stores = pd.read_csv(zf.open("stores.csv"))
        riders = pd.read_csv(zf.open("riders.csv"))
        assignments = pd.read_csv(zf.open("experiment_assignment.csv"))
        rider_costs = pd.read_csv(zf.open("cost_rider_by_hour.csv"))
        cost_sheet = json.loads(zf.read("cost_sheet.json"))
        raw_rows = len(orders)
        orders["created_at_raw"] = orders["created_at"].astype(str)
        orders["timestamp_is_utc"] = orders["created_at_raw"].str.endswith("Z")
        utc_rows = int(orders["timestamp_is_utc"].sum())
        app_time = pd.to_datetime(orders["created_at_raw"].where(~orders["timestamp_is_utc"]), errors="coerce").dt.tz_localize("Asia/Kolkata", ambiguous="NaT", nonexistent="NaT")
        utc_time = pd.to_datetime(orders["created_at_raw"].where(orders["timestamp_is_utc"]), utc=True, errors="coerce").dt.tz_convert("Asia/Kolkata")
        orders["created_at_ist"] = app_time
        orders.loc[orders["timestamp_is_utc"], "created_at_ist"] = utc_time[orders["timestamp_is_utc"]]
        orders["city_raw"] = orders["city"]
        orders["city"] = standardize_city(orders["city"])
        orders["_priority"] = orders["source_system"].map({"app": 0, "legacy_pos": 1}).fillna(2)
        orders = orders.sort_values("_priority", kind="stable")
        duplicate_mask = orders.duplicated(["order_id", "status"], keep="first")
        duplicate_rows_removed = int(duplicate_mask.sum())
        deduped = orders.loc[~duplicate_mask].copy()
        test_mask = deduped["is_test"].fillna(False).astype(bool)
        test_rows_removed = int(test_mask.sum())
        cleaned = deduped.loc[~test_mask].copy().drop(columns=["_priority"])
        cleaned["created_at_ist"] = cleaned["created_at_ist"].map(lambda x: x.isoformat() if pd.notna(x) else "")
        delivered = cleaned[cleaned["status"].str.upper() == "DELIVERED"].copy()
        def clean_dimension(frame):
            frame = frame.copy()
            if "city" in frame.columns:
                frame["city_raw"] = frame["city"]
                frame["city"] = standardize_city(frame["city"])
            return frame
        cleaned.to_csv(data_dir / "cleaned_transactions.csv", index=False)
        delivered.to_csv(data_dir / "cleaned_delivered_orders.csv", index=False)
        clean_dimension(customers).to_csv(data_dir / "customers_cleaned.csv", index=False)
        clean_dimension(stores).to_csv(data_dir / "stores_cleaned.csv", index=False)
        clean_dimension(riders).to_csv(data_dir / "riders_cleaned.csv", index=False)
        assignments.to_csv(data_dir / "experiment_assignment.csv", index=False)
        rider_costs.to_csv(data_dir / "cost_rider_by_hour.csv", index=False)
        (data_dir / "cost_sheet.json").write_text(json.dumps(cost_sheet, indent=2), encoding="utf-8")
        (report_dir / "questions.md").write_bytes(zf.read("questions.md"))
        (report_dir / "README_source.md").write_bytes(zf.read("README.md"))
        report = {
            "raw_order_rows": raw_rows, "utc_timestamp_rows": utc_rows,
            "duplicate_rows_removed": duplicate_rows_removed,
            "test_rows_removed_after_deduplication": test_rows_removed,
            "cleaned_transaction_rows": len(cleaned), "cleaned_delivered_orders": len(delivered),
            "status_counts_after_cleaning": cleaned["status"].value_counts().to_dict(),
            "unparsed_timestamps_after_cleaning": int((cleaned["created_at_ist"] == "").sum()),
            "delivered_orders_by_city": delivered["city"].value_counts().to_dict(),
        }
        (report_dir / "cleaning_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(json.dumps(report, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python scripts/clean_dataset.py source.zip [output_directory]")
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "zippto_cleaned_dataset")
