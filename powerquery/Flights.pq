let
    Source   = Excel.Workbook(File.Contents("C:\airline_project\data\raw\Flight_Information.xlsx"), true, true),
    Sheet    = Source{[Item = "flight_information", Kind = "Sheet"]}[Data],
    Typed    = Table.TransformColumnTypes(Sheet, {{"FlightID", Int64.Type}, {"FlightNumber", type text}, {"Airline", type text}, {"Destination", type text}, {"Status", type text}}),
    Trimmed  = Table.TransformColumns(Typed, {{"FlightNumber", Text.Trim, type text}, {"Airline", Text.Trim, type text}, {"Destination", Text.Trim, type text}, {"Status", Text.Trim, type text}}),
    NoBlank  = Table.SelectRows(Trimmed, each [FlightID] <> null and [FlightNumber] <> null and [Airline] <> null and [Status] <> null),
    NoDupes  = Table.Distinct(NoBlank, {"FlightID"}),
    // Task 2: conditional column (must come BEFORE the Status text is changed to "On-Time")
    Category = Table.AddColumn(NoDupes, "Flight_Category", each if [Status] = "On Time" then "best" else "to be improved", type text),
    // Task 3a: "FL1102" -> "1102" (what Column From Examples builds)
    FlightNo = Table.AddColumn(Category, "FlightNo", each Text.AfterDelimiter([FlightNumber], "FL"), type text),
    // Task 3b: standardise the status text
    Standard = Table.ReplaceValue(FlightNo, "On Time", "On-Time", Replacer.ReplaceText, {"Status"})
in
    Standard
