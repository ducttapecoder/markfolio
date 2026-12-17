# Mermaid styling, configuration and labels

Each case's heading anchor (`{#…}`) is its stable case ID.
Local `style`, `classDef` and diagram-specific styling statements do not require
author configuration. Literal colours should be inspected in light and dark
host themes.

Frontmatter configuration for palettes, fonts, looks, layout and curves requires
the host to permit author configuration: the cases marked "(trusted workspace)"
need it, and VS Code permits it in a trusted workspace, not in Restricted Mode.
The default policy ignores it with `MD-SECURITY-MERMAID-CONFIG-IGNORED`.
Mermaid frontmatter is inside the fence and
is separate from Markdown document frontmatter. Chart palette samples assume the
host's Mermaid base theme. Compare layout and routing without assuming exact
pixel coordinates.

Compare Screen's HTML labels with Document/export SVG-text labels: formatting
that needs HTML can differ, while text and accessible names should stay useful.
Static exports retain animated-edge drawings without promising motion.

Each case pairs the same diagram content with a normal or named reference drawing
and its styled version. The Neo and legacy-spacing cases explicitly name their
classic and Dagre references so their intended differences can be seen.
The browser tests require a visible pixel difference. Nonvisual accessibility
metadata is compared separately in
[Markdown integration](markdown-integration.md#style-label-accessibility), and
host-owned theme requests in the
[Mermaid fallbacks](../diagnostics/mermaid-fallbacks.md#style-theme-neutral-request).

## Pie chart palette (trusted workspace) {#style-chart-pie-palette}

With author configuration enabled, the three slices request blue, amber and green
in declaration order. Labels must remain visible over the colours.

### Normal

```mermaid
pie showData
  title Review outcomes
  "Accepted" : 6
  "Revised" : 3
  "Deferred" : 1
```

### Styled

```mermaid
---
config:
  themeVariables:
    pie1: '#2563eb'
    pie2: '#f59e0b'
    pie3: '#16a34a'
---
pie showData
  title Review outcomes
  "Accepted" : 6
  "Revised" : 3
  "Deferred" : 1
```

## XY chart palette (trusted workspace) {#style-chart-xy-palette}

With author configuration enabled, the bar and line plots request distinct
colours. XY-chart palettes use a nested `xyChart` theme-variable object.

### Normal

```mermaid
xychart-beta
  title "Pages reviewed"
  x-axis [Mon, Tue, Wed]
  y-axis "Pages" 0 --> 10
  bar [4, 7, 8]
  line [3, 5, 9]
```

### Styled

```mermaid
---
config:
  themeVariables:
    xyChart:
      plotColorPalette: '#2563eb,#ea580c'
---
xychart-beta
  title "Pages reviewed"
  x-axis [Mon, Tue, Wed]
  y-axis "Pages" 0 --> 10
  bar [4, 7, 8]
  line [3, 5, 9]
```

## Sequence diagram colours (trusted workspace) {#style-chart-sequence-colours}

With author configuration enabled, participant boxes request blue and notes amber.
This tests named sequence theme variables rather than flowchart classes.

### Normal

```mermaid
sequenceDiagram
  participant Author
  participant Preview
  Author->>Preview: Render
  Note over Author,Preview: Check colours and contrast
  Preview-->>Author: Ready
```

### Styled

```mermaid
---
config:
  themeVariables:
    actorBkg: '#dbeafe'
    actorBorder: '#1e40af'
    actorTextColor: '#172554'
    noteBkgColor: '#fef3c7'
    noteTextColor: '#451a03'
---
sequenceDiagram
  participant Author
  participant Preview
  Author->>Preview: Render
  Note over Author,Preview: Check colours and contrast
  Preview-->>Author: Ready
```

## Theme variables palette (trusted workspace) {#style-config-palette}

With author configuration enabled and a host using Mermaid's base theme, expect
strong blue fills and dark blue borders; use hexadecimal palette values. A host
using another Mermaid theme may derive different colours from these variables.
The host seeds concrete flowchart variables too, so set `mainBkg` and `nodeBorder`
alongside the primary palette to override those resolved values.

### Normal

```mermaid
---
title: Author palette
---
flowchart LR
  Manuscript[Manuscript] --> Proof{Proof checked?} --> Release[Release]
```

### Styled

```mermaid
---
title: Author palette
config:
  themeVariables:
    primaryColor: '#93c5fd'
    primaryBorderColor: '#1e40af'
    primaryTextColor: '#172554'
    mainBkg: '#93c5fd'
    nodeBorder: '#1e40af'
    nodeTextColor: '#172554'
    lineColor: '#475569'
---
flowchart LR
  Manuscript[Manuscript] --> Proof{Proof checked?} --> Release[Release]
```

## Label font size (trusted workspace) {#style-config-font-size}

With author configuration enabled, request a 22 px label size without requesting
a different font family; the host owns the family.

### Normal

```mermaid
flowchart LR
  Small[Readable label] --> Large[Same requested size]
```

### Styled

```mermaid
---
config:
  themeVariables:
    fontSize: '22px'
---
flowchart LR
  Small[Readable label] --> Large[Same requested size]
```

## Init directive rank spacing (trusted workspace) {#style-config-init-directive}

This legacy init directive widens the spacing between flowchart ranks. Both
drawings explicitly use Dagre, which reads `rankSpacing`; the host's default ELK
layout ignores that setting. Frontmatter is preferred for new diagrams.

### Normal (Dagre reference)

```mermaid
---
config:
  layout: dagre
---
flowchart TB
  Manuscript --> Proof --> Release
```

### Styled

```mermaid
%%{init: {"layout": "dagre", "flowchart": {"rankSpacing": 140, "nodeSpacing": 80}}}%%
flowchart TB
  Manuscript --> Proof --> Release
```

## Sequence diagram configuration (trusted workspace) {#style-config-sequence}

With author configuration enabled, participant boxes are mirrored at the bottom
and messages are numbered through diagram-specific configuration.

### Normal

```mermaid
sequenceDiagram
  participant Author
  participant Preview
  Author->>Preview: Open document
  Preview-->>Author: Show result
```

### Styled

```mermaid
---
config:
  sequence:
    mirrorActors: true
    showSequenceNumbers: true
---
sequenceDiagram
  participant Author
  participant Preview
  Author->>Preview: Open document
  Preview-->>Author: Show result
```

## Block diagram classes and styles {#style-block-classes}

The input has a reusable blue class; the output has a direct green style. The
empty middle column leaves space for the connector.

### Normal

```mermaid
block-beta
  columns 3
  Input["Input"] space Output["Output"]
  Input --> Output
```

### Styled

```mermaid
block-beta
  columns 3
  Input["Input"] space Output["Output"]
  Input --> Output
  classDef source fill:#dbeafe,stroke:#1e40af,color:#172554
  class Input source
  style Output fill:#dcfce7,stroke:#166534,color:#14532d
```

## Treemap classes {#style-treemap-classes}

The larger leaf requests an amber fill through shorthand class assignment. Leaf
areas still represent their numeric values.

### Normal

```mermaid
treemap-beta
  "Documentation"
    "Guide": 60
    "Reference": 40
```

### Styled

```mermaid
treemap-beta
  "Documentation"
    "Guide": 60:::highlight
    "Reference": 40
  classDef highlight fill:#fef3c7,stroke:#92400e,color:#451a03
```

## Quadrant chart point styles {#style-quadrant-points}

The quick task has a direct blue point style; the planned task receives a shared
green class. Both point sizes differ from the ordinary default.

### Normal

```mermaid
quadrantChart
  title Review priorities
  x-axis Low effort --> High effort
  y-axis Low impact --> High impact
  Quick fix: [0.2, 0.8]
  Planned work: [0.8, 0.7]
```

### Styled

```mermaid
quadrantChart
  title Review priorities
  x-axis Low effort --> High effort
  y-axis Low impact --> High impact
  Quick fix: [0.2, 0.8] color: #2563eb, radius: 18
  Planned work:::planned: [0.8, 0.7]
  classDef planned color: #16a34a, radius: 22, stroke-color: #14532d, stroke-width: 4px
```

## C4 element and relationship styles {#style-c4-elements-relations}

The system has an explicit blue fill; its relationship has a green line and
label. C4 uses named style update statements instead of flowchart classes.

### Normal

```mermaid
C4Context
  Person(author, "Author", "Writes documents")
  System(preview, "Preview", "Shows the result")
  Rel(author, preview, "Uses")
```

### Styled

```mermaid
C4Context
  Person(author, "Author", "Writes documents")
  System(preview, "Preview", "Shows the result")
  Rel(author, preview, "Uses")
  UpdateElementStyle(preview, $bgColor="#dbeafe", $fontColor="#172554", $borderColor="#1e40af")
  UpdateRelStyle(author, preview, $textColor="#166534", $lineColor="#166534")
```

## Flowchart node style {#style-flowchart-node}

The review node has a pale blue fill, dark border, and a thicker dashed outline.

### Normal

```mermaid
flowchart LR
  Draft[Draft] --> Review[Review] --> Publish[Publish]
```

### Styled

```mermaid
flowchart LR
  Draft[Draft] --> Review[Review] --> Publish[Publish]
  style Review fill:#dbeafe,stroke:#1e3a8a,stroke-width:3px,color:#172554,stroke-dasharray:5 3
```

## Flowchart classes {#style-flowchart-classes}

The default class colours ordinary nodes. A reusable class marks both successful
outcomes, using both explicit assignment and shorthand assignment.

### Normal

```mermaid
flowchart TB
  Request[Request] --> Valid{Valid?}
  Valid -->|yes| Accepted[Accepted]
  Valid -->|cached| Reused[Reused]
  Valid -->|no| Rejected[Rejected]
```

### Styled

```mermaid
flowchart TB
  Request[Request] --> Valid{Valid?}
  Valid -->|yes| Accepted[Accepted]:::success
  Valid -->|cached| Reused[Reused]
  Valid -->|no| Rejected[Rejected]
  classDef default fill:#f1f5f9,stroke:#475569,color:#0f172a
  classDef success fill:#dcfce7,stroke:#166534,color:#14532d,font-weight:bold
  class Reused success
```

## Flowchart link styles {#style-flowchart-links}

The first edge is thicker and blue; the other edge uses the default gray style.
Link indexes are zero-based and depend on declaration order.

### Normal

```mermaid
flowchart LR
  Queue[Queue] -->|accept| Worker[Worker]
  Worker -->|done| Result[Result]
```

### Styled

```mermaid
flowchart LR
  Queue[Queue] -->|accept| Worker[Worker]
  Worker -->|done| Result[Result]
  linkStyle default stroke:#64748b,stroke-width:2px
  linkStyle 0 stroke:#2563eb,stroke-width:4px,color:#1e40af
```

## Flowchart edge animation {#style-flowchart-edge-animation}

The named edge has a thick purple dashed stroke and requests slow animation in
the live renderer. Its stroke stays visibly different in static exports; this
sample does not expect motion in SVG images or print.

### Normal

```mermaid
flowchart LR
  Source[Source] transfer@--> Sink[Sink]
```

### Styled

```mermaid
flowchart LR
  Source[Source] transfer@--> Sink[Sink]
  transfer@{ animation: slow }
  classDef emphasized stroke:#7c3aed,stroke-width:3px,stroke-dasharray:5 3
  class transfer emphasized
```

## Markdown labels {#style-label-markdown}

The first node uses bold and italic Markdown; the second has a multiline Markdown
label. The backticks belong to Mermaid's label syntax inside this fence.

### Normal

```mermaid
flowchart LR
  Input["Read the source"] --> Output["Review<br/>the result"]
```

### Styled

```mermaid
flowchart LR
  Input["`**Read** the *source*`"] --> Output["`Review
the result`"]
```

## Inline tags in labels {#style-label-inline-tags}

Inspect the explicit line break, bold and italic words, and subscript/superscript.
The latter two need special attention in the SVG-text export variant.

### Normal

```mermaid
flowchart LR
  Water["Water<br/>H2O"] --> Area["Area<br/>m2"]
```

### Styled

```mermaid
flowchart LR
  Water["<b>Water</b><br/>H<sub>2</sub>O"] --> Area["<i>Area</i><br/>m<sup>2</sup>"]
```

## Dagre layout (trusted workspace) {#style-layout-dagre}

With author configuration enabled, the graph requests the classic Dagre layout.

### Normal

```mermaid
flowchart LR
  Source --> Parse
  Source --> Assets
  Parse --> Render
  Assets --> Render
  Render --> Preview
```

### Styled

```mermaid
---
config:
  layout: dagre
---
flowchart LR
  Source --> Parse
  Source --> Assets
  Parse --> Render
  Assets --> Render
  Render --> Preview
```

## ELK layout (trusted workspace) {#style-layout-elk}

With author configuration enabled, the graph requests ELK. The engine bundles its
layout implementation; no document-provided script is needed.

### Normal

```mermaid
flowchart LR
  Source --> Parse
  Source --> Assets
  Parse --> Render
  Assets --> Render
  Render --> Preview
```

### Styled

```mermaid
---
config:
  layout: elk
  elk:
    nodePlacementStrategy: NETWORK_SIMPLEX
---
flowchart LR
  Source --> Parse
  Source --> Assets
  Parse --> Render
  Assets --> Render
  Render --> Preview
```

## Edge curves (trusted workspace) {#style-layout-curves}

With author configuration enabled, Dagre and the step curve produce orthogonal
turns. The subgraph also tests its own direction and explicit local styling.

### Normal

```mermaid
flowchart TB
  subgraph Pipeline[Pipeline]
    direction LR
    Source --> Parse --> Render
  end
```

### Styled

```mermaid
---
config:
  layout: dagre
  flowchart:
    curve: stepAfter
---
flowchart TB
  subgraph Pipeline[Pipeline]
    direction LR
    Source --> Parse --> Render
  end
  style Pipeline fill:#f1f5f9,stroke:#475569,color:#0f172a
```

## Classic look (trusted workspace) {#style-look-classic}

With author configuration enabled, inspect the classic shapes and solid outlines.

### Normal

```mermaid
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

### Styled

```mermaid
---
config:
  look: classic
---
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

## Hand-drawn look (trusted workspace) {#style-look-hand-drawn}

With author configuration enabled, inspect the sketch-like outlines. A fixed seed
makes repeat rendering suitable for later image comparisons.

### Normal

```mermaid
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

### Styled

```mermaid
---
config:
  look: handDrawn
  handDrawnSeed: 7
---
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

## Neo look (trusted workspace) {#style-look-neo}

With author configuration enabled, compare Neo with an explicit classic reference
on the same graph. Neo is already this host's default, so an unconfigured baseline
would look identical. The engine removes look shadows for export consistency.

### Normal (classic look reference)

```mermaid
---
config:
  look: classic
---
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

### Styled

```mermaid
---
config:
  look: neo
---
flowchart LR
  Draft[Draft] --> Review{Review} --> Published[Published]
```

## Class diagram classes and styles {#style-class-local}

The service has a reusable blue class; its implementation has a direct green
style. Class members and inheritance remain visible through the custom fills.

### Normal

```mermaid
classDiagram
  class Store {
    <<interface>>
    +load(key) Record
  }
  class MemoryStore {
    +load(key) Record
  }
  Store <|.. MemoryStore
```

### Styled

```mermaid
classDiagram
  class Store {
    <<interface>>
    +load(key) Record
  }
  class MemoryStore {
    +load(key) Record
  }
  Store <|.. MemoryStore
  cssClass "Store" contract
  classDef contract fill:#dbeafe,stroke:#1e40af,color:#172554
  style MemoryStore fill:#dcfce7,stroke:#166534,color:#14532d
```

## State diagram classes {#style-state-classes}

The waiting state has a neutral fill and the completed state has a green fill.
Start and terminal markers retain their special shapes.

### Normal

```mermaid
stateDiagram-v2
  [*] --> Waiting
  Waiting --> Complete: saved
  Complete --> [*]
```

### Styled

```mermaid
stateDiagram-v2
  [*] --> Waiting
  Waiting --> Complete: saved
  Complete --> [*]
  classDef quiet fill:#f1f5f9,stroke:#475569,color:#0f172a
  classDef success fill:#dcfce7,stroke:#166534,color:#14532d
  class Waiting quiet
  class Complete success
```

## Entity relationship classes {#style-er-classes}

The book entity receives the reusable fill; the loan entity receives a direct
style. Attribute compartments and relationship cardinalities stay legible.

### Normal

```mermaid
erDiagram
  BOOK ||--o{ LOAN : has
  BOOK {
    string isbn PK
    string title
  }
  LOAN {
    int id PK
    date due
  }
```

### Styled

```mermaid
erDiagram
  BOOK ||--o{ LOAN : has
  BOOK {
    string isbn PK
    string title
  }
  LOAN {
    int id PK
    date due
  }
  classDef catalogue fill:#fef3c7,stroke:#92400e,color:#451a03
  class BOOK catalogue
  style LOAN fill:#dbeafe,stroke:#1e40af,color:#172554
```

## Requirement diagram classes {#style-requirement-classes}

The requirement has an amber class and the verifying element has a green direct
style, with the verification connector preserved.

### Normal

```mermaid
requirementDiagram
  requirement save_copy {
    id: R1
    text: A saved document has a recoverable copy.
    risk: medium
    verifymethod: test
  }
  element recovery_test {
    type: "test"
  }
  recovery_test - verifies -> save_copy
```

### Styled

```mermaid
requirementDiagram
  requirement save_copy {
    id: R1
    text: A saved document has a recoverable copy.
    risk: medium
    verifymethod: test
  }
  element recovery_test {
    type: "test"
  }
  recovery_test - verifies -> save_copy
  classDef important fill:#fef3c7,stroke:#92400e,color:#451a03
  class save_copy important
  style recovery_test fill:#dcfce7,stroke:#166534,color:#14532d
```
