from neighborhoods import neighborhood
import datetime as dt
import json
from pathlib import Path
from urllib.request import urlopen
from zoneinfo import ZoneInfo

zone = ZoneInfo('America/New_York')
url = 'https://bikeindex.org/api/v3/search?location=Washington%2C%20DC&distance=5&stolenness=proximity&per_page=100&page='
records = {}
for page in range(1, 7):
    with urlopen(url + str(page), timeout=30) as response:
        bikes = json.load(response)['bikes']
    for b in bikes:
        if b['cycle_type_slug'] not in ('bike', 'cargo-rear') or b['status'] != 'stolen' or not b['date_stolen']:
            continue
        if not b["stolen_coordinates"]:
            continue
        lat, lon = b["stolen_coordinates"]
        # Local approximation in miles from central Washington.
        if ((lat - 38.9072)*69)**2 + ((lon + 77.0369)*53.8)**2 > 25:
            continue
        day = dt.datetime.fromtimestamp(b['date_stolen'], zone).date().isoformat()
        records[b['id']] = dict(id=int(b['id']), day=day, title=b['title'] or 'Unknown bicycle',
            place=b['stolen_location'] or 'Location unavailable', point=b["stolen_coordinates"], neighborhood=neighborhood(lat, lon),
            colors=', '.join(b['frame_colors']))
if not records:
    raise ValueError('Empty snapshot')
snapshot = dict(date=dt.datetime.now(zone).date().isoformat(),
                rows=sorted(records.values(), key=lambda r:r['day'], reverse=True))
Path('data.js').write_text('const snapshot = ' + json.dumps(snapshot, indent=1) + ';\n')
