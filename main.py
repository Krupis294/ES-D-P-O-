import requests
import time
import ujson as json
import ujson
from st7789 import ST7789
import network
import ntptime
import config
from datetime import datetime
from machine import Pin

def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(False)
    time.sleep(2)
    wlan.active(True)
    time.sleep(2)
    
    wlan.ifconfig((
        '192.168.88.100',
        '255.255.255.0',
        '192.168.88.1',
        '8.8.8.8'
    ))
    
    wlan.connect(config.WIFI_SSID, config.WIFI_PASSWORD)    
    max_wait = 20
    while max_wait > 0:
        status = wlan.status()
        print('Status:', status)
        if wlan.isconnected():
            break
        if status < 0:
            break
        max_wait -= 1
        time.sleep(1)
    
    if wlan.isconnected():
        print('Připojeno:', wlan.ifconfig()[0])
        return True
    else:
        print('Selhalo, status:', wlan.status())
        return False

def ts_to_time(ts: int) -> str:
    if ts > 1_000_000_000_000:
        ts = ts // 1000
    return datetime.fromtimestamp(ts + 2 * 3600).strftime("%H:%M")

button = Pin(14, Pin.IN, Pin.PULL_UP)
mode = 1
# 1  - Směr Poruba
# 2  - Směr Centrum

def on_press(pin):
    mode = 1 if mode == 2 else 2
    print(f'Tlačítko zmačknuto! {mode}')


def main():
    lcd = ST7789(config.LCD_WIDTH, config.LCD_HEIGHT)
    lcd.fill_screen(0xFFFF)
    text_height = 16
    # Connect to WiFi
    if connect_wifi():
        ntptime.settime()
        EPOCH_OFFSET = 946684800
        current_time = int(time.time()) + EPOCH_OFFSET + 2 * 3600
        url = "https://dashboard.dpo.cz/api/server"

        payload = {
            "endpoint": f"navi/group/stoptimes?numberOfDepartures=30&groupID=Z50146&startTime={current_time}&lineID=",
            "apiMethod": "GET",
            "data": {}
        }

        headers = {
            "Content-Type": "application/json",
            "Origin": "https://dashboard.dpo.cz",
            "Referer": "https://dashboard.dpo.cz/apps/departures"
        }

        r = requests.post(url, data=json.dumps(payload), headers=headers)

        data = ujson.loads(r.text)
        stop = data["data"]["stop"]
        i = 0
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
            
            realtime_ts = trip["realtimeDeparture"]
            if realtime_ts > 1_000_000_000_000:
                realtime_ts = realtime_ts // 1000

            departure = max(0, round((realtime_ts - current_time) / 60))
            print(
                f"  Linka {linka:>3}  →  {smer:<30}"
                f"  Odjezd: {plan_odjezd} {+ zpozdeni_min if zpozdeni_min>0 else ""} ({departure} min)"
            )
            
            if departure != 0:
                text=f"{linka:>3} {real_odjezd} ({departure:>2} min)"
                lcd.draw_rotated_text(config.LCD_WIDTH - 15 - i * text_height, 0, text, 0x001F, 0xFFFF, font_size=2, spacing=0)
                i += 1
                if i == 10:
                    break
        while True:
            time.sleep(1)
            button.irq(trigger=Pin.IRQ_FALLING, handler=on_press)
            
    else:
        print('WiFi connection failed')

if __name__ == "__main__":
    main()





