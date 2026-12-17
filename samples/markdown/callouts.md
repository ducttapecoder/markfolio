# Callouts and alerts

Open this document with Universal flavor. These forms share callout semantics
in MarkFolio, while other Markdown readers support different subsets.

## GitHub alert

> [!NOTE]
> A short note draws attention without interrupting the flow of the document.

> [!WARNING]
> Review the estimate before making a commitment.

## Obsidian callout

> [!tip]+ A helpful next step
> This callout starts expanded. Use its disclosure control to fold it.

> [!faq]- Why keep the source?
> This callout starts folded. Expand it to read the answer: the source stays
> editable and portable even when a reader does not recognize this presentation.

## Quarto callout div

::: {.callout-note}
This callout uses a fenced div. It can contain a paragraph and a list:

- Check the source.
- Compare its rendered structure.
:::

## GitLab titled alert

> [!WARNING] Back up first
> GitLab shows one of GitHub's alert types with a title on the marker line.

Titles, folding and custom types do not all survive a GitHub compatibility
target. See [compatibility](../guide/compatibility.md) before
sharing a document with a different reader.
