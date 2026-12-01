// Get business posts with the ScrapeBadger Google Maps Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/posts.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-business-posts

const params = new URLSearchParams({
  data_id: '0x89c259aad34ec6ed:0x5ed74ccd09df1cd1',
});

const response = await fetch(`https://scrapebadger.com/v1/google/maps/posts?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
