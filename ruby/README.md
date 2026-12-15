# Crawlora Christie’s API client for Ruby (`crawlora-christies`)

This Ruby gem calls Crawlora's hosted Christie’s API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering auction calendars, lots, results, artists, departments, and private-sale listings; it does not call or scrape Christie’s directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-pricing)

## Install

```ruby
gem "crawlora-christies"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/christies"

client = Crawlora::Christies::Client.new
result = client.request("christies-artists", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 20 API operations.

```ruby
client = Crawlora::Christies::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Christie’s API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-christies) for account setup, the API operation reference, and release history.
