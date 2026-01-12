"""
WeerWijs – Python weeradvies tool

Reflectie:
- Wat ging goed?
- Wat was lastig?
- Wat zou je verbeteren?
"""

from weather_client import geocode_place, fetch_forecast
from advice import make_advice
from utils import ensure_output_dir, save_json, ask_int
from datetime import datetime
import json





def main():
    print("=== WeerWijs ===")

    # TODO: vraag plaatsnaam (default: Amsterdam)
    plaatsnaam = input("Plaatsnaam: ")
    # TODO: vraag aantal uren vooruit (default 6, min 1, max 24)
    defaultUren = 6
    while True:
        urenVooruit = int(input("urenVooruit min 1 max 24: "))
        if urenVooruit < 1 or urenVooruit > 24:
            print("ongeldige invoer")
        elif urenVooruit >= 1 or urenVooruit <= 24:
            totaalUrenVooruit = defaultUren + urenVooruit
            break
    # TODO: geocode plaats + foutafhandeling
    json = geocode_place(plaatsnaam)

    lat = json["latitude"]
    lon = json["longitude"]
    # TODO: haal forecast op
    uitslag = fetch_forecast(lat, lon, totaalUrenVooruit)
    uitslagStr = str(uitslag)
    # TODO: toon output
    with open("output/weather.json", "w") as outfile:
        outfile.write(uitslagStr)

    # TODO: maak advies
    advies = make_advice(uitslag)
    print(advies)
    # TODO: sla JSON op in output/


if __name__ == "__main__":
    main()
