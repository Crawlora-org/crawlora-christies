import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ChristiesClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-christies-js/0.1.0" });
    this["artist"] = (...args) => this.request("christies-artist", ...args);
    this["artistLots"] = (...args) => this.request("christies-artist-lots", ...args);
    this["artists"] = (...args) => this.request("christies-artists", ...args);
    this["auction"] = (...args) => this.request("christies-auction", ...args);
    this["auctionLots"] = (...args) => this.request("christies-auction-lots", ...args);
    this["auctionResults"] = (...args) => this.request("christies-auction-results", ...args);
    this["calendar"] = (...args) => this.request("christies-calendar", ...args);
    this["department"] = (...args) => this.request("christies-department", ...args);
    this["departments"] = (...args) => this.request("christies-departments", ...args);
    this["lot"] = (...args) => this.request("christies-lot", ...args);
    this["onlineLot"] = (...args) => this.request("christies-online-lot", ...args);
    this["onlineLots"] = (...args) => this.request("christies-online-lots", ...args);
    this["onlineSale"] = (...args) => this.request("christies-online-sale", ...args);
    this["privateExhibition"] = (...args) => this.request("christies-private-exhibition", ...args);
    this["privateSales"] = (...args) => this.request("christies-private-sales", ...args);
    this["results"] = (...args) => this.request("christies-results", ...args);
    this["search"] = (...args) => this.request("christies-search", ...args);
    this["searchAuctions"] = (...args) => this.request("christies-search-auctions", ...args);
    this["specialist"] = (...args) => this.request("christies-specialist", ...args);
    this["specialists"] = (...args) => this.request("christies-specialists", ...args);
  }
}

export { ChristiesClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ChristiesClient;
