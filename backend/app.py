from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Allow frontend to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# URL to fetch TLE for ISS
TLE_URL = "https://celestrak.com/NORAD/elements/stations.txt"

@app.get("/satellite-tle")
def get_iss_tle():
    response = requests.get(TLE_URL)
    lines = response.text.splitlines()
    for i, line in enumerate(lines):
        if "ISS" in line:
            tle1 = lines[i+1]
            tle2 = lines[i+2]
            return {"name": "ISS", "tle1": tle1, "tle2": tle2}
    return {"error": "ISS TLE not found"}
