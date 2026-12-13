# Power Query (M) code

These are the same steps the guide does with clicks, written as M code. Use them to compare with your own Advanced Editor,
or paste one in (Home -> Advanced Editor) if a click step goes wrong.

* Change the file path in the `File.Contents(...)` line to where your Excel files are.
* Query names must be exactly: `Flights`, `Passengers`, `Tickets`, `Flight_Passenger` (the merge query refers to the first two by name).
* These scripts were written by hand and checked against the same logic in pandas. They were not run inside Power BI Desktop here,
  so if one gives an error, take the step with clicks instead and compare with the code.
