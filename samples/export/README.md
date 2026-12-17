# Export samples

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Start with [the report](report.md) for a document or [the short talk](talk.md)
for a deck. Both use the built-in `base-light` profile. They have no external
images, fonts, stylesheets or profile files to collect. Afterwards,
[the branded report](branded-report.md) shows a custom profile with local
media.

| Source | What to inspect | Expected result |
| --- | --- | --- |
| [report.md](report.md) | Tables, tasks, a callout, inline/display math, highlighted code, a footnote and speaker notes | A document with linked headings and an equation. Viewer exports omit the speaker reminder; presenter exports include it. Word carries the math as an equation. |
| [talk.md](talk.md) | Four top-level headings, short slide bodies and one notes container per slide | Four content slides, without an extra cover slide. Viewer output omits notes; presenter HTML includes notes and presenter PDF is a notes handout. |
| [branded-report.md](branded-report.md) | The `team` profile in `profile/team.yaml`: colours, type, a cover with a logo, contents, numbered headings, page header and footer; a figure, a table and math | A cover with the logo, a contents list, then the body with the figure, and no diagnostics. HTML embeds the logo and figure and has no pages, so its contents has no page numbers. PDF has the contents on its own page with page numbers and prints the header and footer on every page after the cover. Word keeps both pictures and two equations; its contents is a field Word fills in when it updates fields, with the body on the same page, and its header and footer are on every page after the cover. |
| [rich-talk.md](rich-talk.md) | Generated title cover, section, picture, two-column and three-column layouts, per-slide fit, math, Mermaid, a chart and notes | A deck with static rich graphics and slide-local footnotes. Presenter PDF uses a side-by-side handout, including the note referenced only by the speaker. |
| [advanced-report.md](advanced-report.md) | [External cover](cover.md), the [dark profile](profile/dark-brief.yaml), custom CSS, section notes with repeated references, Mermaid and a chart | Dark HTML with embedded graphics and labelled notes. PDF and Word gather notes after their first referencing section. Rich figures need a browser. |

## The custom profile

The branded report names its profile in frontmatter (`export.profile: team`).
The profile is `profile/team.yaml`; its logo, `profile/brand/cedar-logo.svg`,
is a path relative to the profile. The figure, `media/review-progress.svg`, is
an ordinary Markdown image beside the report. The logo and the figure are simple
SVG drawings made for this sample and distributed under the project's licence;
the company and its data are invented.

The profile asks only for what HTML, PDF and Word all honour, so none of the
three reports a diagnostic. It names no font files. Each font slot names a
family (Noto Serif, Noto Sans, Noto Sans Mono) with system fallbacks, so HTML
and PDF on a machine without those families use its own serif, sans-serif and
monospace fonts. The profile's `fonts.available` lists the three families, so
Word names them as they are; Word documents embed no fonts, and a reader
without the families sees Word's substitutes.

MarkFolio must be told where the profile is. Open your copy of this folder as a
trusted workspace and add `profile` to the
`markfolio.export.profileDirectories` setting beside its default
`.markfolio/export`, or add the folder's absolute path to that setting in your
user settings. If the profile is not found, the export warns that `team` is
missing and uses `base-light`.

HTML can be written without a browser. Word needs a browser to draw the SVG
pictures; without one it warns and leaves them out. PDF always needs a browser.

## Previews and outputs

Open the copy's `export` folder as the VS Code folder
([Work in a copy](../guide/export.md#work-in-a-copy)); deleting the copy undoes
everything. The [export chapter](../guide/export.md) has the steps and the
expected results. PDF and every deck output need a compatible local
Chromium-based browser. Report HTML and Word can be written without a browser;
the report deliberately has no Mermaid diagram that would need browser capture.

The profiles use the fonts available on the machine, so line and page breaks
may vary. These sources do not promise a fixed page count or a particular
application's layout.

## Rich exports and profile variations

For the advanced report, register `profile` as above. The `dark-brief` profile extends `base-dark`,
uses Letter paper, and includes [brief.css](profile/styles/brief.css) for HTML and PDF.
Its labelled footnote marks live in the profile; placement lives in the source.
The shared note appears after Evidence, its first referencing section, and the
reference in Decision links back to it. HTML has no pages; PDF and Word centre
the external cover vertically on its page. The profile requests lower-roman
page numbering with the cover counted.

Choose [print-custom](profile/print-custom.yaml) for a light Word version with
image equations, a running section heading and date. It needs a browser to draw
the equations and graphics. Native equations remain the default in other
profiles. `docx.strict: true` turns lossy Word conversions into errors; this
sample leaves it false so any conversion limitation is reported as a warning.

For the rich talk, choose [standard-talk](profile/standard-talk.yaml) to compare
the 4:3 canvas with the default widescreen canvas. Slide size belongs in a
profile, not document frontmatter. Change `export.slides.breaks` to `false` to
merge the final untitled slide into the preceding one, or change the handout
layout to `continuous` or `notes-pages` to compare all three arrangements.
The `slide-shrink` class and `perSlide.decision.fit` request shrink-to-fit;
the short sample does not require a fit warning. Mermaid fence sizing takes
precedence over the deck's diagram defaults.

## VS Code export commands

The [export chapter](../guide/export.md#in-markfolio) walks through every
export command, and its
[profiles and settings](../guide/export.md#export-profiles-and-settings)
section through creating, selecting and inspecting a profile and exporting on
save.

Font embedding is a profile option (`fonts.body.files`, `fonts.heading.files`
and `fonts.mono.files`), with paths relative to the profile. Supply fonts you
may redistribute when trying it: HTML and PDF embed their files, while Word
names families and does not embed fonts. Built-in alternatives include
`base-dark`, `github-light`, `github-dark`, `obsidian-light` and `obsidian-dark`.

[Front page](../README.md) · [Export chapter](../guide/export.md)
