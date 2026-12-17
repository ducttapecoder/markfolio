# Mermaid diagram types

Every drawing family in the pinned Mermaid bundle has a case below, including
all five C4 views, the four railroad notations and explicit legacy declarations.
Each case's heading anchor (`{#…}`) is its stable case ID.

Agentflow, Cynefin, event modeling, Ishikawa, railroad, swimlanes, tree views,
use cases, Venn and Wardley diagrams are registered by Mermaid but currently
classified as `unknown` by this engine, without family-specific sizing metadata.
Event modeling's static PNG fallback is documented in its case.

## Agent flow: tasks, tools and flow {#agentflow-tasks-tools-and-flow}

Expect a flow container containing input, task, tool, and decision shapes linked in execution order. This case uses the pinned version's `agentflow-beta` declaration.

```mermaid
agentflow-beta TB
  flow documentation["Documentation assistant"]
    request["Read request"]@{ shape: input }
    plan["Plan examples"]@{ shape: task }
    validate["Validate syntax"]@{ shape: tool }
    ready["Ready for review"]@{ shape: decision }
    request --> plan --> validate --> ready
  end
```

## Architecture: groups, built-in icons and ports {#architecture-groups-built-in-icons-and-ports}

Expect a cloud group with application/storage services, an external internet service, and directed connections attached to explicit service sides. Only Mermaid's built-in icons are used.

```mermaid
architecture-beta
  group portal(cloud)[Portal]
  service app(server)[Application] in portal
  service data(database)[Documents] in portal
  service readers(internet)[Readers]
  readers:R --> L:app
  app:R --> L:data
```

## Block diagram: columns, spans and links {#block-columns-spans-and-links}

Expect a three-column grid with a two-column spanning block and directed connections.

```mermaid
block-beta
  columns 3
  source["Source"] parser["Parser"] output["Output"]
  policy["Host policy"]:2 assets["Assets"]
  source --> parser
  parser --> output
```

## C4 component view: parser and writer {#c4-component-parser-and-writer}

Expect a container boundary containing parser and writer components with their technology labels.

```mermaid
C4Component
  title Rendering application components
  Container_Boundary(app, "Rendering application") {
    Component(parser, "Parser", "TypeScript", "Builds a semantic tree")
    Component(writer, "HTML writer", "TypeScript", "Composes sanitized output")
  }
  ContainerDb(store, "Source store", "SQL")
  Rel(parser, writer, "Provides tree")
  Rel(parser, store, "Loads source")
```

## C4 container view: boundary and database {#c4-container-boundary-and-database}

Expect a system boundary containing an application and database, connected to an external author.

```mermaid
C4Container
  title Documentation portal containers
  Person(author, "Author")
  System_Boundary(portal, "Documentation portal") {
    Container(web, "Web application", "TypeScript", "Edits and previews guides")
    ContainerDb(store, "Document store", "SQL", "Stores source revisions")
  }
  Rel(author, web, "Uses", "HTTPS")
  Rel(web, store, "Reads and writes", "SQL")
```

## C4 context view: people and systems {#c4-context-people-and-systems}

Expect a person, an internal system, an external system, and labeled relationships.

```mermaid
C4Context
  title Documentation system context
  Person(author, "Author", "Writes documentation")
  System(portal, "Documentation portal", "Publishes guides")
  System_Ext(identity, "Identity provider", "Authenticates authors")
  Rel(author, portal, "Writes guides")
  Rel(portal, identity, "Authenticates with")
```

## C4 deployment view: nested nodes {#c4-deployment-nested-nodes}

Expect nested deployment nodes with an application and a database inside their respective hosts.

```mermaid
C4Deployment
  title Documentation deployment
  Deployment_Node(server, "Server", "Linux") {
    Deployment_Node(runtime, "Application runtime", "Node.js") {
      Container(portal, "Portal", "TypeScript", "Serves published guides")
    }
    Deployment_Node(storage, "Storage host", "Linux") {
      ContainerDb(database, "Documents", "SQL")
    }
  }
  Rel(portal, database, "Reads", "SQL")
```

## C4 dynamic view: request sequence {#c4-dynamic-request-sequence}

Expect numbered relationships describing one request, with explicit sequence numbers supplied by `RelIndex`.

```mermaid
C4Dynamic
  title Preview request
  Person(author, "Author")
  Container(editor, "Editor", "TypeScript")
  Container(renderer, "Renderer", "TypeScript")
  RelIndex(1, author, editor, "Requests preview")
  RelIndex(2, editor, renderer, "Renders source")
  RelIndex(3, renderer, editor, "Returns HTML")
```

## Class diagram: members, inheritance and cardinality {#class-members-inheritance-and-cardinality}

Expect a base class, a subclass, an interface stereotype, members with visibility, and a one-to-many association.

```mermaid
classDiagram
  accTitle: Document rendering classes
  accDescr: A renderer implements a writer interface and writes the sections of a document.
  class Writer {
    <<interface>>
    +write(source) string
  }
  class Renderer {
    -string theme
    +write(source) string
  }
  class HtmlRenderer
  class Document {
    +string title
  }
  class Section {
    +string heading
  }
  Writer <|.. Renderer
  Renderer <|-- HtmlRenderer
  Renderer --> Document : renders
  Document "1" *-- "1..*" Section : contains
```

## Cynefin: domains and transitions {#cynefin-domains-and-transitions}

Expect four fixed domains and a central confusion region containing short items, plus a labeled transition between domains.

```mermaid
cynefin-beta
  title Documentation decisions
  complex
    "Discover audience needs"
  complicated
    "Review renderer design"
  clear
    "Correct spelling"
  chaotic
    "Restore missing guide"
  confusion
    "Unknown failure"
  complex --> complicated : "Pattern understood"
```

## Entity relationships: keys, cardinality and identifying relations {#er-keys-cardinality-and-identifying-relations}

Expect entity attribute tables, primary/foreign key markers, identifying and non-identifying relations, and cardinality symbols.

```mermaid
erDiagram
  accTitle: Document ownership schema
  accDescr: Authors own documents and documents contain sections.
  AUTHOR ||..o{ DOCUMENT : owns
  DOCUMENT ||--|{ SECTION : contains
  AUTHOR {
    string id PK
    string name
  }
  DOCUMENT {
    string id PK
    string author_id FK
    string title
  }
  SECTION {
    string document_id PK, FK
    int ordinal PK
    string heading
  }
```

## Event modeling: command and event {#event-modeling-command-and-event}

Expect a timeline of a user interface, a command carrying example data, and the resulting event.
Static export currently embeds a PNG with `MD-RENDER-EXPORT-FALLBACK`: this
renderer emits HTML in `foreignObject`, which the export SVG profile refuses.
The image fallback preserves the drawing.

```mermaid
eventmodeling
  tf 01 ui GuideEditor
  tf 02 cmd PublishGuide { title: string }
  tf 03 evt GuidePublished { title: string }
```

## Flowchart: decisions and subgraphs {#flowchart-decisions-and-subgraphs}

Expect a left-to-right publishing workflow with a decision, two branches, a database, and grouped processing steps.

```mermaid
flowchart LR
  accTitle: Document publishing workflow
  accDescr: An author submits a draft that is reviewed and either published or returned for revision.
  author([Author]) --> draft[Draft]
  subgraph review[Review]
    draft --> accepted{Approved?}
    accepted -->|yes| publish[[Publish]]
    accepted -->|no| revise[Revise]
    revise -.-> draft
  end
  publish --> store[(Archive)]
```

## Flowchart: the graph alias and shapes {#flowchart-graph-alias-and-shapes}

Expect the legacy `graph` declaration to render with top-to-bottom edges and distinct node shapes.

```mermaid
graph TD
  input[/Input/] --> process(Process)
  process --> choice{Valid?}
  choice -->|yes| output[\Output\]
  choice -->|no| retry((Retry))
  output ==> finish([End])
```

## Flowchart: explicit ELK declaration {#flowchart-explicit-elk-declaration}

Expect a branching graph laid out through the bundled ELK detector. This declaration does not need author frontmatter configuration.

```mermaid
flowchart-elk LR
  request[Request] --> parse[Parse]
  request --> cache[Cache]
  parse --> preview[Preview]
  cache --> preview
```

## Gantt chart: dates, dependencies and a milestone {#gantt-dates-dependencies-and-milestone}

Expect two sections, completed/active/critical task styles, a dependency, and a milestone on fixed dates. Export removes the reader-dependent today marker.

```mermaid
gantt
  title Guide publication schedule
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  excludes weekends
  section Preparation
    Outline       :done, outline, 2026-11-02, 2d
    Draft         :active, draft, after outline, 4d
  section Release
    Review        :crit, review, after draft, 3d
    Publication   :milestone, release, after review, 0d
```

## Git graph: branches, merges and tags {#git-graph-branches-merges-and-tags}

Expect branches, labeled commits, a highlighted commit, a merge, and a release tag, under strict and sandbox security alike.

```mermaid
gitGraph
  commit id: "initial"
  branch docs
  checkout docs
  commit id: "outline"
  commit id: "examples" type: HIGHLIGHT
  checkout main
  commit id: "maintenance"
  merge docs tag: "guide-v1"
  commit id: "published"
```

## Ishikawa: problem and nested causes {#ishikawa-problem-and-nested-causes}

Expect a fishbone with the problem at its head and causes grouped under process, content, and tooling.

```mermaid
ishikawa-beta
  Missing diagram labels
  Process
    No visual review
    Incomplete fixtures
  Content
    Long labels
    Unescaped characters
  Tooling
    Export
      Missing fonts
      Unsupported markup
```

## User journey: sections, scores and actors {#journey-sections-scores-and-actors}

Expect two sections, task scores from one to five, and actor markers for the author and reviewer.

```mermaid
journey
  title Publishing a guide
  section Authoring
    Outline topics: 5: Author
    Write examples: 4: Author
  section Review
    Check references: 3: Author, Reviewer
    Resolve feedback: 1: Author
    Approve guide: 5: Reviewer
```

## Kanban: columns and cards {#kanban-columns-and-cards}

Expect three columns with two cards waiting, one in progress, and one complete.

```mermaid
kanban
  backlog[Backlog]
    outline[Outline guide]
    examples[Collect examples]
  writing[Writing]
    draft[Draft introduction]
  complete[Complete]
    audience[Define audience]
```

## Mind map: hierarchy and node shapes {#mindmap-hierarchy-and-node-shapes}

Expect a circular root with three branches and nested children using default, rectangular, and rounded shapes.

```mermaid
mindmap
  root((Documentation))
    Guides
      Installation
      Tutorials
    reference[Reference]
      Syntax
      Configuration
    process(Process)
      Review
      Publish
```

## Packet: bit fields and row wrapping {#packet-bit-fields-and-row-wrapping}

Expect bit offsets, two short header fields, and fields crossing subsequent rows.

```mermaid
packet-beta
  0-3: "Version"
  4-7: "Flags"
  8-15: "Length"
  16-31: "Message identifier"
  32-63: "Payload checksum"
```

## Pie chart: values and legend {#pie-values-and-legend}

Expect three sectors, a title, and a legend showing the authored values.

```mermaid
pie showData title Documentation effort
  "Examples" : 45
  "Reference" : 35
  "Tutorials" : 20
```

## Quadrant chart: axes, labels and points {#quadrant-axes-labels-and-points}

Expect named axes and quadrants with one point in each quadrant.

```mermaid
quadrantChart
  title Documentation priorities
  x-axis Low effort --> High effort
  y-axis Low impact --> High impact
  quadrant-1 Schedule
  quadrant-2 Start now
  quadrant-3 Opportunistic
  quadrant-4 Reconsider
  Examples: [0.25, 0.8]
  Migration guide: [0.75, 0.85]
  Typo fixes: [0.15, 0.2]
  Old screenshots: [0.8, 0.25]
```

## Radar chart: labeled axes and comparison {#radar-labeled-axes-and-comparison}

Expect four labeled axes, two labeled series, a legend, and a maximum score of five.

```mermaid
radar-beta
  title Guide quality review
  axis clarity["Clarity"], coverage["Coverage"], examples["Examples"], accuracy["Accuracy"]
  curve draft["Draft"]{3, 4, 2, 5}
  curve reviewed["Reviewed"]{5, 4, 5, 5}
  max 5
```

## Railroad (ABNF): alternation and prefix repetition {#railroad-abnf-alternation-and-prefix-repetition}

Expect ABNF alternation and prefix repetition to produce grammar tracks and a repetition loop.

```mermaid
railroad-abnf-beta
  title Guide identifier grammar
  identifier = 1*( letter / digit ) ;
  letter = "a" / "b" / "c" ;
  digit = "0" / "1" / "2" ;
```

## Railroad (EBNF): option and repetition {#railroad-ebnf-option-and-repetition}

Expect named grammar rules with an optional prefix, a choice, and one-or-more repetition.

```mermaid
railroad-ebnf-beta
  title Guide name grammar
  filename = "guide" "-"? letter+ ".md" ;
  letter = "a" | "b" | "c" ;
```

## Railroad (PEG): ordered choice and repetition {#railroad-peg-ordered-choice-and-repetition}

Expect PEG ordered choice, rule references, and suffix repetition to produce grammar tracks.

```mermaid
railroad-peg-beta
  title Guide command parser
  Command <- Action "guide.md" ;
  Action <- "preview" / "publish" ;
  Spaces <- " "* ;
```

## Railroad primitives: sequence and choice {#railroad-primitives-sequence-and-choice}

Expect a grammar rule with an optional prefix, a choice of literal terminals, and a rule reference, drawn as tracks.

```mermaid
railroad-beta
  title Guide command grammar
  command = sequence(optional(terminal("preview")), choice(terminal("html"), terminal("pdf")), nonterminal("filename")) ;
  filename = terminal("guide.md") ;
```

## Requirement diagram: types, verification and relations {#requirement-types-verification-and-relations}

Expect requirement metadata, a functional requirement, an implementing element, and labeled containment/satisfaction relations.

```mermaid
requirementDiagram
  requirement readable_output {
    id: "DOC-1"
    text: Output preserves reading order.
    risk: medium
    verifymethod: test
  }
  functionalRequirement label_visibility {
    id: "DOC-2"
    text: Diagram labels remain visible.
    risk: high
    verifymethod: inspection
  }
  element preview {
    type: software
  }
  readable_output - contains -> label_visibility
  preview - satisfies -> label_visibility
```

## Sankey: weighted flow {#sankey-weighted-flow}

Expect weighted flows split from authoring into two document outputs and then their readers. The CSV header is required by this sample syntax.

```mermaid
sankey-beta

Source,Target,Value
Authoring,Web guide,60
Authoring,Printable guide,40
Web guide,Online readers,60
Printable guide,Offline readers,40
```

## Sequence diagram: activation, loop and alternative {#sequence-activation-loop-and-alternative}

Expect named participants, numbered messages, an activation bar, a loop, a note, and success/failure branches.

```mermaid
sequenceDiagram
  accTitle: Preview request exchange
  accDescr: The editor requests rendering and receives either a preview or an error.
  autonumber
  actor A as Author
  participant E as Editor
  participant R as Renderer
  A->>E: Open document
  E->>+R: Render source
  Note over E,R: Preserve source positions
  loop each block
    R->>R: Compose output
  end
  alt valid source
    R-->>E: Preview
  else invalid source
    R--xE: Diagnostic
  end
  deactivate R
  E-->>A: Show result
```

## State diagram: composite state and choice {#state-composite-and-choice}

Expect start/end markers, a nested rendering state, a choice pseudostate, and labeled recovery transitions.

```mermaid
stateDiagram-v2
  accTitle: Export lifecycle
  accDescr: An export parses and draws, then succeeds or returns to idle after a failure.
  [*] --> Idle
  Idle --> Rendering : export
  state Rendering {
    [*] --> Parse
    Parse --> Draw
    Draw --> [*]
  }
  state result <<choice>>
  Rendering --> result
  result --> Complete : valid
  result --> Failed : error
  Failed --> Idle : retry
  Complete --> [*]
```

## State diagram: legacy declaration {#state-legacy-declaration}

Expect the older `stateDiagram` declaration to remain usable for simple transitions.

```mermaid
stateDiagram
  [*] --> Draft
  Draft --> Reviewed
  Reviewed --> [*]
```

## Swimlanes: responsibility and handoffs {#swimlane-responsibility-and-handoffs}

Expect two responsibility lanes containing work steps, with arrows crossing between the author and reviewer.

```mermaid
swimlane-beta LR
  subgraph author[Author]
    draft[Write draft]
    revise[Apply feedback]
  end
  subgraph reviewer[Reviewer]
    inspect[Inspect examples]
    approve[Approve guide]
  end
  draft --> inspect --> revise --> approve
```

## Timeline: sections and multiple events {#timeline-sections-and-multiple-events}

Expect chronological periods grouped into two sections, with two events attached to the first period.

```mermaid
timeline
  title Guide delivery
  section Preparation
    Week 1 : Outline : Collect examples
    Week 2 : Draft chapters
  section Release
    Week 3 : Review
    Week 4 : Publish : Announce
```

## Tree view: directory hierarchy {#tree-view-directory-hierarchy}

Expect a directory-like hierarchy with nested files and a visibly highlighted entry. No icon packs are required.

```mermaid
treeView-beta
  guides/
    tutorials/
      introduction.md
      publishing.md :::highlight
    reference/
      syntax.md
    README.md
```

## Treemap: hierarchy and proportional areas {#treemap-hierarchy-and-proportional-areas}

Expect nested category rectangles and leaf areas proportional to their numeric values.

```mermaid
treemap-beta
"Documentation"
  "Learning"
    "Tutorials": 30
    "Examples": 20
  "Reference"
    "Syntax": 35
    "Configuration": 15
```

## Use case: actor and system boundary {#usecase-actor-and-system-boundary}

Expect an actor outside a system boundary, with two use cases inside and associations connecting them.

```mermaid
usecase-beta
  direction LR
  actor Author("Author")
  systemBoundary "Documentation portal"
    Write("Write guide")
    Preview("Preview guide")
  end
  Author --> Write
  Author --> Preview
```

## Venn: sets and intersection {#venn-sets-and-intersection}

Expect two labeled overlapping sets and a label identifying their intersection.

```mermaid
venn-beta
  title Documentation audience
  set Authors
  set Readers
  union Authors,Readers["Contributors"]
```

## Wardley map: value chain and evolution {#wardley-value-chain-and-evolution}

Expect a user-facing anchor above a component value chain and an evolution arrow for the renderer.

```mermaid
wardley-beta
  title Documentation value chain
  anchor Reader [0.95, 0.60]
  component Published guide [0.80, 0.65]
  component Renderer [0.55, 0.40]
  component Hosting [0.15, 0.90]
  Reader -> Published guide
  Published guide -> Renderer
  Renderer -> Hosting
  evolve Renderer 0.75
```

## XY chart: bars and line {#xychart-bars-and-line}

Expect categorical horizontal labels, a fixed numeric vertical axis, bars, and a line sharing the same data range.

```mermaid
xychart-beta
  title "Published pages per week"
  x-axis [W1, W2, W3, W4]
  y-axis "Pages" 0 --> 40
  bar [8, 18, 25, 36]
  line [10, 20, 30, 35]
```
