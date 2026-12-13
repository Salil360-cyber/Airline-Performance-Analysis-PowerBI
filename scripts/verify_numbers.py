"""Recomputes, in pandas, every number the Power BI report should show.
Use it to check your Power BI results. Run: python scripts/verify_numbers.py
Also writes the CSV copies of the three Excel files into data/."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = ROOT / "data" / "raw"
f = pd.read_excel(raw / "Flight_Information.xlsx")
p = pd.read_excel(raw / "Passenger_Information.xlsx")
t = pd.read_excel(raw / "Ticket_Information.xlsx")
for name, df in [("flights", f), ("passengers", p), ("tickets", t)]:
    df.to_csv(ROOT / "data" / f"{name}.csv", index=False)

R = {}
# --- Task 1: cleaning checks (the files are already clean)
R["rows"] = {"flights": len(f), "passengers": len(p), "tickets": len(t)}
R["cleaning"] = {"duplicate_rows": int(f.duplicated().sum() + p.duplicated().sum() + t.duplicated().sum()),
                 "null_cells": int(f.isna().sum().sum() + p.isna().sum().sum() + t.isna().sum().sum()),
                 "flightnumbers_used_by_more_than_one_flight": int(f.FlightNumber.duplicated(keep=False).sum() // 1),
                 "distinct_flightnumbers_repeated": int(f.FlightNumber[f.FlightNumber.duplicated()].nunique())}
# --- Task 2 / 3
f["Flight_Category"] = f.Status.map(lambda s: "best" if s == "On Time" else "to be improved")
f["FlightNo"] = f.FlightNumber.str[2:]
f["Status"] = f.Status.replace({"On Time": "On-Time"})
R["status"] = f.Status.value_counts().to_dict()
R["category"] = f.Flight_Category.value_counts().to_dict()
R["sample_flightno"] = f[["FlightNumber", "FlightNo"]].head(3).values.tolist()
# --- Task 4: merge (Passengers left-join Flights) + key
m = p.merge(f, on="FlightID", how="left")
m["SeatNumber_PassengerID"] = m.SeatNumber + "-" + m.PassengerID.astype(str)
R["merged_rows"] = len(m)
R["merged_key_unique"] = bool(m.SeatNumber_PassengerID.is_unique)
R["merged_key_sample"] = m.SeatNumber_PassengerID.head(3).tolist()
# --- Task 6: DAX
R["total_flights"] = len(f); R["total_passengers"] = len(p); R["total_tickets"] = len(t)
R["best_flights"] = int((f.Flight_Category == "best").sum())
R["fl5011_passengers"] = int(p.merge(f, on="FlightID").query("FlightNumber == 'FL5011'").shape[0])
R["fl5011_exists"] = bool((f.FlightNumber == "FL5011").any())
pm = p.merge(f, on="FlightID")
top = pm.groupby("FlightNumber").size().sort_values(ascending=False)
R["example_flightnumber_passengers"] = {k: int(v) for k, v in top.head(3).items()}
# --- Task 7/8/9
air = f.groupby("Airline").agg(flights=("FlightID", "count"), best=("Flight_Category", lambda s: int((s == "best").sum())))
air["passengers"] = pm.groupby("Airline").size()
tm = t.merge(f, on="FlightID")
air["tickets"] = tm.groupby("Airline").size()
air = air.fillna(0).astype(int)
R["by_airline"] = air.to_dict("index")
R["tickets_by_status"] = t.BookingStatus.value_counts().to_dict()
R["flights_by_destination"] = f.Destination.value_counts().to_dict()
R["passengers_by_destination"] = pm.Destination.value_counts().to_dict()
R["flights_airline_destination"] = {a: g.Destination.value_counts().to_dict() for a, g in f.groupby("Airline")}
R["status_by_airline"] = pd.crosstab(f.Airline, f.Status).to_dict("index")
R["cancel_rate_by_airline_pct"] = (pd.crosstab(f.Airline, f.Status, normalize="index")["Cancelled"] * 100).round(1).to_dict()
# --- extra insights
R["flights_without_passenger_record"] = int((~f.FlightID.isin(p.FlightID)).sum())
R["flights_without_ticket_record"] = int((~f.FlightID.isin(t.FlightID)).sum())
R["passengers_on_cancelled_flights"] = int((pm.Status == "Cancelled").sum())
R["confirmed_tickets_on_cancelled_flights"] = int(((tm.BookingStatus == "Confirmed") & (tm.Status == "Cancelled")).sum())
R["passenger_status_split"] = pm.Status.value_counts().to_dict()
# --- Task 10: RLS (Airline A)
a = f.Airline == "Airline A"
R["rls_airline_a"] = {"flights": int(a.sum()), "passengers": int((pm.Airline == "Airline A").sum()), "tickets": int((tm.Airline == "Airline A").sum())}
(ROOT / "results" / "verified_numbers.json").write_text(json.dumps(R, indent=2, default=str))
print(json.dumps(R, indent=2, default=str))
