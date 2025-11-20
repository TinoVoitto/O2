from http.client import responses

import requests
import json

def get_info():
    url = "https://api.chucknorris.io/jokes/random"
    response = requests.get(url)

    if response.status_code == 200:
        json_response = response.json()
        print(json_response["value"])
    else:
        print(f"Failed to retrieve data {response.status_code}")

get_info()
