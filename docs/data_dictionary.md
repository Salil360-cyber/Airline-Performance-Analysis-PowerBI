# Data dictionary

| Table | Rows | Column | Meaning |
|---|---|---|---|
| Flights | 200 | FlightID | Unique id of a flight record (1001 to 1200). Key of the model |
| | | FlightNumber | Flight code such as FL1102. **Not unique**: 14 codes are used by 2 or 3 different flight records |
| | | Airline | Airline A, B, C or D |
| | | Destination | Houston, Phoenix, Los Angeles, New York, Chicago |
| | | Status | On Time / Delayed / Cancelled (shown as On-Time after the replace step) |
| | | Flight_Category (added) | `best` if the flight was on time, else `to be improved` |
| | | FlightNo (added) | Digits of FlightNumber, e.g. 1102 |
| Passengers | 100 | PassengerID | Unique id of a passenger (1 to 100) |
| | | FlightID | Flight the passenger is on |
| | | SeatNumber | Seat such as 38A. Repeats across flights, unique only inside one flight |
| Tickets | 50 | TicketID | Unique id of a booking (5001 to 5050) |
| | | FlightID | Flight booked |
| | | BookingStatus | Confirmed / Pending / Cancelled |
| Flight_Passenger | 100 | all Passenger columns + Airline, Destination, Status, ... | Task 4 merge. SeatNumber_PassengerID (for example 38A-1) is the merged unique key |

## Things to know about the data
* The three Excel files have no empty cells and no duplicate rows. The cleaning steps are still done (and shown in the video), they just remove 0 rows.
* The assignment says CSV files, but the files given are Excel (.xlsx). CSV copies made from them are in `data/`.
* Tickets have **no PassengerID**, so a ticket cannot be tied to one passenger. Both tables connect only through the flight.
* Only 83 of the 200 flights have a passenger record and only 42 have a ticket record, so passenger and ticket numbers describe the sample given, not the whole airline.
* Flight FL5011 (named in the assignment) is not in the data. FlightID 5011 does not exist either.
