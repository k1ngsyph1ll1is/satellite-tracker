import requests

def get_tle():
    response = requests.get("https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE")
    return response.text