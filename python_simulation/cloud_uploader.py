import requests

THINGSPEAK_API_KEY = "YOUR_API_KEY"
BASE_URL = "https://api.thingspeak.com/update"

def upload_to_cloud(distance, fill, status, alert):
    payload = {
        "api_key": THINGSPEAK_API_KEY,
        "field1": distance,
        "field2": fill,
        "field3": status,
        "field4": alert
    }

    response = requests.get(BASE_URL, params=payload)
    return response.status_code