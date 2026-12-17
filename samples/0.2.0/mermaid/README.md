# Explore diagrams

Start with [a flowchart](diagrams.md#flowchart-decisions-and-subgraphs),
[a sequence diagram](diagrams.md#sequence-activation-loop-and-alternative)
or [a pie chart](diagrams.md#pie-values-and-legend).
Open the whole source document in MarkFolio; copy one complete example when you
want a smaller document.

Browse [diagram types](diagrams.md), [styling](styling.md) and
[Markdown integration](markdown-integration.md). Each example's heading anchor
is a stable ID you can link to, and the text under its heading says what to
inspect. Every drawing family in the bundled Mermaid has an example, including
all five C4 views and four railroad notations.

## What to expect

A `mermaid` fence becomes an interactive diagram in a live preview. The Quarto
`{mermaid}` fence form is recognized too. Size options belong to the diagram
fence; use the [size example](markdown-integration.md#syntax-attributes-size)
before trying to style the surrounding page.

In the live diagram toolbar, try **Focus view** (including keyboard pan and
zoom), **Copy source**, **Download SVG** and **Save PNG**. These actions work
on the rendered diagram rather than changing its Markdown.

Fence options `scale`, `text-scale`, `width` and `height` also control static
exports. Deck profiles supply defaults through `slides.diagrams.scale` and
`slides.diagrams.textScale` (under `export` in frontmatter); fence options
override those defaults. Scaling still respects the space available on a slide.

The host supplies themes and permissions. Diagram-local `style` and `classDef`
syntax always applies. Mermaid frontmatter configuration and init directives
need a host that permits author configuration: VS Code permits it in a trusted
workspace, and the styling examples that need it say "(trusted workspace)" in
their titles. A host that doesn't permit it ignores that configuration with
`MD-SECURITY-MERMAID-CONFIG-IGNORED`; document metadata cannot enable it, and
no document can override locked security or theme keys.

Each styling example pairs the same diagram content: its first drawing is the
normal or named reference drawing, its second is styled, and the two must
visibly differ. The Neo example names a classic reference because Neo is
already the host default; the init directive uses Dagre for both drawings
because ELK ignores `rankSpacing`. Animated-edge styling also has a distinct
static stroke. The [accessibility example](markdown-integration.md#style-label-accessibility)
adds a title and description without changing the drawing.

Ten diagram families (agent flow, Cynefin, event modeling, Ishikawa, railroad,
swimlanes, tree views, use cases, Venn and Wardley) render through the bundled
Mermaid but lack this engine's family-specific names and sizing recipes.
[Event modeling](diagrams.md#event-modeling-command-and-event) exports as PNG
because its HTML labels cannot pass the static SVG profile.

## Fallbacks and policy cases

Deliberately invalid syntax, unavailable diagram engines, blocked resource
requests and host-owned theme requests are in
[Mermaid fallbacks](../diagnostics/mermaid-fallbacks.md), with the diagnostics
examples. They demonstrate diagnostics, not recommended starter content; their
URLs are blocked test inputs, not network dependencies. Some valid diagrams
need a PNG fallback instead of SVG, and a host without a layout backend can
show readable source. Check an example's explanation before treating a fallback
as a failure.

Live preview, static export and printed layout have different requirements.
The [math and diagrams guide](../guide/math-and-diagrams.md) and
[export guide](../guide/export.md) describe those boundaries.

## Every example

[Diagram types](diagrams.md):

- [Agent flow: tasks, tools and flow](diagrams.md#agentflow-tasks-tools-and-flow)
- [Architecture: groups, built-in icons and ports](diagrams.md#architecture-groups-built-in-icons-and-ports)
- [Block diagram: columns, spans and links](diagrams.md#block-columns-spans-and-links)
- [C4 component view: parser and writer](diagrams.md#c4-component-parser-and-writer)
- [C4 container view: boundary and database](diagrams.md#c4-container-boundary-and-database)
- [C4 context view: people and systems](diagrams.md#c4-context-people-and-systems)
- [C4 deployment view: nested nodes](diagrams.md#c4-deployment-nested-nodes)
- [C4 dynamic view: request sequence](diagrams.md#c4-dynamic-request-sequence)
- [Class diagram: members, inheritance and cardinality](diagrams.md#class-members-inheritance-and-cardinality)
- [Cynefin: domains and transitions](diagrams.md#cynefin-domains-and-transitions)
- [Entity relationships: keys, cardinality and identifying relations](diagrams.md#er-keys-cardinality-and-identifying-relations)
- [Event modeling: command and event](diagrams.md#event-modeling-command-and-event)
- [Flowchart: decisions and subgraphs](diagrams.md#flowchart-decisions-and-subgraphs)
- [Flowchart: the graph alias and shapes](diagrams.md#flowchart-graph-alias-and-shapes)
- [Flowchart: explicit ELK declaration](diagrams.md#flowchart-explicit-elk-declaration)
- [Gantt chart: dates, dependencies and a milestone](diagrams.md#gantt-dates-dependencies-and-milestone)
- [Git graph: branches, merges and tags](diagrams.md#git-graph-branches-merges-and-tags)
- [Ishikawa: problem and nested causes](diagrams.md#ishikawa-problem-and-nested-causes)
- [User journey: sections, scores and actors](diagrams.md#journey-sections-scores-and-actors)
- [Kanban: columns and cards](diagrams.md#kanban-columns-and-cards)
- [Mind map: hierarchy and node shapes](diagrams.md#mindmap-hierarchy-and-node-shapes)
- [Packet: bit fields and row wrapping](diagrams.md#packet-bit-fields-and-row-wrapping)
- [Pie chart: values and legend](diagrams.md#pie-values-and-legend)
- [Quadrant chart: axes, labels and points](diagrams.md#quadrant-axes-labels-and-points)
- [Radar chart: labeled axes and comparison](diagrams.md#radar-labeled-axes-and-comparison)
- [Railroad (ABNF): alternation and prefix repetition](diagrams.md#railroad-abnf-alternation-and-prefix-repetition)
- [Railroad (EBNF): option and repetition](diagrams.md#railroad-ebnf-option-and-repetition)
- [Railroad (PEG): ordered choice and repetition](diagrams.md#railroad-peg-ordered-choice-and-repetition)
- [Railroad primitives: sequence and choice](diagrams.md#railroad-primitives-sequence-and-choice)
- [Requirement diagram: types, verification and relations](diagrams.md#requirement-types-verification-and-relations)
- [Sankey: weighted flow](diagrams.md#sankey-weighted-flow)
- [Sequence diagram: activation, loop and alternative](diagrams.md#sequence-activation-loop-and-alternative)
- [State diagram: composite state and choice](diagrams.md#state-composite-and-choice)
- [State diagram: legacy declaration](diagrams.md#state-legacy-declaration)
- [Swimlanes: responsibility and handoffs](diagrams.md#swimlane-responsibility-and-handoffs)
- [Timeline: sections and multiple events](diagrams.md#timeline-sections-and-multiple-events)
- [Tree view: directory hierarchy](diagrams.md#tree-view-directory-hierarchy)
- [Treemap: hierarchy and proportional areas](diagrams.md#treemap-hierarchy-and-proportional-areas)
- [Use case: actor and system boundary](diagrams.md#usecase-actor-and-system-boundary)
- [Venn: sets and intersection](diagrams.md#venn-sets-and-intersection)
- [Wardley map: value chain and evolution](diagrams.md#wardley-value-chain-and-evolution)
- [XY chart: bars and line](diagrams.md#xychart-bars-and-line)

[Styling](styling.md):

- [Pie chart palette (trusted workspace)](styling.md#style-chart-pie-palette)
- [XY chart palette (trusted workspace)](styling.md#style-chart-xy-palette)
- [Sequence diagram colours (trusted workspace)](styling.md#style-chart-sequence-colours)
- [Theme variables palette (trusted workspace)](styling.md#style-config-palette)
- [Label font size (trusted workspace)](styling.md#style-config-font-size)
- [Init directive rank spacing (trusted workspace)](styling.md#style-config-init-directive)
- [Sequence diagram configuration (trusted workspace)](styling.md#style-config-sequence)
- [Block diagram classes and styles](styling.md#style-block-classes)
- [Treemap classes](styling.md#style-treemap-classes)
- [Quadrant chart point styles](styling.md#style-quadrant-points)
- [C4 element and relationship styles](styling.md#style-c4-elements-relations)
- [Flowchart node style](styling.md#style-flowchart-node)
- [Flowchart classes](styling.md#style-flowchart-classes)
- [Flowchart link styles](styling.md#style-flowchart-links)
- [Flowchart edge animation](styling.md#style-flowchart-edge-animation)
- [Markdown labels](styling.md#style-label-markdown)
- [Inline tags in labels](styling.md#style-label-inline-tags)
- [Dagre layout (trusted workspace)](styling.md#style-layout-dagre)
- [ELK layout (trusted workspace)](styling.md#style-layout-elk)
- [Edge curves (trusted workspace)](styling.md#style-layout-curves)
- [Classic look (trusted workspace)](styling.md#style-look-classic)
- [Hand-drawn look (trusted workspace)](styling.md#style-look-hand-drawn)
- [Neo look (trusted workspace)](styling.md#style-look-neo)
- [Class diagram classes and styles](styling.md#style-class-local)
- [State diagram classes](styling.md#style-state-classes)
- [Entity relationship classes](styling.md#style-er-classes)
- [Requirement diagram classes](styling.md#style-requirement-classes)

[Markdown integration](markdown-integration.md):

- [Diagram width, scale and text size](markdown-integration.md#syntax-attributes-size)
- [Diagram height](markdown-integration.md#syntax-attributes-height)
- [A diagram inside a blockquote](markdown-integration.md#syntax-container-blockquote)
- [A diagram inside a list item](markdown-integration.md#syntax-container-list)
- [A backtick fence](markdown-integration.md#syntax-fence-backticks)
- [A tilde fence](markdown-integration.md#syntax-fence-tildes)
- [A Quarto attribute fence](markdown-integration.md#syntax-fence-quarto)
- [A `.mermaid` class stays code](markdown-integration.md#syntax-literal-class-info)
- [A quoted Mermaid example stays code](markdown-integration.md#syntax-literal-outer-fence)
- [Accessible title and description](markdown-integration.md#style-label-accessibility)

[Mermaid fallbacks](../diagnostics/mermaid-fallbacks.md), deliberate diagnostics:

- [Mermaid version utility](../diagnostics/mermaid-fallbacks.md#special-info)
- [Invalid syntax](../diagnostics/mermaid-fallbacks.md#special-invalid-syntax)
- [Unknown diagram type](../diagnostics/mermaid-fallbacks.md#special-unknown-type)
- [ZenUML, not bundled](../diagnostics/mermaid-fallbacks.md#special-zenuml-unbundled)
- [A style's remote resource refused](../diagnostics/mermaid-fallbacks.md#special-resource-style-refused)
- [A remote image blocked](../diagnostics/mermaid-fallbacks.md#special-image-blocked)
- [Neutral theme request](../diagnostics/mermaid-fallbacks.md#style-theme-neutral-request)
- [Base theme request](../diagnostics/mermaid-fallbacks.md#style-theme-base-request)
- [Theme CSS request](../diagnostics/mermaid-fallbacks.md#style-theme-css-request)
- [Font family and dark mode request](../diagnostics/mermaid-fallbacks.md#style-theme-font-family-request)
- [Neo theme request](../diagnostics/mermaid-fallbacks.md#style-theme-neo-request)
- [Neo dark theme request](../diagnostics/mermaid-fallbacks.md#style-theme-neo-dark-request)
- [Redux theme request](../diagnostics/mermaid-fallbacks.md#style-theme-redux-request)
- [Redux dark theme request](../diagnostics/mermaid-fallbacks.md#style-theme-redux-dark-request)
- [Redux colour theme request](../diagnostics/mermaid-fallbacks.md#style-theme-redux-color-request)
- [Redux dark colour theme request](../diagnostics/mermaid-fallbacks.md#style-theme-redux-dark-color-request)
- [Default theme request](../diagnostics/mermaid-fallbacks.md#style-theme-default-request)
- [Dark theme request](../diagnostics/mermaid-fallbacks.md#style-theme-dark-request)
- [Forest theme request](../diagnostics/mermaid-fallbacks.md#style-theme-forest-request)
