# mw2wm

MediaWiki to WikiMark converter for the Trellis wiki engine
(`trellis-wiki/trellis`). See `README.md` for fetching, surveying and
converting. This repo is public: keep private wiki content out of it.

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
