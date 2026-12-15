# Why might a Markdown README select two different formats?

A maintainer previews a file called `README.md`. Its heading looks right.
The maintainer then prepares a distribution without specifying the description
format. Would both routes select Markdown?

The Albertito-AI fork's [optional assistant](atlas_assist/README.md), introduced
in [pull request 2](https://github.com/Albertito-AI/readme_renderer/pull/2),
compares the two choices using only the fields you supply. It can explain a
possible mismatch without opening a package or rendering a document.

## Follow the two decisions

The example supplies a filename and a short excerpt.

```json
{"filename": "README.md", "excerpt": "# Package overview"}
```

1. The file route recognises the lower-case `.md` suffix and selects Markdown.
2. The package route has no `content_type` field. The assistant models the
   command-line default as reStructuredText. The heading has no bearing on
   that choice.

Run the example and the [focused tests](atlas_assist/check_domain.py)
from a trusted checkout with Python 3.10 or later.

```sh
python3 -ISB atlas_assist/assist.py demo
python3 -ISB -m unittest discover -s atlas_assist -p 'check_domain.py'
```

The result reports `file_format` as `md`, `package_format` as `rst` and
`package_default_used` as true. Add an explicit metadata value and compare.

```sh
printf '%s\n' '{"filename":"README.md","content_type":"text/markdown"}' |
  python3 -ISB atlas_assist/assist.py analyse
```

Both paths now select `md`. This exercise changes only the input to the
assistant. Inspect the built distribution's metadata separately.

## Try it

1. Keep `README.md` but supply an empty string as `content_type`. Is that
   equivalent to omitting the field?
2. Use `README.MD` and the exact header `text/markdown`. Which route can
   still identify a format?
3. For a reStructuredText excerpt, put a title on line 1 followed by 30
   lines beginning with `.. include::`. How many possible directives should
   be counted? Which line numbers will appear?

## Answer key

1. No. A present but empty value is unrecognised. The package default applies
   only when the field is absent.
2. The package route still selects Markdown. The file route recognises
   lower-case suffixes only.
3. The assistant counts all 30 matches and lists the first 20, lines 2 to 21
   of this excerpt. A literal example can also match. Inspect the surrounding
   text before concluding that a directive is active.

The [analysis code](atlas_assist/domain.py) scans for possible directives only
when at least one route selects reStructuredText. Its output cannot establish
that the document renders correctly or that a distribution will be accepted.
The exercise concerns only the fork's local assistant.
