# A small project workspace

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Its links and views need this folder open with its index, and the installed
copy has no index. Open the copy's `workspace` folder as the folder in VS Code; the
exercises below edit and create notes, and deleting the copy undoes them.
Trust the folder to try the commands that write notes. Then open
[home.md](home.md) and run **MarkFolio: Open Preview to the Side**, keeping the
default Universal flavor. Wait for the workspace index to finish before
inspecting links and views.

This example needs no external assets or network access. Its workspace
settings file, `.markfolio/workspace.yml`, sets up templates, daily notes and
optional typed properties and formulas; home's links and views work without it.
Opening the whole copy instead changes the
workspace root, so its folder filters and rooted wikilinks will no longer
describe this example.

## Try these features

1. In [home.md](home.md), follow the Atlas project link, the Launch plan heading
   link and the decision block link. They reach three locations in the same
   project note.
2. Follow **D** to [Dana](people/dana.md). That link uses a frontmatter alias.
3. Open a project note and inspect its frontmatter: the quoted `owner` value is
   a link to a person. The same relationship also appears as a normal body link.
4. Open the **Backlinks** view while editing a project or person note. Select an
   entry to return to the source that links to it.
5. Return to home and compare the native `view` table with the `base` cards.
   Both select the two unfinished projects, in filename order.
6. Open [open-projects.base](open-projects.base), a standalone base, with
   **MarkFolio: Open Preview to the Side**. Its first tab shows the same two rows;
   the other tabs group all projects by status with summaries and show image cards.
7. Change Beacon's `status` from `planned` to `done` and save. Its row/card should
   leave home's table/cards and the **Open projects** tab after the index updates.
   The all-project tabs keep it under its new status. Undo and save to restore it.

The starting rows are:

| File | Status | Owner |
| --- | --- | --- |
| `atlas.md` | `active` | Dana |
| `beacon.md` | `planned` | Eli |

[Compass](projects/compass.md) is already `done`, so home's views and the
**Open projects** tab exclude it; the all-project tabs include it.
The README, home page, people and templates are outside `projects/`, so they do
not become project rows. A native view and a base use different configuration
keys even when they select the same records.

## What the preview shows

Wikilinks resolve through the workspace index. Heading and block references
navigate to their targets. Frontmatter and inline tags identify notes; the
project notes demonstrate both forms. The embed near the end of home is
recognized and indexed, but it does **not** insert the target note's content:
it appears as its source or a resolved link.

Views require the workspace index and its results. A preview without an index
shows their source placeholders. VS Code evaluates views against a pinned
workspace snapshot for document HTML, PDF and Word and for slide HTML and PDF
exports. If the index is unavailable or a view exceeds the export limits,
the export keeps a placeholder and reports the reason.

Open `tasks-and-summaries.md` for a task list, grouped counts and estimated-day
totals. Dana's note has a list of her projects using `owner == this`, and a
roll-up count using the schema's `backlinks` formula. Project formulas also
show `related("owner")` and whether a project is unfinished.

## Edit and find notes

The project schema gives `status` an enum dropdown, `due` a date, `estimate`
a number, `active` a checkbox and `owner` a link to a person. With a trusted,
writable workspace, click a status cell in home's table or edit these values
in the Explorer's **Properties** view. Changes write to the note's frontmatter.
Undo edits after trying them to restore the starting rows.

Type `[[` in the body or a quoted `owner` frontmatter value for link completion.
Try **Rename Symbol** (`F2`) on a heading, block ID or wikilink target; review
the proposed edits. Moving a note in Explorer also updates supported references.
**MarkFolio: Search Notes…** searches the indexed notes.

To inspect a deliberate diagnostic, temporarily set Beacon's status to
`unknown` (`MD-INDEX-INVALID-VALUE`) or misspell an owner target
(`MD-LINK-UNRESOLVED`), then undo. `markfolio.index.problems` controls which
index diagnostics reach Problems; `markfolio.index.cacheLocation` chooses
where the disposable cache is stored. A workspace may set
`publication: disabled` to block **Export Folder…** with
`MD-INDEX-PUBLICATION-DISABLED`; the sample leaves that line commented out.

## Make another project

**New Note…**, **New Note from Template…** and **Open Today's Daily Note**
need a trusted folder; Restricted Mode refuses them.
Run **MarkFolio: New Note…**, choose `project` and enter a title. The schema
uses `projects/`, the title filename pattern and the project template.
`{{title}}`, `{{date}}` and `{{time}}` expand when a command creates the note.
Edit its owner and status, then save it to see it in the project views.

For a manual copy, copy [templates/project.md](templates/project.md) into
`projects/` and replace its placeholders yourself. Similarly, copy
[templates/daily.md](templates/daily.md) into `daily/` under a date-based filename.
The template files stay outside the project views.

The commands do the same from `.markfolio/workspace.yml`, which sets
`templates: templates` and a `daily` folder of `daily` with the daily template.
**MarkFolio: New Note from Template…** lists `daily.md` and `project.md`, asks for
a title and makes the note at the folder's root, outside `projects/`, expanding
the template variables. Edit its other values and
move a project note into `projects/` to make it a row. **MarkFolio: Open Today's
Daily Note** makes `daily/<date>.md` from the daily template, for example
`daily/2026-11-23.md`, with its date and time filled in. **Open Previous Daily
Note** and **Open Next Daily Note** navigate from a daily note to nearby dates.

The user guide's workspace page gives a longer walkthrough.
