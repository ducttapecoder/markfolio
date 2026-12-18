# MarkFolio guide and samples

Start with a complete document, then open the example for the feature you need.
The guide chapters ([choose one below](#choose-a-walkthrough)) walk through each
task and link to the Markdown source of every example, so you can inspect it,
preview it and copy the part you want. These are ordinary Markdown files. No
sample can change the security permissions chosen by your host.

## Get the guide and samples

- **Read them.** Run **MarkFolio: Open Guide** from the Command Palette: this
  front page opens in a guide panel, and its links open the other pages in the
  same panel. The copy installed with the extension is read-only: MarkFolio
  does not edit it, tick its tasks, run its figure tasks or export it, and
  **MarkFolio: Show Source** opens a page's Markdown read-only.
- **Try the exercises.** Run **MarkFolio: Copy Samples to Folder…** and choose
  a folder. MarkFolio copies the whole set, hidden files included, into a new
  `markfolio-samples-<version>` folder there (it never replaces a folder that
  exists) and offers **Open Folder**. Edit, export and create notes in that
  copy, and delete it when you are done to undo everything.
- **Open the right folder.** Most exercises work with the copy itself open as
  the folder. Three need one of its folders open instead, since their
  settings, tasks and links expect it as the root:

| Exercise | Open as the VS Code folder |
| --- | --- |
| First preview, Markdown, math, diagrams, charts, compatibility | The copy, `markfolio-samples-<version>` |
| [Linked notes and views](guide/workspace.md) | The copy's `workspace` folder |
| [Figures from plotting tools](figures/README.md) | The copy's `figures` folder |
| [Exports and profiles](guide/export.md) | The copy's `export` folder |

The guide reads with your window's settings: the flavor, compatibility target
and theme you chose (`markfolio.preview.flavor`,
`markfolio.compatibility.target`, `markfolio.compatibility.mode`,
`markfolio.preview.theme`) apply to these pages as to your own documents, so a
target you selected earlier can list Problems here that a fresh window does
not.

The same guide and samples are also online, as a website and one archive, in
the public companion repository linked from the extension's listing. The
website and the repository's `main` show the latest release; each release's
own copy stays under its tag, such as `v0.2.2`. No account or network service is needed to read
these local sources; PDF and deck export need a compatible local browser.

## Open your first preview

1. Run **MarkFolio: Copy Samples to Folder…**, open the copy, and open
   [getting-started.md](getting-started.md) there. (Open Guide shows the
   same page read-only.)
2. Run **MarkFolio: Open Preview to the Side** from the Command Palette.
   (**MarkFolio: Open Preview** opens it as a tab in the current editor group
   instead.)
3. Keep your current settings for the first look. MarkFolio reads with its
   Universal flavor by default. If the folder you opened sets a compatibility
   target, Problems lists where that target differs; the preview itself is
   unchanged.
4. Edit a heading, then watch the preview update. In the preview, tick the one
   unchecked task, **Review the estimate**: its source line becomes
   `- [x] Review the estimate`. Undo in the editor reverses the edit.
5. Open the **Markdown Outline** view in the Explorer and click
   **From idea to delivery**: the editor and the preview move to that heading.
6. Click into the preview, then run **MarkFolio: Toggle Preview Lock**: the
   palette offers it only while the preview has focus, and the lock icon in
   the preview's title bar does the same. Click back into the editor and open
   another Markdown file there, such as
   [everyday Markdown](markdown/basics.md), so that it opens in the editor's
   group rather than over the preview. The locked preview keeps the starter;
   toggle the lock again from the preview and it follows the file you are
   editing.

Use `Ctrl+Shift+V` in Markdown text to open MarkFolio, then the same key in
the preview to return to its source with your selection retained. With the
preview focused, `Ctrl+K M` cycles Screen, Document and Deck; in an editor,
that chord keeps VS Code's language-mode picker. Use `Cmd` on macOS.

**Settings you change stay changed.** Undo reverses edits to the text, not
settings. To restore one, open Settings, find it on the tab where you changed
it (User or Workspace) and choose **Reset Setting** from its gear.
**MarkFolio: Select Compatibility Target** writes three settings,
`markfolio.compatibility.target`, `markfolio.compatibility.mode` and
`markfolio.preview.flavor`, into the open folder's `.vscode/settings.json`, or
into your user settings when no folder is open. To restore them, choose the
earlier entry in the picker again, or remove those settings. Working on the
copy keeps the originals as they are; delete it when you are done.

The starter combines text, a table, tasks, a callout, math and a diagram. Copy
whole documents when they contain frontmatter, footnotes or math definitions;
those parts can affect later content.

## Read and navigate

Open the copy's [getting-started.md](getting-started.md) beside its preview.
The switches below are on by default; turn one off in Settings to compare,
then use **Reset Setting** to restore it.

- **Back to the source.** With the preview focused, run **MarkFolio: Show
  Source** (or press `Ctrl+Shift+V`): the previewed document's editor comes to
  the front. Run **MarkFolio: Open Preview to the Side** to return.
- **Scroll together.** Scroll the editor and the preview follows
  (`markfolio.preview.scrollPreviewWithEditor`); scroll the preview and the
  editor follows (`markfolio.preview.scrollEditorWithPreview`). With either
  off, that side stays where you leave it.
- **Double-click to edit.** Double-click the table in the preview: its source
  is selected in the editor, which takes the focus
  (`markfolio.preview.doubleClickToSwitchToEditor`). With the setting off, a
  double click only selects text in the preview.
- **Outline follows the cursor.** With the **Markdown Outline** view open,
  move the cursor into another section: the view selects that heading
  (`markfolio.outline.followCursor`). With the setting off, the view keeps the
  heading you last chose.
- **A slow render.** A render that takes longer than
  `markfolio.preview.renderTimeout` (10 seconds by default) restarts the
  preview's worker and shows the document's source instead. Raise it in
  Settings for a very large document; **Reset Setting** restores it.

## Choose a walkthrough

| Goal | Guide chapter | Example source |
| --- | --- | --- |
| Write and structure a document | [Markdown](guide/markdown.md) | [Markdown samples](markdown/README.md) |
| Add equations, diagrams and highlighted code | [Math and diagrams](guide/math-and-diagrams.md) | [Math](math/README.md), [Mermaid](mermaid/README.md), [code](code/README.md) |
| Draw charts from data | [Charts (Vega-Lite)](guide/math-and-diagrams.md#charts-vega-lite) | [Chart samples](charts/README.md) |
| Prepare a document for another renderer | [Compatibility](guide/compatibility.md) | [Deliberate differences](diagnostics/compatibility.md) |
| Export a report or a slide deck | [Export](guide/export.md) | [Report and deck](export/README.md) |
| Connect notes and show workspace views | [Workspace](guide/workspace.md) | [Workspace samples](workspace/README.md) |
| Rebuild figures from plotting tools | [Figures](guide/markdown.md#figures-from-plotting-tools) | [Figure samples](figures/README.md) |

## Every sample

| Try | What to look for |
| --- | --- |
| [First preview](getting-started.md) | A small project update with tasks, a table, math, a diagram and highlighted code |
| [Everyday Markdown](markdown/basics.md) | Formatting, links, an image, quotes, lists, tasks, tables, definitions and code blocks |
| [Document structure](markdown/structure.md) | Contents, heading IDs, footnotes, attributes, containers and safe HTML |
| [Editor exercises](markdown/authoring.md) and [themes and CSS](markdown/themes-and-css.md) | Source contents, shared footnotes, nested containers, table editing and preview styles |
| [Callouts](markdown/callouts.md) | GitHub alerts, folding Obsidian callouts and Quarto callout divs |
| [YAML metadata](markdown/metadata-yaml.md) and [TOML metadata](markdown/metadata-toml.md) | Complete documents with metadata at the beginning |
| [Math](math/README.md) | Every math syntax form, base TeX by topic and each TeX package, with commands that need a trusted workspace labeled |
| [Mermaid](mermaid/README.md) | Every diagram type, styling pairs, sizing, labels and fence forms |
| [Charts](charts/README.md) | Vega-Lite charts from inline data and from local CSV, JSON and TSV files, statistical and temporal examples, and labelled diagnostics |
| [Code](code/README.md) | Readable fenced code in twenty common languages, aliases and plain text |
| [Document and deck exports](export/README.md) | Clean sources using a built-in profile and no custom fonts or images, then a branded report with a custom profile, logo and figure |
| [Advanced report](export/advanced-report.md) and [rich deck](export/rich-talk.md) | External cover, dark/custom profiles, rich figures, slide layouts and presenter notes |
| [Linked workspace](workspace/README.md) | Notes, relations, Backlinks, tags and native/Bases views |
| [Tasks and summaries](workspace/tasks-and-summaries.md) | Typed projects, grouped totals, task queries, list and card views |
| [Figures from plotting tools](figures/README.md) | Python/R PNG rebuilds, a direct-write SVG task and stored notebook output |
| [Compatibility and diagnostics](diagnostics/README.md) | Intentional differences, sanitization and Mermaid fallbacks, with expected outcomes |

## What to expect

Math and Mermaid are built into MarkFolio. A compatibility target can report
differences or leave unsupported syntax literal in strict mode. Workspace
navigation and views need a folder and its index; the installed guide cannot
supply those results, so open the copy's
`workspace` folder for them. Embeds are recognized and indexed, but their
contents are not expanded. With the index available, VS Code evaluates workspace
views against a pinned snapshot for document HTML, PDF and Word exports and for
HTML and PDF slide exports. Hosts without query results show source placeholders.

HTML is sanitized and document scripts do not run. Restricted Mode blocks
remote resources and ignores workspace styles and export profiles. Samples
that demonstrate a denial or fallback say so; a document cannot grant itself
permission to load resources or change the host's security policy.
