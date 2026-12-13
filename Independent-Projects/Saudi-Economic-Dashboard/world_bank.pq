let
    Specs = {
        {"GDP growth", "NY.GDP.MKTP.KD.ZG"},
        {"Unemployment", "SL.UEM.TOTL.ZS"},
        {"Inflation", "FP.CPI.TOTL.ZG"},
        {"Internet use", "IT.NET.USER.ZS"}
    },
    GetIndicator = (label as text, code as text) as table =>
        let
            Response = Json.Document(Web.Contents("https://api.worldbank.org",
                [RelativePath = "v2/country/SAU/indicator/" & code,
                Query = [format = "json", date = "2015:2025", per_page = "100"]])),
            Records = Response{1},
            AsTable = Table.FromRecords(Records),
            Selected = Table.SelectColumns(AsTable, {"date", "value"}),
            Renamed = Table.RenameColumns(Selected, {{"date", "Year"}, {"value", "Value"}}),
            Added = Table.AddColumn(Renamed, "Indicator", each label, type text),
            Typed = Table.TransformColumnTypes(Added, {{"Year", Int64.Type}, {"Value", type number}})
        in Typed,
    Combined = Table.Combine(List.Transform(Specs, each GetIndicator(_{0}, _{1}))),
    Sorted = Table.Sort(Combined, {{"Indicator", Order.Ascending}, {"Year", Order.Ascending}})
in
    Sorted
