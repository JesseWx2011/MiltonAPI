# 100% Made without AI.
# The purpose of this script is to relay weather data from AmbientWeather to weather.windowclean.net. This is activated with the user simply visiting the webpage.

from ftplib import FTP
import os
import requests
from requests.structures import CaseInsensitiveDict
import json

host = os.environ.get('FTP_SERVER')
user = os.environ.get('FTP_USERNAME')
code = os.environ.get('FTP_PASSWORD')

url = "https://api.ambientweather.net/v1/devices?applicationKey=40b33f6a63754b5fb70a4d5fe557c64efcdd693597924c21986b47e71e1e68eb&apiKey=c5cc20bfdc0446aaaddd4543eb04c64c4852dcd72d1f4d5d8c7f207c1d21036a"

headers = CaseInsensitiveDict()
headers["Accept"] = "application/json"

resp = requests.get(url, headers=headers)
resp_str = f"{json.loads(resp.text)}"

with open('latest.json', 'w') as fp:
  fp.write(resp_str)

print(resp_str)

if not all([host, user, code]):
  raise ValueError("Uh oh! Looks like one of the variables is either missing, or a typo was made in one of them.")

file = open("./latest.json", "rb")

ftp = FTP(host)
ftp.connect(host)
ftp.login(user, code)
ftp.cwd("./data/")
ftp.storbinary('STOR latest.json', file)
print("Uploading radar images")

ftp.quit()
ftp.close()
