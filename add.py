
import os
from Backend import Backend
import sys
import json
import requests
import random
from dotenv import load_dotenv
load_dotenv()
number = random.randint(10000, 999999) # do not mess unless you know what your doing

player = sys.argv[1]
Backend.login(version="99.99") # creates a fresh account DO NOT TOUCH
Backend.updateusername(os.getenv("USERNAME_PREFIX") + str(number)) # change "username" to your desired username + a random number between 10000 - 999999

auth_header = Backend.getAuthHeader("/friends/search", json.dumps({"UserName": player}))
headers = {
    "authorization": auth_header,
    "Content-Type": "application/json",
    "User-Agent": "Unity-2022.3.59f1",
}
body = json.dumps({"UserName": player})

response = requests.post(
    Backend.baseUrl + "/friends/search",
    headers=headers,
    data=body
)

if response.status_code == 200:
    user_id = response.json().get("userId")
    if user_id:
        # Spam those friend requests
        add_response = Backend.Post("/friends/request", json.dumps({"UserId": user_id}))
        print(f"[Backend] Friend request sent to {player}")
