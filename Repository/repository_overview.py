import os
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

def fetch(url,headers):
 
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()
    for i in range(len(data)):
        # print(data[i]["name"],data[i]["id"])
        print(data[i]["name"])
