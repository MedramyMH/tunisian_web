import httpx

RADIO_BROWSER_API = "https://de1.api.radio-browser.info/json"

async def fetch_tunisian_radios():
    async with httpx.AsyncClient() as client:
        # Cache this in Redis in production
        response = await client.get(f"{RADIO_BROWSER_API}/stations/search", params={
            "countrycode": "TN", "limit": 50, "order": "clickcount", "reverse": "true"
        })
        return response.json()

async def search_radios(query: str, country: str = "TN"):
    async with httpx.AsyncClient() as client:
        params = {"name": query, "countrycode": country, "limit": 30}
        response = await client.get(f"{RADIO_BROWSER_API}/stations/search", params=params)
        return response.json()