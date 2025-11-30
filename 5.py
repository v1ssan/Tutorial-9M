"""
1. Ask the user for the name of a country.

2. Send a GET request to:
       https://restcountries.com/v3.1/name/<country>

3. Extract and print:
   - Official country name
   - Capital
   - Region
   - Population
   - Languages spoken

4. Handle cases where the country does not exist.
"""

import requests