# Key findings (all numbers verified with `scripts/verify_numbers.py`)

1. **Only 41% of flights are on time** (82 of 200). 29% are delayed (58) and 30% are cancelled (60).
2. **Airline B is the most reliable**: 22 of 41 flights on time (54%) and the lowest cancellation rate (22%).
   **Airline A is the weakest**: 15 of 48 on time (31%) and 37.5% cancelled.
3. **Airline A also carries the most passengers (30 of 100)** even though Airline D has more flights (62). Passengers are
   concentrated on the airline with the worst cancellation record.
4. **Only 17 of 50 tickets (34%) are confirmed**. 19 (38%) are cancelled and 14 (28%) are still pending.
5. **23 of the 100 passengers are on flights that were cancelled**, and 5 confirmed tickets belong to cancelled flights.
   Those are the customers who need re-booking first.
6. Phoenix has the most passengers (30) although it does not have the most flights (42, Houston has 43).
   Los Angeles has 42 flights but only 11 passengers.
7. Airline D flies the most routes to Los Angeles (16) and Chicago (15). Airline A's biggest destination is Houston (14).

## Limits
* 117 of 200 flights have no passenger record and 158 have no ticket record. Passenger and ticket numbers are for the sample provided.
* Tickets cannot be linked to individual passengers (no PassengerID in the ticket table).
* One snapshot, no dates or times, so delays cannot be measured in minutes or compared over time.
