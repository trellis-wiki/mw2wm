"""Template names Trellis renders with its own built-in modules.

Trellis resolves a built-in before any template page with the same name,
so a converted ``templates/<name>.wm`` for one of these is never used. It
only misleads whoever edits it. ``mw2wm build`` skips those pages and lists
them in the report; ``--keep-builtin-templates`` writes them anyway.

Keep in step with ``trellis.builtins.names()`` in the Trellis repo.
"""

TRELLIS_BUILTINS: frozenset[str] = frozenset({
    "anchorencode", "birth-date-and-age", "coord", "count", "expr",
    "formatnum", "hatnote", "if", "ifeq", "iferror", "ifexist", "ifexpr",
    "infobox", "lang", "lc", "lcfirst", "len", "nobr", "nowrap",
    "page-list", "plural", "pos", "quote", "replace", "sub", "subobject",
    "switch", "titleparts", "tl", "trim", "uc", "ucfirst", "url",
    "urlencode",
})
