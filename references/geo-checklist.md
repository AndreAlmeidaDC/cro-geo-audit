# Search and AI-discovery evidence checklist

“GEO” is treated here as an experimental layer of discovery and citation measurement, not a universal score.

## Crawl and index readiness

- Target pages return trustworthy, verified responses.
- Robots and meta directives match the publisher's intended policy.
- Search indexing, model training and user-initiated retrieval controls are evaluated separately.
- Canonicals, redirects, sitemap references and language alternatives are coherent.
- `noindex`, `nosnippet`, `max-snippet:0` and `X-Robots-Tag` are intentional. They also limit use in generative search features.
- JavaScript rendering limitations are declared. The bundled collectors read the HTTP response, not the rendered page.

## What not to recommend for Google

Google's guide to generative AI features in Search (May 2026) says these are not needed: `llms.txt` or other AI text files, content chunking, AI-specific rewriting and special schema. Chrome's Lighthouse has an experimental agentic-browsing audit that looks at `llms.txt`; that concerns browser agents, not Search. Present such files as optional experiments, never as a ranking fix.

Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## Entity and content clarity

- The organization, product, authorship, dates and claims are visible and consistent.
- Important answers are accessible in semantic text.
- Evidence, sources and limitations accompany consequential claims.
- Structured data is valid, eligible for its intended use and consistent with visible content.
- Lists, tables, FAQ or word count are recorded only as structure, never as citation probability.

## First-party observability

- Google Search Console data is used when supplied.
- Bing AI Performance data is used when supplied.
- Analytics separates search/assistant referrals where technically observable.
- Coverage period, property, locale and device are recorded.

## Controlled query experiments

- Query set represents brand, category, problem and comparison intents.
- Assistant, model or search mode, locale and date are recorded.
- Sessions are clean or their history is documented.
- Prompts are repeated and variance is reported.
- Cited URLs and claim accuracy matter more than a simple mention count.
- Results are an experiment sample, not a deterministic ranking.

## External evidence

- Third-party mentions are evaluated for relevance, independence and freshness.
- Directory presence is category-specific; there is no universal directory checklist.
- Backlinks or mentions are not assumed authoritative from domain suffix alone.
