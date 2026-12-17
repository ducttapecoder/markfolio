# Try compatibility quick fixes

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

This file deliberately mixes portable and nonportable forms. Open the copy's
file and choose a target in Report differences mode, place the cursor on a warning,
then use the lightbulb or Ctrl+. to apply the named rewrite. Fix all applies
that kind of fix across the document. Undo before trying another target.

| Target | Exercise | Fix kind |
| --- | --- | --- |
| GitHub | Short table delimiters | `table-delimiter-pad` |
| Obsidian, Pandoc, Quarto | Math fence | `math-fence-to-dollars` |
| GitHub, GitLab, Obsidian | Attribute Mermaid fence | `mermaid-attribute-fence-to-plain` |
| Quarto | Plain Mermaid fence | `mermaid-plain-to-attribute-fence` |
| Pandoc, Quarto | Indented div | `fenced-div-dedent` |
| GitHub, GitLab, Obsidian | Callout div | `callout-div-to-alert` |
| Quarto | Alert quote | `alert-to-callout-div` |
| GitHub, GitLab, MyST | Inline note | `inline-footnote-to-reference` |
| GitLab, Obsidian, Pandoc, Quarto | Single-tilde strike, with GitHub flavor | `strike-double-tilde` |
| GFM Spec, Pandoc, Quarto, MyST | Emoji | `emoji-shortcode-to-unicode` |

## Table and math

| A | B |
| - | - |
| 1 | 2 |

```math
E = mc^2
```

## Diagrams

```{mermaid}
flowchart LR
  A --> B
```

```mermaid
flowchart LR
  C --> D
```

## Containers and alerts

  ::: {.note}
  An intentionally indented div.
  :::

::: {.callout-note}
A callout that can become an alert quote.
:::

> [!NOTE]
> An alert that can become a Quarto callout div.

## Inline forms

This has an inline note.^[Move this text into a reference definition.]
`markfolio.edit.footnoteDefinitionPlacement` chooses document, section or block
placement when converting the note.

With GitHub flavor, ~old wording~ means strikethrough. Keep that flavor while
selecting a target that requires double tildes, so the rewrite preserves meaning.

Celebrate with :smile: before publishing to a target without shortcodes.
