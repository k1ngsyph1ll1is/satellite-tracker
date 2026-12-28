# Satellite Tracker

This project is meant to track the International Space Station live and predicting when it flies over Houston.

## Step 1: Where is the ISS now?

Orbit data from the ISS is retreived from CelesTrak, which republishes the US Space Force's catalog of tracked objects. Upon request, in fetch_tle.py we get a snapshot of the ISS measured. The snapshot is from a past moment (the epoch), and SGP4 moves the ISS forward along its orbit to the current time. Right now that idea is missing. This describes the orbit data. iss_now retreives this data and using the SGP4 library we work out the position and velocity of the ISS at time of the program being ran. The answers are correct through physics equations trying to form the position and velocity vectors into its respective distance and speed, and when comparing it with the earths radius and using Newtons gravity equation. 419 km altitude matches the ISS's known orbit, and 7.66 km/s, which matches the circular-orbit speed from Newton's gravity.

### How to run

```
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python iss_now.py
```

### Sample output

```
2026-12-28 20:18:52.138317+00:00
Altitude: 428.9 km
Distance: 6799.9 km
Speed: 7.7 km/s
```