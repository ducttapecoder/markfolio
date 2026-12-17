# Mermaid fallbacks and policy cases

These Mermaid cases are deliberate: each shows a fallback or a policy at work,
not starter content. Each case's heading anchor (`{#…}`) is its stable case ID,
and the sentence under it says what to expect.

- **Version utility.** Mermaid's `info` declaration draws the bundled version
  rather than a graph.
- **Invalid syntax, an unknown type and ZenUML.** Each raises
  `MD-RENDER-MERMAID-INVALID` and keeps readable source: the first has an
  unclosed node label, the second names no diagram type Mermaid knows, and
  ZenUML is an external integration this engine does not bundle.
- **Blocked remote resources.** A style's background image and an image node
  each raise `MD-SECURITY-MERMAID-IMAGE-BLOCKED`: the layout refuses remote
  images. The URLs are unreachable test data, not network dependencies.
- **Theme requests.** Each pair draws the same diagram twice, the second time
  requesting a Mermaid theme or another host-owned key (`themeCSS`, a font
  family, dark mode). The host owns these keys, so a request can't replace them
  even where author configuration is allowed: both drawings must look the same.
  Under a host that doesn't permit author configuration (VS Code's Restricted
  Mode), the request is ignored with `MD-SECURITY-MERMAID-CONFIG-IGNORED`.

The valid diagrams and their styling are in the
[Mermaid gallery](../mermaid/README.md).

## Mermaid version utility {#special-info}

Expected: the bundled Mermaid version as a utility drawing, rather than a graph.

```mermaid
info
```

## Invalid syntax {#special-invalid-syntax}

Expected: `MD-RENDER-MERMAID-INVALID` and readable source; an unclosed node
label must not become a successful drawing.

```mermaid
flowchart LR
  Start[Missing closing bracket
```

## Unknown diagram type {#special-unknown-type}

Expected: `MD-RENDER-MERMAID-INVALID` and readable source for an unknown type.

```mermaid
unicornDiagram
  A --> B
```

## ZenUML, not bundled {#special-zenuml-unbundled}

Expected: `MD-RENDER-MERMAID-INVALID` and readable source. ZenUML requires an
external diagram integration; this engine does not register it.

```mermaid
zenuml
  User->Service: request
```

## A style's remote resource refused {#special-resource-style-refused}

Expected: the diagram drawn without its style's image, which the layout's CSP
refuses, with `MD-SECURITY-MERMAID-IMAGE-BLOCKED` beside it. The URL is
intentionally unreachable test data, not an image dependency.

```mermaid
stateDiagram-v2
  classDef remote background-image:url(https://example.invalid/mermaid-resource.png)
  class Refused remote
  Refused --> Drawn
```

## A remote image blocked {#special-image-blocked}

Expected: `MD-SECURITY-MERMAID-IMAGE-BLOCKED` when the layout's CSP refuses the
image node's image, with source retained. No request to this image destination
is permitted.

```mermaid
flowchart LR
  A@{ img: "https://example.invalid/mermaid-image.png", label: "Blocked image", w: 80, h: 60 }
  A --> B[Retained source]
```

## Neutral theme request {#style-theme-neutral-request}

The neutral theme request stays ignored; the host decides the active theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: neutral
---
flowchart LR
  Request --> HostTheme
```

## Base theme request {#style-theme-base-request}

The base theme request stays ignored; a host may already choose base for its token
bridge, but that choice comes from the host.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: base
---
flowchart LR
  Request --> HostTheme
```

## Theme CSS request {#style-theme-css-request}

The safe local CSS request still stays ignored because `themeCSS` is host-owned.
Use supported local `style` or `classDef` statements for document-level styling.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  themeCSS: '.node rect { stroke-width: 4px; }'
---
flowchart LR
  Request --> HostTheme
```

## Font family and dark mode request {#style-theme-font-family-request}

The document's font family and dark-mode requests stay ignored, preserving the
host's font and colour-scheme choices.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  fontFamily: monospace
  darkMode: true
---
flowchart LR
  Request --> HostTheme
```

## Neo theme request {#style-theme-neo-request}

The document requests Mermaid's `neo` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: neo
---
flowchart LR
  Request --> HostTheme
```

## Neo dark theme request {#style-theme-neo-dark-request}

The document requests Mermaid's `neo-dark` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: neo-dark
---
flowchart LR
  Request --> HostTheme
```

## Redux theme request {#style-theme-redux-request}

The document requests Mermaid's `redux` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: redux
---
flowchart LR
  Request --> HostTheme
```

## Redux dark theme request {#style-theme-redux-dark-request}

The document requests Mermaid's `redux-dark` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: redux-dark
---
flowchart LR
  Request --> HostTheme
```

## Redux colour theme request {#style-theme-redux-color-request}

The document requests Mermaid's `redux-color` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: redux-color
---
flowchart LR
  Request --> HostTheme
```

## Redux dark colour theme request {#style-theme-redux-dark-color-request}

The document requests Mermaid's `redux-dark-color` theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: redux-dark-color
---
flowchart LR
  Request --> HostTheme
```

## Default theme request {#style-theme-default-request}

The document requests Mermaid's default theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: default
---
flowchart LR
  Request --> HostTheme
```

## Dark theme request {#style-theme-dark-request}

The document requests Mermaid's dark theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: dark
---
flowchart LR
  Request --> HostTheme
```

## Forest theme request {#style-theme-forest-request}

The document requests Mermaid's forest theme; the engine retains its host theme.

### Normal

```mermaid
flowchart LR
  Request --> HostTheme
```

### With the request or metadata

```mermaid
---
config:
  theme: forest
---
flowchart LR
  Request --> HostTheme
```
