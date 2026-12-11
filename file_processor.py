import csv
import json

approved_credits = []

with open("transactions.csv", mode="r", newline="") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        amount = float(row["amount"])
        if row["status"] == "COMPLETED" and amount >= 10000:
            approved_credits.append({
                "transaction_id": row["tx_id"],
                "client": row["account"],
                "amount": amount
                })

with open("approved_payouts.json", mode="w") as json_file:
    json.dump(approved_credits, json_file, indent=4)

print(f"Exported {len(approved_credits)} high-value payouts to JSON.")                    