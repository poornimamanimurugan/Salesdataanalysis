import json
from urllib.request import urlopen

import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_api_data():

    try:
        with urlopen(API_URL, timeout=10) as response:
            data = json.load(response)

        df = pd.DataFrame(data)

        return df

    except Exception as error:

        print("Could not fetch API data:", error)

        return pd.DataFrame()
