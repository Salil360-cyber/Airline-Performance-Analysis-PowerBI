let
    Source  = Excel.Workbook(File.Contents("C:\airline_project\data\raw\Ticket_Information.xlsx"), true, true),
    Sheet   = Source{[Item = "ticket_information", Kind = "Sheet"]}[Data],
    Typed   = Table.TransformColumnTypes(Sheet, {{"TicketID", Int64.Type}, {"FlightID", Int64.Type}, {"BookingStatus", type text}}),
    Trimmed = Table.TransformColumns(Typed, {{"BookingStatus", Text.Trim, type text}}),
    NoBlank = Table.SelectRows(Trimmed, each [TicketID] <> null and [FlightID] <> null and [BookingStatus] <> null),
    NoDupes = Table.Distinct(NoBlank, {"TicketID"})
in
    NoDupes
