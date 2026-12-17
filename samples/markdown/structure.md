# Document structure

The marker below creates a contents list. Compare it with the preview outline.

[[_TOC_]]

## Route {#route}

The heading's explicit ID makes [this link](#route) return here in MarkFolio,
even if you change its visible title. Other readers may use different IDs.

### A smaller section

Heading levels describe the document hierarchy. A thematic break separates
topics without requesting a printed page break.

---

## Footnotes

This sentence has a named note.[^context] This one uses an inline note.^[An
inline note keeps its content beside its reference in the source.]

Follow either reference to its numbered note, then follow the backlink.
Definitions may appear later in the document; copy them with the references.

## Attributes and containers

[A marked span]{.mark} applies a known semantic class to bracketed text.
Arbitrary classes depend on the host's allowed attributes and theme; adding a
class does not install a stylesheet.

::: {.note}
This is a generic container with **ordinary Markdown** inside it. A generic
container groups content; it need not have a visible border or background.
:::

## Safe HTML

An inline keyboard label such as <kbd>Enter</kbd> can appear in a paragraph.

<div>
This is a block of plain HTML text.
</div>

HTML is sanitized by the host. Scripts, frames and unsafe attributes are not a
way to add executable behavior. The [diagnostic example](../diagnostics/restricted-html.md)
shows what removal looks like; it is intentionally separate from this document.

[^context]: The note and its reference belong to the same document.
