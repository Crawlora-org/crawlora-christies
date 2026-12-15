import os

from crawlora_christies import ChristiesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ChristiesClient(api_key=api_key) as client:
    artists = client.artists()
    print('artists', artists)
    search = client.search(keyword='Picasso')
    print('search', search)
