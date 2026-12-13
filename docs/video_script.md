# Video script (the assignment asks for under 5 minutes, face clearly visible)

Record screen + face (Teams/Zoom recording, or Xbox Game Bar Win+G for the screen and a face camera overlay). Speak simply. About 4 minutes.

| Time | Say and show |
|---|---|
| 0:00 | "Hi, I am Salil Gokhale. This is my Airline Performance Analysis project in Power BI." Show the problem statement in one line. |
| 0:20 | Data: 3 tables: Flights 200, Passengers 100, Tickets 50. Mention that the files were Excel, no duplicates or blanks found, and FlightNumber is not unique so FlightID is the key. |
| 0:50 | Power Query: conditional column (best / to be improved), Column From Examples (FlightNo), Replace Values (On-Time), merge Passengers with Flights, merged key SeatNumber-PassengerID. |
| 1:40 | Model view: relationships Flights 1 to many Passengers and Tickets. Explain one-to-many in one sentence. |
| 2:00 | DAX: Total Tickets 50, FL5011 returns 0 because that flight is not in the data (say it clearly), Best Flights table 82 rows. |
| 2:25 | Page 1 visuals, then use the slicers. Page 2: decomposition tree and Q&A. Show bookmark and drill-through. |
| 3:20 | Key findings: 41% on time, Airline B best, Airline A worst, only 34% tickets confirmed, 23 passengers on cancelled flights. |
| 3:50 | Service: workspace Airline, RLS Airline A, refresh 5 pm (show only what you really did). Close: "Thank you." |
