from sgp4.api import Satrec
from sgp4.api import jday
from datetime import datetime, timezone
from fetch_tle import get_tle
import math

text = get_tle()
lines = text.splitlines()

satellite = Satrec.twoline2rv(lines[1], lines[2])

now = datetime.now(timezone.utc)
jd, fr = jday(now.year, now.month, now.day, now.hour, now.minute, now.second + now.microsecond * 1e-6)

e, r , v =satellite.sgp4(jd, fr)

d = math.sqrt(r[0]**2 + r[1]**2 + r[2]**2)
altitude = d - 6371.0  # Earth's radius in km
s = math.sqrt(v[0]**2 + v[1]**2 + v[2]**2)

if e != 0:
    print("Error in SGP4 propagation:", e)
else:
    print(now)
    print(f"Altitude: {altitude:.1f} km")
    print(f"Distance: {d:.1f} km")
    print(f"Speed: {s:.2f} km/s")
