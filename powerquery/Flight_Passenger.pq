// Task 4: Merge Queries as New (Passengers LEFT OUTER Flights on FlightID) + merged key column.
// Needs the queries "Passengers" and "Flights" above. Expected: 100 rows.
let
    Merged   = Table.NestedJoin(Passengers, {"FlightID"}, Flights, {"FlightID"}, "Flights", JoinKind.LeftOuter),
    Expanded = Table.ExpandTableColumn(Merged, "Flights", {"FlightNumber", "FlightNo", "Airline", "Destination", "Status", "Flight_Category"}),
    // unique passenger id: SeatNumber + "-" + PassengerID, e.g. 38A-1
    Key      = Table.AddColumn(Expanded, "SeatNumber_PassengerID", each [SeatNumber] & "-" & Text.From([PassengerID]), type text)
in
    Key
