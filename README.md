# cro-geo-audit

Evidence-based website audit toolkit for CRO, UX, SEO and search/AI discovery readiness.

Version `2026.09.02` removed the old universal GEO score and replaced it with source-labeled evidence, first-party measurement slots and reproducible experiments.

## What is new in 2026.12.26

- Fixed: robots.txt is evaluated by RFC 9309 (longest match, wildcards, exact agent), the same on every Python version.
- Fixed: missing robots.txt means allowed; a refused or failing one means unknown. Error pages are no longer audited as the site.
- Fixed: plain HTTP was reported as verified transport. DNS rebinding between check and connection is closed for direct connections.
- Added: noindex, nosnippet and X-Robots-Tag evidence, declared sitemaps, Claude-SearchBot, Claude-User and Perplexity-User.
- Changed: schema 3.1. `registry_verified_at` is now `registry_reviewed_at`, source `rendered_html` is now `response_html`, and page bodies left the report.
- Updates are now scripted (`scripts/skill_update.py`): cached check, consented update and rollback, pinned origin and integrity manifest.

## Updating

```bash
python3 scripts/skill_update.py check                      # read-only
python3 scripts/skill_update.py apply --version X --yes    # after you approve
python3 scripts/skill_update.py rollback --yes             # undo (copied installs)
```

Copies older than this version need one last manual update (`git pull` or a fresh download),
because the script did not exist in them. Details in
[references/version-check.md](references/version-check.md).

## Why the model changed

The previous implementation assigned points for crawlers, JSON-LD, FAQs, lists, tables, word count and estimated Google result volume, then called the total “AI visibility”. Those observations can be useful, but they do not measure ranking, citation probability or share of voice. The new version refuses that false precision.

## Main safeguards

- verified TLS; certificate errors are reported and never bypassed;
- public-target allowlist by default, with SSRF protection on redirects;
- bounded response size and timeouts;
- no Google result scraping;
- no hardcoded industry prompts or universal directory checklist;
- crawler purposes kept separate;
- no form submission, checkout or external mutation without authorization;
- no dependency installation; collectors use the Python standard library.

## Commands

```bash
python3 scripts/technical_audit.py https://example.com > technical.json
python3 scripts/seo_meta_check.py https://example.com https://example.com/pricing > pages.json
python3 scripts/geo_audit.py https://example.com \
  --brand "Example" \
  --category "workflow orchestration software" \
  --competitors "Competitor A,Competitor B" > discovery.json
```

Internal targets are blocked unless explicitly approved:

```bash
python3 scripts/technical_audit.py http://internal.example --allow-private
```

## Evidence statuses

| Status | Meaning |
|---|---|
| `observed` | Directly found in a page, response, robots file or rendered interface. |
| `measured` | Produced by an appropriate measurement system or controlled experiment. |
| `inferred` | Reasoned from evidence, with assumptions stated. |
| `not_measured` | The environment or supplied data did not support the conclusion. |

## Validation

```bash
python3 scripts/validate_skill.py
python3 scripts/test_evidence_audit.py
python3 -m py_compile scripts/*.py
```

## Limits

A static audit does not measure conversion, field performance, indexation, assistant visibility or security exploitability. Those require analytics, field data, search-console inputs, controlled experiments, browser testing or a dedicated security review.
