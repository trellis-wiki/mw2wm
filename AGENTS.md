# mw2wm

MediaWiki to WikiMark converter for the Trellis wiki engine
(`trellis-wiki/trellis`). See `README.md` for fetching, surveying and
converting. This repo is meant to be public, like its siblings (`wikimark`,
`libwikimark`, `wikimark-python`). Never commit wiki content: no converted
pages, exports, or real page names in code, tests or commit messages. Use
invented names. Converted output and fetched input stay outside git.

## Conversion rules

- **Never evaluate at conversion time.** Template calls, parser functions
  (`#if`, `#switch`, `#expr`) and magic words (`lc`, `uc`, `formatnum`) stay
  calls. Every template becomes a `{{template-name args}}` call and parser
  functions become built-in calls (`{{if "cond" "then" "else"}}`), which
  Trellis resolves at render time. The same goes for `#subobject` and any
  other construct that produces output. Expanding them loses intent and ties
  the output to the conversion context.
- **Drop MediaWiki conventions, don't carry them over.** Output uses Trellis
  conventions: lowercase filenames and link targets, no pipes in links
  (`[text](target)` or `[[target]]`), no `Main` namespace (content at the
  root), named template params instead of numbered ones, `${var}` instead of
  `{{{arg}}}`, kebab-case template names, and headings starting at `#`
  (MediaWiki `== section ==` moves up one level). If a feature needs a
  MediaWiki pattern, design the WikiMark equivalent instead.

Trellis's Docker image doesn't include this repo.

## Inputs and local data

- `tools/fetch.py` mirrors a MediaWiki into `input/` (gitignored). It reads
  `MEDIAWIKI_URL`, `MEDIAWIKI_USERNAME` and `MEDIAWIKI_PASSWORD` from the
  environment. The source wiki was Scrith's old MediaWiki at
  `https://scrith.nkcx.net/mw/`, which is no longer running; Scrith now runs
  on Trellis.
- `clean-templates/` holds hand-cleaned replacements for templates the
  converter can't map (`__main__.py` reads it next to `input/`).
- `tests/fetch_corpus.py` downloads a test corpus from public wikis into
  `tests/corpus/` (gitignored, about 500 MB); re-fetch it when you need it.

## Secrets

- `kv/scrith/MEDIAWIKI_ADMIN_PASSWORD`: `MEDIAWIKI_PASSWORD` for the old Scrith
  MediaWiki (user `admin`).
