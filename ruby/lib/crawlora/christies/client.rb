require "json"
require "net/http"
require "uri"

module Crawlora
  module Christies
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"christies-artist": {"bodyParam": null, "bodyRequired": false, "id": "christies-artist", "method": "GET", "params": [{"description": "Artist page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "andy-warhol"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-artist-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-artist-lots", "method": "GET", "params": [{"description": "The artist page_id from christies_artist", "in": "query", "name": "page_id", "required": true, "type": "string", "x-example": "ceb571a4-5f50-4792-a857-f6d3e9dbc7d1"}, {"description": "The artist page datasource_id from christies_artist; all artist pages share the default", "in": "query", "name": "datasource_id", "type": "string"}, {"default": "all", "description": "Lots to list", "enum": ["all", "upcoming", "past"], "in": "query", "name": "availability", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "alllots_asc", "alllots_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the artist lots", "in": "query", "name": "keyword", "type": "string"}, {"description": "Filter ids from the artist filters, separated by |", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"default": 0, "description": "Index of the first lot, 50 lots per call", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artist-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page_id", "required": true, "type": "string"}, {"in": "query", "name": "datasource_id", "type": "string"}, {"enum": ["all", "upcoming", "past"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["relevance", "alllots_asc", "alllots_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-artists": {"bodyParam": null, "bodyRequired": false, "id": "christies-artists", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/artists", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-auction": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction", "method": "GET", "params": [{"description": "Sale id", "in": "query", "name": "sale_id", "required": true, "type": "string", "x-example": "31190"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/auction", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-auction-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction-lots", "method": "GET", "params": [{"description": "Sale id", "in": "query", "name": "sale_id", "required": true, "type": "string", "x-example": "31190"}, {"description": "Sale number", "in": "query", "name": "sale_number", "required": true, "type": "string", "x-example": "24543"}, {"description": "Saleroom code", "in": "query", "name": "sale_room_code", "required": true, "type": "string", "x-example": "CKS"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "lotnumber", "description": "Sort order", "enum": ["lotnumber", "highestimate_asc", "highestimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the sale", "in": "query", "name": "search_phrase", "type": "string"}, {"description": "Filter id from the sale page", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"description": "Return every lot of the selection in one response", "in": "query", "name": "load_all", "type": "boolean"}], "path": "/christies/auction-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "required": true, "type": "string"}, {"in": "query", "name": "sale_number", "required": true, "type": "string"}, {"in": "query", "name": "sale_room_code", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["lotnumber", "highestimate_asc", "highestimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "search_phrase", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "load_all", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "christies-auction-results": {"bodyParam": null, "bodyRequired": false, "id": "christies-auction-results", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"description": "Month 1-12; give with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Year, 1998 onward; give with month", "in": "query", "minimum": 1998, "name": "year", "type": "integer"}], "path": "/christies/auction-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "year", "type": "integer"}], "security": ["ApiKeyAuth"]}, "christies-calendar": {"bodyParam": null, "bodyRequired": false, "id": "christies-calendar", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"description": "Last year to load, with month; the current year or later", "in": "query", "name": "year", "type": "integer"}, {"description": "Last month to load, with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Sale type; comma-separated values combine", "enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"description": "Saleroom group value from filters.location, such as CKS or NEW|NYR; comma-separated values combine", "in": "query", "name": "location", "type": "string"}, {"description": "Department group id from filters.category, such as 7; comma-separated values combine", "in": "query", "name": "category", "type": "string"}, {"description": "Exhibition or event kind; comma-separated values combine", "enum": ["sellingExhibition", "specialExhibition", "learningAndLectures", "highlightsTour", "specialEvent"], "in": "query", "name": "exhibitions_and_events", "type": "string"}, {"description": "Marquee week or collection from series_options, or happening-now", "in": "query", "name": "series", "type": "string"}, {"description": "Keyword in event titles", "in": "query", "name": "keyword", "type": "string"}], "path": "/christies/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["sellingExhibition", "specialExhibition", "learningAndLectures", "highlightsTour", "specialEvent"], "in": "query", "name": "exhibitions_and_events", "type": "string"}, {"in": "query", "name": "series", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-department": {"bodyParam": null, "bodyRequired": false, "id": "christies-department", "method": "GET", "params": [{"description": "Department slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "jewellery"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/department", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-departments": {"bodyParam": null, "bodyRequired": false, "id": "christies-departments", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/departments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-lot": {"bodyParam": null, "bodyRequired": false, "id": "christies-lot", "method": "GET", "params": [{"description": "Lot object id, or a private-sale item id such as SN00681887-001", "in": "query", "name": "lot_id", "required": true, "type": "string", "x-example": "6616797"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/lot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lot_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-lot": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-lot", "method": "GET", "params": [{"description": "Online-only lot object id", "in": "query", "name": "item_id", "required": true, "type": "string", "x-example": "333618"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/online-lot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-lots": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-lots", "method": "GET", "params": [{"description": "Online-only sale id from christies_online_sale", "in": "query", "name": "online_sale_id", "required": true, "type": "string", "x-example": "3909"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "LotNumber", "description": "Sort order", "enum": ["LotNumber", "CurrentBidLowToHigh", "CurrentBidHighToLow", "EstimateLowToHigh", "EstimateHighToLow", "StartingBidLowToHigh", "StartingBidHighToLow"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Keyword within the sale", "in": "query", "name": "search_phrase", "type": "string"}, {"description": "Filter ids from the sale filters, separated by |", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"description": "Lowest price realised or current bid", "in": "query", "name": "price_low", "type": "string"}, {"description": "Highest price realised or current bid", "in": "query", "name": "price_high", "type": "string"}], "path": "/christies/online-lots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "online_sale_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["LotNumber", "CurrentBidLowToHigh", "CurrentBidHighToLow", "EstimateLowToHigh", "EstimateHighToLow", "StartingBidLowToHigh", "StartingBidHighToLow"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "search_phrase", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "price_low", "type": "string"}, {"in": "query", "name": "price_high", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-online-sale": {"bodyParam": null, "bodyRequired": false, "id": "christies-online-sale", "method": "GET", "params": [{"description": "Sale id from christies_calendar; with sale_number", "in": "query", "name": "sale_id", "type": "string", "x-example": "31071"}, {"description": "Sale number from christies_calendar; with sale_id", "in": "query", "name": "sale_number", "type": "string", "x-example": "24369"}, {"description": "The online-only site sale id from an earlier response, instead of sale_id and sale_number", "in": "query", "name": "online_sale_id", "type": "string"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/online-sale", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "sale_id", "type": "string"}, {"in": "query", "name": "sale_number", "type": "string"}, {"in": "query", "name": "online_sale_id", "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-private-exhibition": {"bodyParam": null, "bodyRequired": false, "id": "christies-private-exhibition", "method": "GET", "params": [{"description": "Exhibition GUID from christies_private_sales", "in": "query", "name": "exhibition_id", "required": true, "type": "string", "x-example": "ca9f11a5-bcf2-4116-bb8f-6ea959414534"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/private-exhibition", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "exhibition_id", "required": true, "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-private-sales": {"bodyParam": null, "bodyRequired": false, "id": "christies-private-sales", "method": "GET", "params": [{"default": "exhibitions", "description": "List to return", "enum": ["exhibitions", "categories"], "in": "query", "name": "section", "type": "string"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/private-sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["exhibitions", "categories"], "in": "query", "name": "section", "type": "string"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-results": {"bodyParam": null, "bodyRequired": false, "id": "christies-results", "method": "GET", "params": [{"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"description": "Year, 1989 to the current year, with month", "in": "query", "minimum": 1989, "name": "year", "type": "integer", "x-example": 2024}, {"description": "Last month to load, with year; 1 loads the whole year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer", "x-example": 11}, {"description": "Sale type; comma-separated values combine", "enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"description": "Saleroom group value from filters.location, such as HGK or NYG|NYP|NYR; comma-separated values combine", "in": "query", "name": "location", "type": "string"}, {"description": "Department group id from filters.category, such as 7; comma-separated values combine", "in": "query", "name": "category", "type": "string"}, {"description": "Keyword in sale titles", "in": "query", "name": "keyword", "type": "string"}], "path": "/christies/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"enum": ["live", "onlineOnly"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "keyword", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-search": {"bodyParam": null, "bodyRequired": false, "id": "christies-search", "method": "GET", "params": [{"description": "Keyword in lot titles and descriptions; empty browses every lot", "in": "query", "name": "keyword", "type": "string", "x-example": "silver"}, {"default": "sold", "description": "Lot tab", "enum": ["sold", "available"], "in": "query", "name": "availability", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "date", "realized_asc", "realized_desc", "estimate_asc", "estimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Filter ids from filters, separated by |; for example CoaCategoryValues{Jewelry}", "in": "query", "name": "filter_ids", "type": "string"}, {"description": "Lowest estimate", "in": "query", "name": "estimate_low", "type": "string"}, {"description": "Highest estimate", "in": "query", "name": "estimate_high", "type": "string"}, {"default": 1, "description": "Page, 1-based, up to 500", "in": "query", "maximum": 500, "minimum": 1, "name": "page", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"enum": ["sold", "available"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["relevance", "date", "realized_asc", "realized_desc", "estimate_asc", "estimate_desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "filter_ids", "type": "string"}, {"in": "query", "name": "estimate_low", "type": "string"}, {"in": "query", "name": "estimate_high", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-search-auctions": {"bodyParam": null, "bodyRequired": false, "id": "christies-search-auctions", "method": "GET", "params": [{"description": "Keyword in sale titles; empty lists every sale", "in": "query", "name": "keyword", "type": "string", "x-example": "silver"}, {"description": "Past or upcoming sales", "enum": ["past", "upcoming"], "in": "query", "name": "availability", "type": "string"}, {"description": "Auction type; | combines", "enum": ["Live", "Online"], "in": "query", "name": "event_type", "type": "string"}, {"description": "Department group from filters, such as Fine+Art; | combines", "in": "query", "name": "category", "type": "string"}, {"description": "Sale city from filters, such as New+York; | combines", "in": "query", "name": "location", "type": "string"}, {"description": "Sale year, such as 2020; | combines", "in": "query", "name": "year", "type": "string"}, {"default": "end_date_desc", "description": "Sort by sale end date", "enum": ["end_date_desc", "end_date_asc"], "in": "query", "name": "sort_by", "type": "string"}, {"default": 1, "description": "Page, 1-based", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": "en", "description": "Locale", "enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "path": "/christies/search-auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "type": "string"}, {"enum": ["past", "upcoming"], "in": "query", "name": "availability", "type": "string"}, {"enum": ["Live", "Online"], "in": "query", "name": "event_type", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "location", "type": "string"}, {"in": "query", "name": "year", "type": "string"}, {"enum": ["end_date_desc", "end_date_asc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-specialist": {"bodyParam": null, "bodyRequired": false, "id": "christies-specialist", "method": "GET", "params": [{"description": "Private-sale item id", "in": "query", "name": "item_id", "required": true, "type": "string", "x-example": "SN00702160-001"}], "path": "/christies/specialist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "christies-specialists": {"bodyParam": null, "bodyRequired": false, "id": "christies-specialists", "method": "GET", "params": [], "path": "/christies/specialists", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["christies-artist", "christies-artist-lots", "christies-artists", "christies-auction", "christies-auction-lots", "christies-auction-results", "christies-calendar", "christies-department", "christies-departments", "christies-lot", "christies-online-lot", "christies-online-lots", "christies-online-sale", "christies-private-exhibition", "christies-private-sales", "christies-results", "christies-search", "christies-search-auctions", "christies-specialist", "christies-specialists"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-christies-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('artist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-artist', params, response_type: response_type)
      end
      define_method('artist_lots') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-artist-lots', params, response_type: response_type)
      end
      define_method('artists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-artists', params, response_type: response_type)
      end
      define_method('auction') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-auction', params, response_type: response_type)
      end
      define_method('auction_lots') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-auction-lots', params, response_type: response_type)
      end
      define_method('auction_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-auction-results', params, response_type: response_type)
      end
      define_method('calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-calendar', params, response_type: response_type)
      end
      define_method('department') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-department', params, response_type: response_type)
      end
      define_method('departments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-departments', params, response_type: response_type)
      end
      define_method('lot') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-lot', params, response_type: response_type)
      end
      define_method('online_lot') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-online-lot', params, response_type: response_type)
      end
      define_method('online_lots') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-online-lots', params, response_type: response_type)
      end
      define_method('online_sale') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-online-sale', params, response_type: response_type)
      end
      define_method('private_exhibition') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-private-exhibition', params, response_type: response_type)
      end
      define_method('private_sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-private-sales', params, response_type: response_type)
      end
      define_method('results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-results', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-search', params, response_type: response_type)
      end
      define_method('search_auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-search-auctions', params, response_type: response_type)
      end
      define_method('specialist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-specialist', params, response_type: response_type)
      end
      define_method('specialists') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('christies-specialists', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
