package net.crawlora.christies;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Christie’s endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 20;
    public static final List<String> OPERATION_IDS = List.of(
            "christies-artist",
            "christies-artist-lots",
            "christies-artists",
            "christies-auction",
            "christies-auction-lots",
            "christies-auction-results",
            "christies-calendar",
            "christies-department",
            "christies-departments",
            "christies-lot",
            "christies-online-lot",
            "christies-online-lots",
            "christies-online-sale",
            "christies-private-exhibition",
            "christies-private-sales",
            "christies-results",
            "christies-search",
            "christies-search-auctions",
            "christies-specialist",
            "christies-specialists"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("christies-artist", new Operation("christies-artist", "GET", "/christies/artist", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-artist-lots", new Operation("christies-artist-lots", "GET", "/christies/artist-lots", Map.ofEntries(Map.entry("page_id", new Param("page_id", "query", true, "string", List.of(), "csv")), Map.entry("datasource_id", new Param("datasource_id", "query", false, "string", List.of(), "csv")), Map.entry("availability", new Param("availability", "query", false, "string", List.of("all", "upcoming", "past"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("relevance", "alllots_asc", "alllots_desc"), "csv")), Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("filter_ids", new Param("filter_ids", "query", false, "string", List.of(), "csv")), Map.entry("estimate_low", new Param("estimate_low", "query", false, "string", List.of(), "csv")), Map.entry("estimate_high", new Param("estimate_high", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-artists", new Operation("christies-artists", "GET", "/christies/artists", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-auction", new Operation("christies-auction", "GET", "/christies/auction", Map.ofEntries(Map.entry("sale_id", new Param("sale_id", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-auction-lots", new Operation("christies-auction-lots", "GET", "/christies/auction-lots", Map.ofEntries(Map.entry("sale_id", new Param("sale_id", "query", true, "string", List.of(), "csv")), Map.entry("sale_number", new Param("sale_number", "query", true, "string", List.of(), "csv")), Map.entry("sale_room_code", new Param("sale_room_code", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("lotnumber", "highestimate_asc", "highestimate_desc"), "csv")), Map.entry("search_phrase", new Param("search_phrase", "query", false, "string", List.of(), "csv")), Map.entry("filter_ids", new Param("filter_ids", "query", false, "string", List.of(), "csv")), Map.entry("estimate_low", new Param("estimate_low", "query", false, "string", List.of(), "csv")), Map.entry("estimate_high", new Param("estimate_high", "query", false, "string", List.of(), "csv")), Map.entry("load_all", new Param("load_all", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-auction-results", new Operation("christies-auction-results", "GET", "/christies/auction-results", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt", "ja", "ko"), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-calendar", new Operation("christies-calendar", "GET", "/christies/calendar", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("live", "onlineOnly"), "csv")), Map.entry("location", new Param("location", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("exhibitions_and_events", new Param("exhibitions_and_events", "query", false, "string", List.of("sellingExhibition", "specialExhibition", "learningAndLectures", "highlightsTour", "specialEvent"), "csv")), Map.entry("series", new Param("series", "query", false, "string", List.of(), "csv")), Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-department", new Operation("christies-department", "GET", "/christies/department", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-departments", new Operation("christies-departments", "GET", "/christies/departments", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-lot", new Operation("christies-lot", "GET", "/christies/lot", Map.ofEntries(Map.entry("lot_id", new Param("lot_id", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-online-lot", new Operation("christies-online-lot", "GET", "/christies/online-lot", Map.ofEntries(Map.entry("item_id", new Param("item_id", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-online-lots", new Operation("christies-online-lots", "GET", "/christies/online-lots", Map.ofEntries(Map.entry("online_sale_id", new Param("online_sale_id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("LotNumber", "CurrentBidLowToHigh", "CurrentBidHighToLow", "EstimateLowToHigh", "EstimateHighToLow", "StartingBidLowToHigh", "StartingBidHighToLow"), "csv")), Map.entry("search_phrase", new Param("search_phrase", "query", false, "string", List.of(), "csv")), Map.entry("filter_ids", new Param("filter_ids", "query", false, "string", List.of(), "csv")), Map.entry("estimate_low", new Param("estimate_low", "query", false, "string", List.of(), "csv")), Map.entry("estimate_high", new Param("estimate_high", "query", false, "string", List.of(), "csv")), Map.entry("price_low", new Param("price_low", "query", false, "string", List.of(), "csv")), Map.entry("price_high", new Param("price_high", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-online-sale", new Operation("christies-online-sale", "GET", "/christies/online-sale", Map.ofEntries(Map.entry("sale_id", new Param("sale_id", "query", false, "string", List.of(), "csv")), Map.entry("sale_number", new Param("sale_number", "query", false, "string", List.of(), "csv")), Map.entry("online_sale_id", new Param("online_sale_id", "query", false, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-private-exhibition", new Operation("christies-private-exhibition", "GET", "/christies/private-exhibition", Map.ofEntries(Map.entry("exhibition_id", new Param("exhibition_id", "query", true, "string", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-private-sales", new Operation("christies-private-sales", "GET", "/christies/private-sales", Map.ofEntries(Map.entry("section", new Param("section", "query", false, "string", List.of("exhibitions", "categories"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-results", new Operation("christies-results", "GET", "/christies/results", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("live", "onlineOnly"), "csv")), Map.entry("location", new Param("location", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-search", new Operation("christies-search", "GET", "/christies/search", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("availability", new Param("availability", "query", false, "string", List.of("sold", "available"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("relevance", "date", "realized_asc", "realized_desc", "estimate_asc", "estimate_desc"), "csv")), Map.entry("filter_ids", new Param("filter_ids", "query", false, "string", List.of(), "csv")), Map.entry("estimate_low", new Param("estimate_low", "query", false, "string", List.of(), "csv")), Map.entry("estimate_high", new Param("estimate_high", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-search-auctions", new Operation("christies-search-auctions", "GET", "/christies/search-auctions", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", false, "string", List.of(), "csv")), Map.entry("availability", new Param("availability", "query", false, "string", List.of("past", "upcoming"), "csv")), Map.entry("event_type", new Param("event_type", "query", false, "string", List.of("Live", "Online"), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("location", new Param("location", "query", false, "string", List.of(), "csv")), Map.entry("year", new Param("year", "query", false, "string", List.of(), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("end_date_desc", "end_date_asc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "zh", "zh-cn", "fr", "it", "es", "de", "pt"), "csv"))), List.of("application/json")));
        operations.put("christies-specialist", new Operation("christies-specialist", "GET", "/christies/specialist", Map.ofEntries(Map.entry("item_id", new Param("item_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("christies-specialists", new Operation("christies-specialists", "GET", "/christies/specialists", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Christie’s operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object artist(Map<String, ?> params) { return request("christies-artist", params); }
    public Object artistLots(Map<String, ?> params) { return request("christies-artist-lots", params); }
    public Object artists(Map<String, ?> params) { return request("christies-artists", params); }
    public Object auction(Map<String, ?> params) { return request("christies-auction", params); }
    public Object auctionLots(Map<String, ?> params) { return request("christies-auction-lots", params); }
    public Object auctionResults(Map<String, ?> params) { return request("christies-auction-results", params); }
    public Object calendar(Map<String, ?> params) { return request("christies-calendar", params); }
    public Object department(Map<String, ?> params) { return request("christies-department", params); }
    public Object departments(Map<String, ?> params) { return request("christies-departments", params); }
    public Object lot(Map<String, ?> params) { return request("christies-lot", params); }
    public Object onlineLot(Map<String, ?> params) { return request("christies-online-lot", params); }
    public Object onlineLots(Map<String, ?> params) { return request("christies-online-lots", params); }
    public Object onlineSale(Map<String, ?> params) { return request("christies-online-sale", params); }
    public Object privateExhibition(Map<String, ?> params) { return request("christies-private-exhibition", params); }
    public Object privateSales(Map<String, ?> params) { return request("christies-private-sales", params); }
    public Object results(Map<String, ?> params) { return request("christies-results", params); }
    public Object search(Map<String, ?> params) { return request("christies-search", params); }
    public Object searchAuctions(Map<String, ?> params) { return request("christies-search-auctions", params); }
    public Object specialist(Map<String, ?> params) { return request("christies-specialist", params); }
    public Object specialists(Map<String, ?> params) { return request("christies-specialists", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
