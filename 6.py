"""
1. Ask the user for a city.

2. Send a GET request to:
       https://wttr.in/<city>?format=j1

3. Print:
   - Current temperature
   - Feels like temperature
   - Weather description

4. Handle errors or invalid locations.
"""

import requests