# Export documents and slides

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Use [the report](../export/report.md) to try document exports and
[the talk](../export/talk.md) to try slides. Both use the built-in
`base-light` profile and need no external images, profile files or fonts.
[The branded report](../export/branded-report.md) then shows a
custom profile with a logo and a figure.

Then try [the rich talk](../export/rich-talk.md) for slide layouts,
Mermaid, charts and a side-by-side presenter handout, or
[the advanced report](../export/advanced-report.md) for a Markdown
cover, dark styling and labelled section notes. Their
[walkthrough](../export/README.md#rich-exports-and-profile-variations)
explains the profiles and the browser requirement for rich graphics.

## Work in a copy

Exports are written beside their source by default, and profile settings
belong to the folder you open, so MarkFolio does not export the installed
copy: an export from it is refused with a **Copy Samples to Folder…** action.
Run **MarkFolio: Copy Samples to Folder…**, open the copy's `export` folder as
the VS Code folder and trust it. Delete the exported files, or the whole copy,
to undo.

## In MarkFolio

Open the report from your copy and choose the Document preview to inspect its page layout.
Use **MarkFolio: Export As…**, select a document format and choose `base-light`.
HTML and Word do not need a browser for this report. PDF needs a compatible
Chromium-based browser; the export flow explains browser availability.

Each output also has its own command, which skips the format choice:
**MarkFolio: Export HTML**, **MarkFolio: Export PDF** and **MarkFolio: Export
Word** for a document, and **MarkFolio: Export HTML Slides**, **MarkFolio:
Export Slides PDF** and **MarkFolio: Export Notes Handout PDF** for a deck.
Run **MarkFolio: Export PDF** on the report and choose `base-light`: a PDF of
its pages is written where you save it. Delete it to undo.

Open the talk and switch to the Deck preview. Each top-level heading starts
a slide. The sample disables the generated cover, so it has four content
slides. Choose a deck output: an HTML deck for presenting in a browser, a
slides PDF, or a presenter PDF handout with notes. Every deck export needs a
browser to measure the slides before writing the artifact.

Choose the audience deliberately. Viewer exports omit speaker notes. A
presenter HTML deck includes notes; a presenter slides PDF is the notes handout.
The talk's source keeps the same four slide bodies for both audiences.

To see the difference, run **MarkFolio: Export HTML Slides** on the copy's
talk and choose the `presenter` audience, then open the written file in a
browser: a **Speaker notes** pane under each slide shows its note, and `N` or
the **Speaker notes** button hides and shows it. Export again with the
`viewer` audience: that deck has no notes and no **Speaker notes** button.
Delete the exported files to undo.

**MarkFolio: Export Slides PDF** on the talk writes one slide a page for the
`viewer` audience. **MarkFolio: Export Notes Handout PDF** asks for the
handout's layout and writes the presenter handout, each slide with its note.
Delete the PDFs to undo.

**MarkFolio: Cycle Preview Mode (Screen, Document, Deck)** cycles through the
preview modes. In Deck, the slide follows the cursor and slide navigation
reveals the matching source. Overflow markers locate content that may need
editing; export measures the slides again before writing them.

**MarkFolio: Repeat Last Export** reuses the previous choices.
**MarkFolio: Export Folder…** exports a workspace folder as a batch; use a
separate output folder when comparing formats.

## Export profiles and settings

Each exercise below writes a file or a setting in the copy: delete the file or
use **Reset Setting** from the setting's gear in Settings to undo it.

- **Create a profile.** Run **MarkFolio: Create Export Profile**, choose
  `base-light` as its base, enter `my-brief` as its id and choose the
  workspace location: MarkFolio writes `.markfolio/export/my-brief.yaml`, with
  the base's values as comments to uncomment, and opens it. Delete the file to
  undo.
- **Select a profile.** On the report, run **MarkFolio: Select Export
  Profile**, choose `base-dark`, then **document**: the report's frontmatter
  now names `base-dark`, and Undo restores it. Choosing **folder** instead
  writes `markfolio.export.defaultProfile` for the folder.
- **See what applies.** Run **MarkFolio: Show Resolved Export Profile** on the
  report: a read-only YAML view shows the whole profile the report resolves
  to, inherited values included. Close it when done; nothing is written.
- **Defaults.** `markfolio.export.defaultProfile` (`base-light`) is the profile
  of a document that names none, and `markfolio.export.audience` (`viewer`)
  the audience the export first offers. Turn
  `markfolio.export.allowDocumentSettings` off and the report's own profile
  choice is ignored: Show Resolved Export Profile then shows the default
  profile. `markfolio.export.openAfterExport` opens each saved file in its
  usual application.
- **The browser.** PDF, deck and static diagram exports use the browser
  `markfolio.export.browser.executablePath` names, else an installed Chrome,
  Edge or Chromium. `markfolio.export.browser.download` (`ask`) lets the export
  offer to download one (about 120 MiB) with your consent, asked once;
  `never` keeps it from asking, so a PDF or deck export without a browser
  stops and says so.
- **Export on save.** Set `markfolio.export.onSave.format` to `html`, with
  `markfolio.export.onSave.profile` and `markfolio.export.onSave.audience` if
  you want others than the document's, and set
  `markfolio.export.saveLocation` to `besideSource` (or `outputFolder`, which
  uses `markfolio.export.outputFolder`). Save the report: its HTML is written
  beside it. A running export on save shows in the status bar; click it, or run
  **MarkFolio: Cancel Export on Save**, to stop it. Export on save needs a
  trusted workspace, does not run on delayed autosaves, and asks once per file
  per session before replacing an existing file. Set the format back to `off`
  to undo.

## A custom profile with local media

[The branded report](../export/branded-report.md) selects the `team`
profile in its frontmatter; the [export samples' index](../export/README.md#the-custom-profile)
shows how to point MarkFolio at it. Each output has a cover with the team's
logo, a contents list and numbered headings, and embeds the figure; none
reports a diagnostic. What differs by format:

- **HTML** has no pages: the cover, then the contents as a list of links
  without page numbers, then the body. It has no header or footer.
- **PDF** prints the cover alone on page 1, the contents on its own page with
  each heading's page number, then the body. The team's header and footer are
  on every page after the cover, numbered from 1.
- **Word** puts the cover in its own section. The contents is a Word field
  that Word fills in, page numbers included, when it updates fields; the body
  follows on the same page. The header and footer are on every page after the
  cover. Word names the profile's Noto Serif, Noto Sans and Noto Sans Mono and
  embeds no fonts, so a reader without them sees Word's substitutes.

Word needs a browser to draw the SVG logo and figure; without one it warns and
leaves them out. If the profile is not found, the export warns that `team` is
missing and uses `base-light`.

## Profiles and differences between formats

The starters select `base-light` in frontmatter, and the branded report selects
`team`. You can override either with the export picker; the
audience is always your choice at export time. The document cannot choose the
audience or grant itself resource access. In VS Code a custom profile is found
in the folders the `markfolio.export.profileDirectories` setting lists
(`.markfolio/export` by default; workspace folders only in a trusted workspace).
The [export samples' index](../export/README.md#the-custom-profile)
shows how to point it at the branded report's profile.

To reuse Word styles, run **MarkFolio: Export Word Reference Document**, edit
the resulting document's styles in Word, and save it next to your custom
profile. Set `docx.referenceStyles` in that profile to its relative filename.
The export reads the styles; the profile still supplies page setup, headers
and footers. Choose `docx.math: image` in a profile for picture equations
(a browser draws them), or keep the default `native` for editable equations.
`docx.strict: true` makes lossy conversions fail instead of warning.

HTML, PDF and Word carry different document structures, so identical pagination
is not expected. The available system fonts can change line and page breaks.
Word keeps equations editable; PDF is a fixed-page output. Decks are projected
from the document's headings and keep a limited slide area: if you add too much
content, an overflow diagnostic asks you to change it before exporting.

The [Markdown notes containers](../export/talk.md) show where speaker
notes belong. The [sample index](../export/README.md) describes each
source's intended result.

[Front page](../README.md) · [Export samples](../export/README.md)
