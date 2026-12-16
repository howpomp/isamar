"""Refresh public NWS data for the wedding; retain good data on source failures."""
import datetime as dt
import json
from pathlib import Path
import time
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / 'weather.json'
API = 'https://api.weather.gov'
POINT = API + '/points/25.5503,-80.4974'
now = dt.datetime.now(dt.timezone.utc)
if now >= dt.datetime(2026, 12, 18, 5, tzinfo=dt.timezone.utc):
    print('Wedding window has ended; no more weather downloads.')
    raise SystemExit(0)
try:
    snapshot = json.loads(TARGET.read_text())
except (FileNotFoundError, json.JSONDecodeError):
    snapshot = {'resources': {}}
snapshot['attemptedAt'] = now.isoformat()
snapshot['errors'] = []

def get(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'IsamarWeddingWeather (github.com/howpomp/isamar)', 'Accept': 'application/geo+json'})
            with urllib.request.urlopen(req, timeout=25) as response:
                data = json.load(response)
            snapshot['resources'][url] = {'data': data, 'fetchedAt': dt.datetime.now(dt.timezone.utc).isoformat()}
            return data
        except Exception as error:
            if attempt < 2:
                time.sleep(2)
            else:
                snapshot['errors'].append({'url': url, 'error': str(error)})
                print('Source failed:', url, str(error))
    return snapshot['resources'].get(url, {}).get('data')

point = get(POINT)
if point:
    for key in ('forecastGridData', 'forecastHourly'):
        get(point['properties'][key])
get(API + '/stations/KTMB/observations/latest')
get(API + '/alerts/active?point=25.5503,-80.4974')
TARGET.write_text(json.dumps(snapshot, separators=(',', ':')) + '\n')
print('Saved', len(snapshot['resources']), 'NWS resources;', len(snapshot['errors']), 'source errors.')
if not snapshot['resources']:
    raise SystemExit('No NWS resources could be retrieved.')
