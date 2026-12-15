import { ChristiesClient } from "../src/index.js";

const client = new ChristiesClient({ apiKey: "test-key" });
void client.artist({"slug": "sample"});
void client.request("christies-artist", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("christies-artist", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("christies-artist", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.artist({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("christies-artist", {"slug": "sample", "language": "en"}, { responseType: "text" });
const rawText: Promise<string> = client.request("christies-artist", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.artists();
void client.request("christies-artists");
// @ts-expect-error The selected operation requires its documented params.
void client.artist();
