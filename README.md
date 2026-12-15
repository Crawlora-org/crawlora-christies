# Christie’s clients for Crawlora

Official Crawlora client packages for the hosted Christie’s API. Access 20 API endpoints covering auction calendars, lots, results, artists, departments, and private-sale listings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Christie’s locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Christie’s or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/christies`](javascript/README.md)
- Python: [`crawlora-christies`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-christies`](go.mod)
- Ruby: [`crawlora-christies`](ruby/README.md)
- Java: [`net.crawlora:crawlora-christies:0.1.0`](java/README.md)
- PHP: [`crawlora/christies`](php/README.md)
- Rust: [`crawlora-christies`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 20 selected public Christie’s API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
