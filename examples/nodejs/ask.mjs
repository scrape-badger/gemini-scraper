// Ask Gemini a question with the ScrapeBadger Gemini Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/ask.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/gemini/ask

const params = new URLSearchParams({
  prompt: 'What are the best noise cancelling headphones in 2026?',
  country: 'US',
});

const response = await fetch(`https://scrapebadger.com/v1/gemini/ask?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(180000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
