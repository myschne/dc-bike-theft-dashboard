# DC Bicycle Theft Dashboard

Serve the repository root with GitHub Pages from main. For local use run `python3 -m http.server` and visit http://localhost:8000.

Run `python3 refresh.py` from this directory with Python 3.9+ and commit data.js to refresh. No scheduled updates. The snapshot uses six pages of public Bike Index proximity results within five miles of Washington, DC, deduplicated by registration ID, limited to stolen bike and cargo-rear records. Dates use Washington local time. The December 12, 2026 fetch had a gap between May 19 and August 13, 2026 across API pages. Counts describe this sample only. An additional five-mile check uses rounded coordinates relative to 38.9072, -77.0369. Coordinates are approximate and may include neighboring jurisdictions.

Leaflet 1.9.4 is bundled under vendor/LICENSE. OpenStreetMap tiles require internet access.

The ranking counts displayed reports by [DC GIS neighborhood cluster](https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Administrative_Other_Boundaries_WebMercator/MapServer/17). The refresh script assigns each rounded location by point-in-polygon. Unmatched points stay in the list and map. Shared ZIP-level coordinates can concentrate reports in the wrong cluster. These counts cannot establish neighborhood risk. Ties share rank, including ties at the top-ten cutoff.
