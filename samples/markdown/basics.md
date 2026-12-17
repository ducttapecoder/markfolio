Everyday Markdown
=================

Open this document beside its source. These examples use Universal flavor.
The title above is a setext heading: its text is underlined with equals signs.
Most headings here start with number signs instead.

## Formatting

Use *emphasis*, **strong emphasis**, ~~a superseded idea~~ and ==an important
point==. Inline code keeps `file.name` as code. A small success deserves :tada:.

Backslashes keep \*asterisks\* literal. A [named link](https://example.com)
has explicit label text; https://example.com is recognized as an extended
autolink. Links are destinations, not resources required to render the sample.

Double backticks let inline code hold a backtick: ``Press `Enter` to continue``.

## Images and references

![Bar chart of task status: three done, two in progress, one waiting](media/task-status.svg)

Look for the chart above: an image is a link with an exclamation mark before
it, and its bracketed text is the description a screen reader announces.

A reference link keeps a long address out of the sentence. Read the
[CommonMark specification][spec] or the [GitHub Flavored Markdown] reference;
their addresses are defined once, below this paragraph, and do not appear in
the preview.

[spec]: https://spec.commonmark.org/ "CommonMark specification"
[GitHub Flavored Markdown]: https://github.github.com/gfm/

Line breaks and characters
--------------------------

This heading is underlined with hyphens, the second setext level. Look for the
address below on three lines: a backslash at the end of a line breaks it there.
Two trailing spaces do the same, but editors often remove them unseen.

MarkFolio Samples\
12 Example Street\
Sample Town

Character references name a character the keyboard may lack: &copy; 2026,
caf&eacute;, an em dash (&#8212;) and an arrow (&#x2192;). The source shows the
codes; the preview shows the characters.

## Lists and tasks

- Prepare a short outline.
- Write the draft.
  - Check the facts.
  - Add a useful example.

1. Open the source.
2. Open the preview.
3. Compare the two.

A numbered list can start at any number. This one continues the steps above:

4. Ask for a review.
5. Publish the result.

- [x] Outline complete
- [ ] Draft ready for review
- [ ]

## Tables

| Item | Quantity | Ready |
| :--- | ---: | :---: |
| Notebook | 2 | Yes |
| Pen | 3 | Yes |
| USB-C \| HDMI adapter | 1 | `pending` |

Look for left, right and centered columns. The last row escapes a pipe with a
backslash so it stays in its cell, and keeps one cell as inline code. Use the
table commands when editing the source; their names are listed in MarkFolio's
command palette.

## Quotations

> A good example is small enough to read and complete enough to use.
>
> - Keep its setup visible.
> - Explain the expected result.

A reply can quote the question it answers, one quote inside another:

> > Can the example be shorter?
>
> Only if it still shows the result.

## Definitions

Preview
: The rendered document beside the editable source.

Source
: The Markdown text you keep and share.

## Code without a language

```
This is literal text.
*It is not emphasis inside a code fence.*
```

A block indented by four spaces is code too, with no fence and no language:

    Indented four spaces.
    *Still literal text.*

Continue with [document structure](structure.md) and [callouts](callouts.md).
