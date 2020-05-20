# data/

Tax brackets data, one JSON per year.

## schema
```json
{
  "year": 2020,
  "version": 1,
  "ir_brackets": [
    {"upto": 10064, "rate": 0.0},
    ...
    {"upto": null,  "rate": 0.45}
  ],
  "pmss_monthly": 3428
}
```

`upto: null` indicates the open last bracket (everything above the previous threshold).

Add a new year by dropping a `<year>_brackets.json` file here. It will be auto-discovered by `tax_brackets.available_years()`.
