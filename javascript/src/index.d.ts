import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ChristiesClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artist(params: OperationParamsMap["christies-artist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artistLots(params: OperationParamsMap["christies-artist-lots"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  artists(params?: OperationParamsMap["christies-artists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auction(params: OperationParamsMap["christies-auction"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auctionLots(params: OperationParamsMap["christies-auction-lots"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  auctionResults(params?: OperationParamsMap["christies-auction-results"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendar(params?: OperationParamsMap["christies-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  department(params: OperationParamsMap["christies-department"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  departments(params?: OperationParamsMap["christies-departments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lot(params: OperationParamsMap["christies-lot"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineLot(params: OperationParamsMap["christies-online-lot"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineLots(params: OperationParamsMap["christies-online-lots"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  onlineSale(params?: OperationParamsMap["christies-online-sale"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  privateExhibition(params: OperationParamsMap["christies-private-exhibition"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  privateSales(params?: OperationParamsMap["christies-private-sales"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  results(params?: OperationParamsMap["christies-results"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["christies-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchAuctions(params?: OperationParamsMap["christies-search-auctions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  specialist(params: OperationParamsMap["christies-specialist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  specialists(params?: OperationParamsMap["christies-specialists"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artist(params: OperationParamsMap["christies-artist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artistLots(params: OperationParamsMap["christies-artist-lots"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  artists(params?: OperationParamsMap["christies-artists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auction(params: OperationParamsMap["christies-auction"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auctionLots(params: OperationParamsMap["christies-auction-lots"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  auctionResults(params?: OperationParamsMap["christies-auction-results"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendar(params?: OperationParamsMap["christies-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  department(params: OperationParamsMap["christies-department"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  departments(params?: OperationParamsMap["christies-departments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lot(params: OperationParamsMap["christies-lot"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineLot(params: OperationParamsMap["christies-online-lot"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineLots(params: OperationParamsMap["christies-online-lots"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  onlineSale(params?: OperationParamsMap["christies-online-sale"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  privateExhibition(params: OperationParamsMap["christies-private-exhibition"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  privateSales(params?: OperationParamsMap["christies-private-sales"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  results(params?: OperationParamsMap["christies-results"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["christies-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchAuctions(params?: OperationParamsMap["christies-search-auctions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  specialist(params: OperationParamsMap["christies-specialist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  specialists(params?: OperationParamsMap["christies-specialists"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  artist(...args: OperationRequestArgs<"christies-artist">): Promise<OperationResponseMap["christies-artist"]>;
  artistLots(...args: OperationRequestArgs<"christies-artist-lots">): Promise<OperationResponseMap["christies-artist-lots"]>;
  artists(...args: OperationRequestArgs<"christies-artists">): Promise<OperationResponseMap["christies-artists"]>;
  auction(...args: OperationRequestArgs<"christies-auction">): Promise<OperationResponseMap["christies-auction"]>;
  auctionLots(...args: OperationRequestArgs<"christies-auction-lots">): Promise<OperationResponseMap["christies-auction-lots"]>;
  auctionResults(...args: OperationRequestArgs<"christies-auction-results">): Promise<OperationResponseMap["christies-auction-results"]>;
  calendar(...args: OperationRequestArgs<"christies-calendar">): Promise<OperationResponseMap["christies-calendar"]>;
  department(...args: OperationRequestArgs<"christies-department">): Promise<OperationResponseMap["christies-department"]>;
  departments(...args: OperationRequestArgs<"christies-departments">): Promise<OperationResponseMap["christies-departments"]>;
  lot(...args: OperationRequestArgs<"christies-lot">): Promise<OperationResponseMap["christies-lot"]>;
  onlineLot(...args: OperationRequestArgs<"christies-online-lot">): Promise<OperationResponseMap["christies-online-lot"]>;
  onlineLots(...args: OperationRequestArgs<"christies-online-lots">): Promise<OperationResponseMap["christies-online-lots"]>;
  onlineSale(...args: OperationRequestArgs<"christies-online-sale">): Promise<OperationResponseMap["christies-online-sale"]>;
  privateExhibition(...args: OperationRequestArgs<"christies-private-exhibition">): Promise<OperationResponseMap["christies-private-exhibition"]>;
  privateSales(...args: OperationRequestArgs<"christies-private-sales">): Promise<OperationResponseMap["christies-private-sales"]>;
  results(...args: OperationRequestArgs<"christies-results">): Promise<OperationResponseMap["christies-results"]>;
  search(...args: OperationRequestArgs<"christies-search">): Promise<OperationResponseMap["christies-search"]>;
  searchAuctions(...args: OperationRequestArgs<"christies-search-auctions">): Promise<OperationResponseMap["christies-search-auctions"]>;
  specialist(...args: OperationRequestArgs<"christies-specialist">): Promise<OperationResponseMap["christies-specialist"]>;
  specialists(...args: OperationRequestArgs<"christies-specialists">): Promise<OperationResponseMap["christies-specialists"]>;
}
export { ChristiesClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ChristiesClient;
