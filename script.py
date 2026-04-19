#Request jejich API pro získání JSONu
import requests
import time
import json
from datetime import datetime

def ts_to_time(ts: int) -> str:
    return datetime.fromtimestamp(ts).strftime("%H:%M")

url = "https://dashboard.dpo.cz/api/server"
# 1  - Směr Poruba
# 2  - Směr Centrum
mode = 1

payload = {
    "endpoint": f"navi/group/stoptimes?numberOfDepartures=30&groupID=Z50146&startTime={int(time.time())}&lineID=",
    "apiMethod": "GET",
    "data": {}
}

headers = {
    "Content-Type": "application/json",
    "Origin": "https://dashboard.dpo.cz",
    "Referer": "https://dashboard.dpo.cz/apps/departures"
}

r = requests.post(url, json=payload, headers=headers)

data = r.json()
stop = data["data"]["stop"]
trips = stop["trips"]
for trip in trips:
    linka    = trip["shortName"]
    smer     = trip["headsign"]
    platform = trip.get("platform", "?")
    if platform not in str(mode):
        continue
    plan_odjezd  = ts_to_time(trip["scheduledDeparture"])
    real_odjezd  = ts_to_time(trip["realtimeDeparture"])
    zpozdeni_min = trip.get("departureDelay", trip.get("arrivalDelay", 0))
    departure = max(0, round((trip["realtimeDeparture"] - time.time()) / 60))
    if departure != 0:
        print(
            f"  Linka {linka:>3}  →  {smer:<30}"
            f"  Odjezd: {plan_odjezd} {'+' + str(zpozdeni_min) if zpozdeni_min>0 else ''} ({departure} min)"
        )
    
    