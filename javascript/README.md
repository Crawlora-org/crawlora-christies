# @crawlora-org/christies — Christie’s API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Christie’s API.
It exposes 20 API endpoints for auction calendars, lots, results, artists, departments, and private-sale listings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-homepage). It does not run a browser or scrape Christie’s locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Christie’s or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-pricing)

## Install

```sh
npm install @crawlora-org/christies
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { ChristiesClient } from "@crawlora-org/christies";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ChristiesClient({ apiKey });
const result1 = await client.artists({});
console.log(result1);
const result2 = await client.search({ keyword: "Picasso" });
console.log(result2);
```

The client also exports `Client` as an alias for `ChristiesClient`. Operation
methods are available directly in camelCase and through the `christies`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-christies/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Christie’s API endpoints

This package exposes each route below as a direct method and through the `christies` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
