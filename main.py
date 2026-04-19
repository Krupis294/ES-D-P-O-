import requests
import time
import ujson as json
import ujson
from st7789 import ST7789
import network
import ntptime
import config
from datetime import datetime
import machine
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
color = 0x001F
mode = 1
# 1  - Směr Poruba, modra
# 2  - Směr Centrum, cervena
last_press = 0
last_minute = -1

def on_press(pin):
    global mode, last_press, color, last_minute
    now = time.ticks_ms()
    if time.ticks_diff(now, last_press) < 300:  # ignoruj do 300ms
        return
    last_press = now
    mode = 1 if mode == 2 else 2
    color = 0xF800 if mode == 2 else 0x001F
    last_minute = -1  # vynuluj cache, aby se hned načetly nové odjezdy
    print(f'Tlačítko zmačknuto! Mode: {mode}')

def dpo_get_departures(current_time,mode):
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
    trips = stop["trips"]
    return trips
    
def display_departures(lcd, trips, mode,current_time):
    text_height = 16
    i = 1
    for trip in trips:
        linka    = trip["shortName"]
        #smer     = trip["headsign"]
        platform = trip.get("platform", "?")
        if platform not in str(mode):
            continue
        real_odjezd  = ts_to_time(trip["realtimeDeparture"])
        
        realtime_ts = trip["realtimeDeparture"]
        if realtime_ts > 1_000_000_000_000:
            realtime_ts = realtime_ts // 1000

        departure = max(0, round((realtime_ts - current_time) / 60))
        #print(
        #    f"  Linka {linka:>3}  →  {smer:<30}"
        #    f"  Odjezd: {plan_odjezd} {+ zpozdeni_min if zpozdeni_min>0 else ""} ({departure} min)"
        #)
            
        if departure != 0:
            text=f"{linka:>3} {real_odjezd} ({departure:>2} min)"
            lcd.draw_rotated_text(config.LCD_WIDTH - 15 - i * text_height, 0, text, color, 0xFFFF, font_size=2, spacing=0)
            i += 1
            if i == 10:
                break

def main():
    global last_minute
    lcd = ST7789(config.LCD_WIDTH, config.LCD_HEIGHT)
    lcd.fill_screen(0xFFFF)
    
    if connect_wifi():
        ntptime.settime()
        button.irq(trigger=Pin.IRQ_FALLING, handler=on_press)
        
        EPOCH_OFFSET = 946684800
        while True:
            current_time = int(time.time()) + EPOCH_OFFSET
            current_minute = current_time // 60
            if current_minute != last_minute:
                lcd.fill_screen(0xFFFF)
                lcd.fill_rect(config.LCD_WIDTH - 14, 0, 36, config.LCD_HEIGHT, 0x0000)
                lcd.draw_rotated_text(config.LCD_WIDTH - 14, 0, f"{ts_to_time(current_time):>9} {'Centrum' if mode == 2 else 'Poruba':>3}", 0xFFFF, 0x0000, font_size=2, spacing=0)
                last_minute = current_minute
                trips = dpo_get_departures(current_time, mode)
                display_departures(lcd, trips, mode, current_time)
            time.sleep(1)
    else:
        machine.reset()

if __name__ == "__main__":
    main()





