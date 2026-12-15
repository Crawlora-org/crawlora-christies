# Christie’s API endpoint reference and client usage

This reference lists all 20 public Christie’s API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/christies`, `crawlora-christies`, and `crawlora-christies` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Christie’s locally; Crawlora is independent from and not endorsed by Christie’s or its owners.

The package tracks the public API contract revision `sha256:33a30385ec975f9401826c9bb08a59e8885ef7ccd3d3b0ba76092ba6c1e8dc28` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `christies`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `artist` | `artist` | `christies.artist` | `GET /christies/artist` | `slug` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's artist page |
| `artistLots` | `artist_lots` | `christies.artist_lots` | `GET /christies/artist-lots` | `page_id` (query, required), `datasource_id` (query, optional), `availability` (query, optional; values: `all`, `upcoming`, `past`), `sort_by` (query, optional; values: `relevance`, `alllots_asc`, `alllots_desc`), `keyword` (query, optional), `filter_ids` (query, optional), `estimate_low` (query, optional), `estimate_high` (query, optional), `offset` (query, optional), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | List an artist's lots at Christie's |
| `artists` | `artists` | `christies.artists` | `GET /christies/artists` | `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | List Christie's featured artists and makers |
| `auction` | `auction` | `christies.auction` | `GET /christies/auction` | `sale_id` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's sale page |
| `auctionLots` | `auction_lots` | `christies.auction_lots` | `GET /christies/auction-lots` | `sale_id` (query, required), `sale_number` (query, required), `sale_room_code` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`, `ja`, `ko`), `page` (query, optional), `sort_by` (query, optional; values: `lotnumber`, `highestimate_asc`, `highestimate_desc`), `search_phrase` (query, optional), `filter_ids` (query, optional), `estimate_low` (query, optional), `estimate_high` (query, optional), `load_all` (query, optional) | Search the lots of one Christie's sale |
| `auctionResults` | `auction_results` | `christies.auction_results` | `GET /christies/auction-results` | `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`, `ja`, `ko`), `month` (query, optional), `year` (query, optional) | Get one month of Christie's auction results |
| `calendar` | `calendar` | `christies.calendar` | `GET /christies/calendar` | `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`), `year` (query, optional), `month` (query, optional), `type` (query, optional; values: `live`, `onlineOnly`), `location` (query, optional), `category` (query, optional), `exhibitions_and_events` (query, optional; values: `sellingExhibition`, `specialExhibition`, `learningAndLectures`, `highlightsTour`, `specialEvent`), `series` (query, optional), `keyword` (query, optional) | Get Christie's auction calendar |
| `department` | `department` | `christies.department` | `GET /christies/department` | `slug` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's department page |
| `departments` | `departments` | `christies.departments` | `GET /christies/departments` | `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | List Christie's departments |
| `lot` | `lot` | `christies.lot` | `GET /christies/lot` | `lot_id` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's lot page |
| `onlineLot` | `online_lot` | `christies.online_lot` | `GET /christies/online-lot` | `item_id` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's online-only lot page |
| `onlineLots` | `online_lots` | `christies.online_lots` | `GET /christies/online-lots` | `online_sale_id` (query, required), `page` (query, optional), `sort_by` (query, optional; values: `LotNumber`, `CurrentBidLowToHigh`, `CurrentBidHighToLow`, `EstimateLowToHigh`, `EstimateHighToLow`, `StartingBidLowToHigh`, `StartingBidHighToLow`), `search_phrase` (query, optional), `filter_ids` (query, optional), `estimate_low` (query, optional), `estimate_high` (query, optional), `price_low` (query, optional), `price_high` (query, optional) | Search the lots of a Christie's online-only sale |
| `onlineSale` | `online_sale` | `christies.online_sale` | `GET /christies/online-sale` | `sale_id` (query, optional), `sale_number` (query, optional), `online_sale_id` (query, optional), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's online-only sale page |
| `privateExhibition` | `private_exhibition` | `christies.private_exhibition` | `GET /christies/private-exhibition` | `exhibition_id` (query, required), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Get a Christie's private-sale exhibition |
| `privateSales` | `private_sales` | `christies.private_sales` | `GET /christies/private-sales` | `section` (query, optional; values: `exhibitions`, `categories`), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | List Christie's private sales exhibitions and categories |
| `results` | `results` | `christies.results` | `GET /christies/results` | `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`), `year` (query, optional), `month` (query, optional), `type` (query, optional; values: `live`, `onlineOnly`), `location` (query, optional), `category` (query, optional), `keyword` (query, optional) | Get Christie's archive of past sales with filters |
| `search` | `search` | `christies.search` | `GET /christies/search` | `keyword` (query, optional), `availability` (query, optional; values: `sold`, `available`), `sort_by` (query, optional; values: `relevance`, `date`, `realized_asc`, `realized_desc`, `estimate_asc`, `estimate_desc`), `filter_ids` (query, optional), `estimate_low` (query, optional), `estimate_high` (query, optional), `page` (query, optional), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Search Christie's lots (sold and available) |
| `searchAuctions` | `search_auctions` | `christies.search_auctions` | `GET /christies/search-auctions` | `keyword` (query, optional), `availability` (query, optional; values: `past`, `upcoming`), `event_type` (query, optional; values: `Live`, `Online`), `category` (query, optional), `location` (query, optional), `year` (query, optional), `sort_by` (query, optional; values: `end_date_desc`, `end_date_asc`), `page` (query, optional), `language` (query, optional; values: `en`, `zh`, `zh-cn`, `fr`, `it`, `es`, `de`, `pt`) | Search Christie's auctions by keyword and filter |
| `specialist` | `specialist` | `christies.specialist` | `GET /christies/specialist` | `item_id` (query, required) | Get the specialist on a Christie's private-sale item |
| `specialists` | `specialists` | `christies.specialists` | `GET /christies/specialists` | — | List Christie's Private Sales specialists |

## Client forms

- JavaScript: import `ChristiesClient` (also exported as `Client`) from `@crawlora-org/christies`; use `new ChristiesClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ChristiesClient` (also exported as `Client`) from `crawlora_christies`; use `with ChristiesClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncChristiesClient`, used with `async with` and `await`.
- Rust: add `crawlora-christies` with Cargo; import `Client` and the generated operation parameter struct, then call `client.christies.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-christies/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
