import pandas as pd
import json
import numpy as np
import numbers
from pathlib import Path

input_path = Path("./A03/orders.csv")
clean_path = Path("./output/clean.csv")
excluded_path = Path("./output/excluded.csv")
summary_path = Path("./output/summary.json")

input_df = pd.read_csv(input_path)
clean_df = pd.DataFrame(columns=["order_id", "customer_id", "revenue_vnd"])
excluded_df = pd.DataFrame(columns=["row", "order_id", "reason"])

processed_order_ids = set()
for indx, row in enumerate(input_df.itertuples(index=False), start=2):
    reason = None
    if row.order_id in processed_order_ids:
        reason = "DUPLICATE"
    elif row.status != "COMPLETED":
        reason = "STATUS"
    elif pd.isna(row.amount) or not isinstance(row.amount, numbers.Number):
        reason = "MISSING_AMOUNT"
    elif int(row.amount) < 0:
        reason = "NEGATIVE_AMOUNT"
    elif row.currency not in ["VND", "USD"]:
        reason = "CURRENCY"

    if reason is not None:
        data = {"row": indx, "order_id": row.order_id, "reason": reason}
        excluded_df = pd.concat([excluded_df, pd.DataFrame([data])], ignore_index=True)
    else:
        revenue_vnd = row.amount if row.currency == "VND" else int(row.amount) * 24300
        data = {
            "order_id": row.order_id,
            "customer_id": row.customer_id,
            "revenue_vnd": revenue_vnd,
        }
        clean_df = pd.concat([clean_df, pd.DataFrame([data])]) #
    
    processed_order_ids.add(row.order_id)


clean_df["revenue_vnd"] = clean_df["revenue_vnd"].astype("Int64")


agg = clean_df.groupby("customer_id")["revenue_vnd"].sum()
summary = {
    "valid_orders": len(clean_df),
    "revenue_vnd": clean_df["revenue_vnd"].sum(),
    "revenue_by_customer": agg.to_dict(),
}

# Write output
clean_df.to_csv(clean_path, index=False)
excluded_df.to_csv(excluded_path, index=False)
with open(summary_path, "w") as f:
    json.dump(
        summary,
        f,
        indent=2,
        ensure_ascii=False,
        default=lambda x: x.item() if isinstance(x, np.generic) else str(x),
    )
