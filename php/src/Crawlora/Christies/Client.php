<?php

declare(strict_types=1);

namespace Crawlora\Christies;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'christies';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 20;
    public const OPERATION_IDS = ["christies-artist", "christies-artist-lots", "christies-artists", "christies-auction", "christies-auction-lots", "christies-auction-results", "christies-calendar", "christies-department", "christies-departments", "christies-lot", "christies-online-lot", "christies-online-lots", "christies-online-sale", "christies-private-exhibition", "christies-private-sales", "christies-results", "christies-search", "christies-search-auctions", "christies-specialist", "christies-specialists"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"christies-artist": {"bodyParam": null, "bodyRequired": false, "id": "christies-artist", "method": "GET", "params": [{"description": "Artist page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "andy-warhol"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-artist-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-artist-lots", "method": "GET", "params": [{"description": "The artist page_id from christies_artist", "in": "query", "name": "page_id", "required": true, "type": "string", "x-example": "ceb571a4-5f50-4792-a857-f6d3e9dbc7d1"}, {"description": "The artist page datasource_id from christies_artist; all artist pages share the default", "in": "query", "name": "datasource_id", "type": "string"}, {"default": "all", "description": "Lots to list", "enum": ["all", "upcoming", "past"], "in": "query", "name": "availability", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "alllots_asc", "alllots_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the artist lots", "in": "query", "name": "keyword", "type": "string"}, {"description": "Filter ids from the artist filters, separated by |", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"default": 0, "description": "Index of the first lot, 50 lots per call", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artist-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page_id", "required": true, "type": "string"}, {"in": "query", "name": "datasource_id", "type": "string"}, {"enum": ["all", "upcoming", "past"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["relevance", "alllots_asc", "alllots_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-artists": {"bodyParam": null, "bodyRequired": false, "id": "christies-artists", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-auction": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction", "method": "GET", "params": [{"description": "Sale id", "in": "query", "name": "sale_id", "required": true, "type": "string", "x-example": "31190"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/auction", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-auction-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction-lots", "method": "GET", "params": [{"description": "Sale id", "in": "query", "name": "sale_id", "required": true, "type": "string", "x-example": "31190"}, {"description": "Sale number", "in": "query", "name": "sale_number", "required": true, "type": "string", "x-example": "24543"}, {"description": "Saleroom code", "in": "query", "name": "sale_room_code", "required": true, "type": "string", "x-example": "CKS"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "lotnumber", "description": "Sort order", "enum": ["lotnumber", "highestimate_asc", "highestimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the sale", "in": "query", "name": "search_phrase", "type": "string"}, {"description": "Filter id from the sale page", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"description": "Return every lot of the selection in one response", "in": "query", "name": "load_all", "type": "boolean"}], "path": "/christies/auction-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "required": true, "type": "string"}, {"in": "query", "name": "sale_number", "required": true, "type": "string"}, {"in": "query", "name": "sale_room_code", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["lotnumber", "highestimate_asc", "highestimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "search_phrase", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "load_all", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "christies-auction-results": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction-results", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"description": "Month 1-12; give with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Year, 1998 onward; give with month", "in": "query", "minimum": 1998, "name": "year", "type": "integer"}], "path": "/christies/auction-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "christies-calendar": {"bodyParam": null, "bodyRequired": false, "id": "christies-calendar", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"description": "Last year to load, with month; the current year or later", "in": "query", "name": "year", "type": "integer"}, {"description": "Last month to load, with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Sale type; comma-separated values combine", "enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"description": "Saleroom group value from filters.location, such as CKS or NEW|NYR; comma-separated values combine", "in": "query", "name": "location", "type": "string"}, {"description": "Department group id from filters.category, such as 7; comma-separated values combine", "in": "query", "name": "category", "type": "string"}, {"description": "Exhibition or event kind; comma-separated values combine", "enum": ["sellingExhibition", "specialExhibition", "learningAndLectures", "highlightsTour", "specialEvent"], "in": "query", "name": "exhibitions_and_events", "type": "string"}, {"description": "Marquee week or collection from series_options, or happening-now", "in": "query", "name": "series", "type": "string"}, {"description": "Keyword in event titles", "in": "query", "name": "keyword", "type": "string"}], "path": "/christies/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["sellingExhibition", "specialExhibition", "learningAndLectures", "highlightsTour", "specialEvent"], "in": "query", "name": "exhibitions_and_events", "type": "string"}, {"in": "query", "name": "series", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-department": {"bodyParam": null, "bodyRequired": false, "id": "christies-department", "method": "GET", "params": [{"description": "Department slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "jewellery"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/department", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-departments": {"bodyParam": null, "bodyRequired": false, "id": "christies-departments", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/departments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-lot": {"bodyParam": null, "bodyRequired": false, "id": "christies-lot", "method": "GET", "params": [{"description": "Lot object id, or a private-sale item id such as SN00681887-001", "in": "query", "name": "lot_id", "required": true, "type": "string", "x-example": "6616797"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/lot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lot_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-lot": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-lot", "method": "GET", "params": [{"description": "Online-only lot object id", "in": "query", "name": "item_id", "required": true, "type": "string", "x-example": "333618"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/online-lot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-lots", "method": "GET", "params": [{"description": "Online-only sale id from christies_online_sale", "in": "query", "name": "online_sale_id", "required": true, "type": "string", "x-example": "3909"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "LotNumber", "description": "Sort order", "enum": ["LotNumber", "CurrentBidLowToHigh", "CurrentBidHighToLow", "EstimateLowToHigh", "EstimateHighToLow", "StartingBidLowToHigh", "StartingBidHighToLow"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the sale", "in": "query", "name": "search_phrase", "type": "string"}, {"description": "Filter ids from the sale filters, separated by |", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"description": "Lowest price realised or current bid", "in": "query", "name": "price_low", "type": "string"}, {"description": "Highest price realised or current bid", "in": "query", "name": "price_high", "type": "string"}], "path": "/christies/online-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "online_sale_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["LotNumber", "CurrentBidLowToHigh", "CurrentBidHighToLow", "EstimateLowToHigh", "EstimateHighToLow", "StartingBidLowToHigh", "StartingBidHighToLow"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "search_phrase", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "price_low", "type": "string"}, {"in": "query", "name": "price_high", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-sale": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-sale", "method": "GET", "params": [{"description": "Sale id from christies_calendar; with sale_number", "in": "query", "name": "sale_id", "type": "string", "x-example": "31071"}, {"description": "Sale number from christies_calendar; with sale_id", "in": "query", "name": "sale_number", "type": "string", "x-example": "24369"}, {"description": "The online-only site sale id from an earlier response, instead of sale_id and sale_number", "in": "query", "name": "online_sale_id", "type": "string"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/online-sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "type": "string"}, {"in": "query", "name": "sale_number", "type": "string"}, {"in": "query", "name": "online_sale_id", "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-private-exhibition": {"bodyParam": null, "bodyRequired": false, "id": "christies-private-exhibition", "method": "GET", "params": [{"description": "Exhibition GUID from christies_private_sales", "in": "query", "name": "exhibition_id", "required": true, "type": "string", "x-example": "ca9f11a5-bcf2-4116-bb8f-6ea959414534"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/private-exhibition", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "exhibition_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-private-sales": {"bodyParam": null, "bodyRequired": false, "id": "christies-private-sales", "method": "GET", "params": [{"default": "exhibitions", "description": "List to return", "enum": ["exhibitions", "categories"], "in": "query", "name": "section", "type": "string"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/private-sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["exhibitions", "categories"], "in": "query", "name": "section", "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-results": {"bodyParam": null, "bodyRequired": false, "id": "christies-results", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"description": "Year, 1989 to the current year, with month", "in": "query", "minimum": 1989, "name": "year", "type": "integer", "x-example": 2024}, {"description": "Last month to load, with year; 1 loads the whole year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 11}, {"description": "Sale type; comma-separated values combine", "enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"description": "Saleroom group value from filters.location, such as HGK or NYG|NYP|NYR; comma-separated values combine", "in": "query", "name": "location", "type": "string"}, {"description": "Department group id from filters.category, such as 7; comma-separated values combine", "in": "query", "name": "category", "type": "string"}, {"description": "Keyword in sale titles", "in": "query", "name": "keyword", "type": "string"}], "path": "/christies/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-search": {"bodyParam": null, "bodyRequired": false, "id": "christies-search", "method": "GET", "params": [{"description": "Keyword in lot titles and descriptions; empty browses every lot", "in": "query", "name": "keyword", "type": "string", "x-example": "silver"}, {"default": "sold", "description": "Lot tab", "enum": ["sold", "available"], "in": "query", "name": "availability", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "date", "realized_asc", "realized_desc", "estimate_asc", "estimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Filter ids from filters, separated by |; for example CoaCategoryValues{Jewelry}", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"default": 1, "description": "Page, 1-based, up to 500", "in": "query", "maximum": 500, "minimum": 1, "name": "page", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"enum": ["sold", "available"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["relevance", "date", "realized_asc", "realized_desc", "estimate_asc", "estimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-search-auctions": {"bodyParam": null, "bodyRequired": false, "id": "christies-search-auctions", "method": "GET", "params": [{"description": "Keyword in sale titles; empty lists every sale", "in": "query", "name": "keyword", "type": "string", "x-example": "silver"}, {"description": "Past or upcoming sales", "enum": ["past", "upcoming"], "in": "query", "name": "availability", "type": "string"}, {"description": "Auction type; | combines", "enum": ["Live", "Online"], "in": "query", "name": "event_type", "type": "string"}, {"description": "Department group from filters, such as Fine+Art; | combines", "in": "query", "name": "category", "type": "string"}, {"description": "Sale city from filters, such as New+York; | combines", "in": "query", "name": "location", "type": "string"}, {"description": "Sale year, such as 2020; | combines", "in": "query", "name": "year", "type": "string"}, {"default": "end_date_desc", "description": "Sort by sale end date", "enum": ["end_date_desc", "end_date_asc"], "in": "query", "name": "sort_by", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/search-auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"enum": ["past", "upcoming"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["Live", "Online"], "in": "query", "name": "event_type", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"enum": ["end_date_desc", "end_date_asc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-specialist": {"bodyParam": null, "bodyRequired": false, "id": "christies-specialist", "method": "GET", "params": [{"description": "Private-sale item id", "in": "query", "name": "item_id", "required": true, "type": "string", "x-example": "SN00702160-001"}], "path": "/christies/specialist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-specialists": {"bodyParam": null, "bodyRequired": false, "id": "christies-specialists", "method": "GET", "params": [], "path": "/christies/specialists", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-christies-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function artist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-artist", $params, $responseType);
    }
    public function artist_lots(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-artist-lots", $params, $responseType);
    }
    public function artists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-artists", $params, $responseType);
    }
    public function auction(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-auction", $params, $responseType);
    }
    public function auction_lots(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-auction-lots", $params, $responseType);
    }
    public function auction_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-auction-results", $params, $responseType);
    }
    public function calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-calendar", $params, $responseType);
    }
    public function department(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-department", $params, $responseType);
    }
    public function departments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-departments", $params, $responseType);
    }
    public function lot(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-lot", $params, $responseType);
    }
    public function online_lot(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-online-lot", $params, $responseType);
    }
    public function online_lots(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-online-lots", $params, $responseType);
    }
    public function online_sale(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-online-sale", $params, $responseType);
    }
    public function private_exhibition(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-private-exhibition", $params, $responseType);
    }
    public function private_sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-private-sales", $params, $responseType);
    }
    public function results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-results", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-search", $params, $responseType);
    }
    public function search_auctions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-search-auctions", $params, $responseType);
    }
    public function specialist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-specialist", $params, $responseType);
    }
    public function specialists(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("christies-specialists", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
