# Report plan (4 pages)

| Page | Name | What is on it |
|---|---|---|
| 1 | Overview | Multi-row card (airline, total flights, total passengers), bar chart passengers per airline, donut ticket booking status, slicers: Destination and Status, text box with key insights |
| 2 | Deep dive | Decomposition tree (Total Flights by Airline > Destination), Q&A visual ("total tickets by booking status") |
| 3 | Airlines | List of all airlines with total flights and passengers. This is the page you drill from |
| 4 | Airline details | Drill-through page. Field: Airline. Shows destinations and number of flights (and passengers) for the chosen airline |

Bookmarks (on page 1): All flights, Cancelled only, Delayed only, On-Time only. Bookmark navigator on top.
RLS role: `Airline A` with filter `Flights[Airline] = "Airline A"`.
