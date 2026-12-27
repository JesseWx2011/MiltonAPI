import requests
from datetime import datetime
import os
from pathlib import Path

time = datetime.now()
url = f"https://weather.windowclean.net/webcam/Latest.jpg?{time}"

day = datetime.today().strftime('%Y-%m-%d')
Path("./images/").mkdir(parents=True, exist_ok=True)

with open(f'./images/webcam_{day}.png', 'wb') as f:
    f.write(requests.get(url).content)
