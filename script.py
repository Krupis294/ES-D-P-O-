from urllib.request import urlopen
from bs4 import BeautifulSoup
url = "https://dashboard.dpo.cz/apps/departures"
page = urlopen(url)
page
html_bytes = page.read()
html = html_bytes.decode("utf-8")
#print(html)
soup = BeautifulSoup(html, 'lxml')
#print(soup.prettify())

elements = soup.find_all('div', class_='departuresWidget-module-scss-module__fxh2Wq__text')
for element in elements:
    print(element)

#JSON request jejich API
import requests
import time

url = "https://dashboard.dpo.cz/api/server"

payload = {
    "endpoint": f"navi/group/stoptimes?numberOfDepartures=30&groupID=Z50146&startTime=1776177821&lineID=",
    "apiMethod": "GET",
    "data": {}
}

headers = {
    "Content-Type": "application/json",
    "Origin": "https://dashboard.dpo.cz",
    "Referer": "https://dashboard.dpo.cz/apps/departures"
}

r = requests.post(url, json=payload, headers=headers)

print(r.json())

