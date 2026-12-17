# Mermaid in Markdown

Each case's heading anchor (`{#…}`) is its stable case ID. Recognized backtick,
tilde and Quarto fence forms should become diagrams, including inside
blockquotes and lists with preserved source provenance. The two quoted examples
at the end of the fence cases intentionally remain ordinary code.

Sizing attributes belong to this engine's Markdown fences rather than Mermaid
frontmatter; id, classes and title decorate the wrapper. Size fractions have no
percent sign or CSS unit.

The paired accessibility case adds title and description metadata without
changing the drawing, unlike the visibly different examples in
[styling](styling.md). Deliberate failures and host-owned theme requests are in
the [Mermaid fallbacks](../diagnostics/mermaid-fallbacks.md) diagnostics sample.

## Diagram width, scale and text size {#syntax-attributes-size}

The drawing requests 75 percent of its region's width, a 0.8 drawing scale and
slightly larger text. Inspect both live preview and exported documents.

```mermaid {#sample-sized-diagram .sample-diagram title="Sized document flow" scale=0.8 text-scale=1.2 width=0.75}
flowchart LR
  Source[Source] --> Parse[Parse] --> Render[Render]
```

## Diagram height {#syntax-attributes-height}

The tall diagram requests half of the available region's height. Compare it in a
document and a slide; the available region belongs to the selected output.

```mermaid {height=0.5}
flowchart TB
  Source[Source] --> Parse[Parse] --> Transform[Transform] --> Render[Render]
```

## A diagram inside a blockquote {#syntax-container-blockquote}

The diagram belongs to the quoted explanation.

> A document can quote a complete diagram.
>
> ```mermaid
> flowchart LR
>   Quote[Quoted source] --> Preview[Quoted diagram]
> ```

## A diagram inside a list item {#syntax-container-list}

The diagram belongs to a list item; its indentation must not become part of the
Mermaid source declaration.

1. Review the change.

   ```mermaid
   flowchart LR
     List[List item] --> Diagram[Nested diagram]
   ```

2. Continue the checklist.

## A backtick fence {#syntax-fence-backticks}

The usual Mermaid info string requests a left-to-right flowchart.

```mermaid
flowchart LR
  Source[Markdown] --> Diagram[Diagram]
```

## A tilde fence {#syntax-fence-tildes}

A tilde fence carries the legacy `graph` alias for a top-to-bottom flowchart.

~~~mermaid
graph TD
  Source[Markdown] --> Diagram[Diagram]
~~~

## A Quarto attribute fence {#syntax-fence-quarto}

The Quarto-style attribute fence also carries a diagram. This sample uses no
Quarto cell options, which are not engine sizing options.

```{mermaid}
flowchart RL
  Source[Markdown] --> Diagram[Diagram]
```

## A `.mermaid` class stays code {#syntax-literal-class-info}

An all-attribute info string with a `.mermaid` class remains a code block; only
the recognized Mermaid language forms request a diagram.

```{.mermaid scale=0.8}
flowchart LR
  Literal[Source text] --> Code[Code block]
```

## A quoted Mermaid example stays code {#syntax-literal-outer-fence}

The outer Markdown fence quotes a complete Mermaid example. The inner three
backticks are code content and must not create a diagram node.

````markdown
```mermaid
flowchart LR
  Literal[Source text] --> Code[Code block]
```
````

## Accessible title and description {#style-label-accessibility}

The title and multiline description name the diagram for assistive technology.
They describe the process without relying on the node colours.

### Normal

```mermaid
flowchart LR
  Source[Source] --> Check{Valid?}
  Check -->|yes| Preview[Preview]
  Check -->|no| Correct[Correct source]
  Correct --> Check
```

### With the request or metadata

```mermaid
flowchart LR
  accTitle: Document validation
  accDescr {
    A source document is checked before a preview is produced.
    Invalid source returns to the author for correction.
  }
  Source[Source] --> Check{Valid?}
  Check -->|yes| Preview[Preview]
  Check -->|no| Correct[Correct source]
  Correct --> Check
```
