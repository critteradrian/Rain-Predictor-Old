import requests
from twilio.rest import Client
import os

bring_umbrella = False
account_sid = #
auth_token = #

parameters = {
    "appid": #,
    "lat": #,
    "lon": #,
    "cnt": 4,
}

id_list = []

response = requests.get("https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
weather_data = response.json()

for thing in weather_data["list"]:
    id_list.append(thing["weather"][0]["id"])

for id_number in id_list:
    if id_number < 700:
        bring_umbrella = True


if bring_umbrella:
    client = Client(account_sid, auth_token)
    message = client.messages \
        .create(
        body="It's going to rain today",
        from_=#,
        to=#
    )

    print(message.status)
