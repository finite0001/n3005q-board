"""Create the HTML companion from the observations used for the e-ink card."""
from html import escape


def write_board(path, status, forecast, runways, bottom_rows):
    unavailable = "Unavailable"
    def count(value):
        return unavailable if value is None else str(value)

    sections = {
        "Observation": [
            ("Station report", status["metar_raw"]),
            ("Observed", status["metar_obs"]),
            ("Flight category", status["flight_category"]),
            ("Density altitude", f'{status["density_alt_ft"]:,} ft'),
            ("Pressure altitude", f'{status["pressure_alt_ft"]:,} ft'),
        ],
        "Hourly density altitude": [
            (hour["time"].isoformat(timespec="minutes"), f'{hour["da_ft"]:,.0f} ft')
            for hour in forecast
        ] or [("Forecast", unavailable)],
        "Runway wind components, favored first": [
            (f'Runway {r["id"]}', f'Headwind {r["headwind"]:.0f} kt, crosswind {r["crosswind"]:.0f} kt'
             + (f', gust crosswind {r["gust_crosswind"]:.0f} kt' if r["gust_crosswind"] is not None else ""))
            for r in runways
        ] or [("Wind", "Calm or variable")],
        "Airspace notices": [
            ("State TFR count", count(status["tfr_count"])),
            ("Airport NOTAM count", count(status["notam_count"])),
        ],
        "Aircraft board details": bottom_rows,
    }
    with path.open("w", encoding="utf-8") as out:
        out.write('<!doctype html><html lang="en"><meta charset="utf-8">'
                  '<meta name="viewport" content="width=device-width, initial-scale=1">'
                  '<title>N3005Q flight board</title><main><h1>N3005Q flight board</h1>')
        for heading, rows in sections.items():
            out.write(f'<h2>{escape(heading)}</h2><dl>')
            for label, value in rows:
                out.write(f'<dt>{escape(str(label))}</dt><dd>{escape(str(value))}</dd>')
            out.write('</dl>')
        out.write('<p><a href="card.png">View e-ink card image</a></p></main></html>')
