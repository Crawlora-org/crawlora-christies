# Crawlora Christie’s API client for PHP (`crawlora/christies`)

This PHP package calls Crawlora's hosted Christie’s API at `https://api.crawlora.net/api/v1`. It exposes 20 endpoints covering auction calendars, lots, results, artists, departments, and private-sale listings. It does not call or scrape Christie’s directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-pricing)

## Install

```sh
composer require crawlora/christies
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Christies\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("christies-artists", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 20 API operations.

## Supported Christie’s API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-christies). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-christies/blob/main/docs/usage.md).
