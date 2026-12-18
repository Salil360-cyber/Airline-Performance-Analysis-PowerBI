# Airline Performance Analysis (Power BI)

Power BI report on airline operations: flights, passengers and ticket bookings. 200 flights, 100 passengers and 50 tickets are
cleaned in Power Query, modelled with relationships and analysed with DAX. The report is planned as 4 interactive pages with slicers,
bookmarks, a drill-through page and row-level security (the `.pbix` is not built yet, see Status).

> **Status:** data preparation, Power Query code, DAX and the verified numbers are in this repo. The report file (`.pbix`) and
> screenshots are added in `report/` and `docs/screenshots/` by the author after building it in Power BI Desktop (see the step-by-step guide).

> **How this was built:** with AI assistance. AI tools (such as Claude, ChatGPT or Gemini) helped with the code, formulas, data and documentation. Author: Salil Gokhale.

## Planned page 1 layout (mock-up, not a screenshot)
![Layout mock-up](docs/dashboard_layout_mockup.png)

This picture is a drawn layout preview with the verified numbers. Real Power BI screenshots go in `docs/screenshots/` after the report is built.

## Data
| Table | Rows | Columns |
|---|---|---|
| Flights | 200 | FlightID, FlightNumber, Airline, Destination, Status |
| Passengers | 100 | PassengerID, FlightID, SeatNumber |
| Tickets | 50 | TicketID, FlightID, BookingStatus |

Excel files as received are in `data/raw/`, CSV copies in `data/`. Data checks: no blank cells, no duplicate rows, every FlightID in
Passengers and Tickets exists in Flights. Two things to know: `FlightNumber` is not unique (14 codes are shared by 2 or 3 flights), so
`FlightID` is used as the key; and tickets carry no PassengerID, so passengers and tickets connect only through the flight.

## What was done
| Step | Result |
|---|---|
| Power Query cleaning | Types set, text trimmed, blanks and duplicates removed (0 found) |
| Conditional column | `Flight_Category`: **best** (on time) 82 flights, **to be improved** 118 |
| Column from examples | `FlightNo` from `FlightNumber`, FL1102 -> 1102 |
| Replace values | Status "On Time" -> "On-Time" |
| Merge queries | Passengers + Flights on FlightID = 100 rows; merged key `SeatNumber_PassengerID` (e.g. 38A-1), unique |
| Relationships | Flights (1) -> Passengers (many), Flights (1) -> Tickets (many), single direction |
| DAX | Total Tickets = 50, best flights table = 82 rows, passengers on FL5011 = 0 (flight not in data) |
| Visuals | Multi-row card, bar chart, donut, decomposition tree, Q&A, slicers, bookmarks, drill-through |
| Service | Workspace "Airline", RLS role for Airline A (48 flights, 30 passengers, 11 tickets), daily refresh at 5 pm |

## Key findings
See [`docs/key_findings.md`](docs/key_findings.md). In short: only **41%** of flights are on time; **Airline B** is the most reliable (54% on time,
22% cancelled) and **Airline A** the weakest (31% on time, 37.5% cancelled) while carrying the most passengers (30); only **34%** of tickets are
confirmed; **23 passengers** are on cancelled flights.

## Repo structure
```
data/raw/        the three Excel files as received
data/            flights.csv, passengers.csv, tickets.csv
powerquery/      M code for each query
dax/             measures.dax
docs/            data_dictionary.md, key_findings.md, report_plan.md, video_script.md
scripts/         verify_numbers.py  (pandas check of every number in the report)
results/         verified_numbers.json
```

## Check the numbers
`pip install pandas openpyxl` then `python scripts/verify_numbers.py` prints every total the report should show.

## Limits
Sample data with no dates or times, so delay length and trends over time cannot be analysed. 117 of 200 flights have no passenger record and 158 have no ticket record.
