# crawlora-christies — Christie’s API client for Python

Python client for Crawlora's hosted Christie’s API. It exposes 20 API endpoints covering auction calendars, lots, results, artists, departments, and private-sale listings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-homepage); the package does not run a browser or scrape
Christie’s locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Christie’s or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-pricing)

## Install

```sh
python -m pip install crawlora-christies
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_christies import ChristiesClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ChristiesClient(api_key=api_key) as client:
    result_1 = client.artists()
    print(result_1)
    result_2 = client.search(keyword='Picasso')
    print(result_2)
```

The package also exports `Client` as an alias for `ChristiesClient`. Operation
methods are available directly in snake_case and through the `christies`
group. The async package client is `AsyncChristiesClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-christies/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_christies import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.artists()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-christies/blob/main/examples/python.py) for a complete usage example.

## Supported Christie’s API endpoints

This package exposes every route below through direct snake_case methods and the `christies` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/christies/artist` | `christies-artist` | Get a Christie's artist page |
| `GET` | `/christies/artist-lots` | `christies-artist-lots` | List an artist's lots at Christie's |
| `GET` | `/christies/artists` | `christies-artists` | List Christie's featured artists and makers |
| `GET` | `/christies/auction` | `christies-auction` | Get a Christie's sale page |
| `GET` | `/christies/auction-lots` | `christies-auction-lots` | Search the lots of one Christie's sale |
| `GET` | `/christies/auction-results` | `christies-auction-results` | Get one month of Christie's auction results |
| `GET` | `/christies/calendar` | `christies-calendar` | Get Christie's auction calendar |
| `GET` | `/christies/department` | `christies-department` | Get a Christie's department page |
| `GET` | `/christies/departments` | `christies-departments` | List Christie's departments |
| `GET` | `/christies/lot` | `christies-lot` | Get a Christie's lot page |
| `GET` | `/christies/online-lot` | `christies-online-lot` | Get a Christie's online-only lot page |
| `GET` | `/christies/online-lots` | `christies-online-lots` | Search the lots of a Christie's online-only sale |
| `GET` | `/christies/online-sale` | `christies-online-sale` | Get a Christie's online-only sale page |
| `GET` | `/christies/private-exhibition` | `christies-private-exhibition` | Get a Christie's private-sale exhibition |
| `GET` | `/christies/private-sales` | `christies-private-sales` | List Christie's private sales exhibitions and categories |
| `GET` | `/christies/results` | `christies-results` | Get Christie's archive of past sales with filters |
| `GET` | `/christies/search` | `christies-search` | Search Christie's lots (sold and available) |
| `GET` | `/christies/search-auctions` | `christies-search-auctions` | Search Christie's auctions by keyword and filter |
| `GET` | `/christies/specialist` | `christies-specialist` | Get the specialist on a Christie's private-sale item |
| `GET` | `/christies/specialists` | `christies-specialists` | List Christie's Private Sales specialists |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
