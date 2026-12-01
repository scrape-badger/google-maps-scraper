// Get place reviews with the ScrapeBadger Google Maps Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/reviews.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/google/google-maps/get-place-reviews

const params = new URLSearchParams({
  data_id: '0x89c2598f7ff4aa09:0x313547e757cb8cea',
  sort_by: 'newestFirst',
});

const response = await fetch(`https://scrapebadger.com/v1/google/maps/reviews?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
