let
    Source  = Excel.Workbook(File.Contents("C:\airline_project\data\raw\Passenger_Information.xlsx"), true, true),
    Sheet   = Source{[Item = "passenger_information", Kind = "Sheet"]}[Data],
    Typed   = Table.TransformColumnTypes(Sheet, {{"PassengerID", Int64.Type}, {"FlightID", Int64.Type}, {"SeatNumber", type text}}),
    Trimmed = Table.TransformColumns(Typed, {{"SeatNumber", Text.Trim, type text}}),
    NoBlank = Table.SelectRows(Trimmed, each [PassengerID] <> null and [FlightID] <> null and [SeatNumber] <> null),
    NoDupes = Table.Distinct(NoBlank, {"PassengerID"})
in
    NoDupes
