# Working with a workspace

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

The installed copy has no workspace index, so its wikilinks stay unresolved
and its views show their source. Open the copy's `workspace` folder, which
holds [the project workspace](../workspace/README.md), as the VS Code folder;
its project filters and rooted links expect that folder as the root. The
exercises below edit notes and create new ones, so delete the copy to undo
everything. Trust the folder when VS Code asks: in Restricted Mode the
index and views still work, but nothing writes notes from them. Open
[home.md](../workspace/home.md) in MarkFolio's preview, keeping the
default Universal flavor. The links and views need no settings: the
sample's `.markfolio/workspace.yml` also configures templates, daily notes,
typed properties and formulas for the richer examples.

## Follow a project and its owner

Home links to Atlas, Beacon and Compass. Follow Atlas, then its owner Dana.
The project note stores the same owner as a quoted wikilink in frontmatter.
Dana's frontmatter supplies the alias **D**, which home also uses.

In the source editor, use **Go to Definition** on one of those wikilinks.
Typing `[[` in body text or a quoted frontmatter link value offers indexed
pages by filename, title or alias. Home also contains
a heading reference to Atlas's Launch plan and a block reference to its launch
decision. Their destinations are real content in
[the Atlas source](../workspace/projects/atlas.md).

While editing Dana or Atlas, open the **Backlinks** view in the Explorer. It
lists references back to that page and lets you return to their source lines.
The actual list includes the sample's notes and instructions; it is not limited
to the two project-view rows.

## Read the views

Home's native `view` block shows a table with `file.name`, `status` and `owner`.
The `base` fence below it shows the same information as cards. Both restrict
their rows to the `projects` folder, exclude `done` and sort by filename.

The initial order is **atlas.md**, then **beacon.md**. Atlas is `active` and
owned by Dana; Beacon is `planned` and owned by Eli. Compass is `done`, so it
does not appear. The workspace README, people and template remain outside the
project rows even though they are indexed Markdown notes.

The sample also has a standalone base,
[open-projects.base](../workspace/open-projects.base). Open it with a
MarkFolio preview command: its first tab, **Open projects**, uses the same
filters and shows the same two rows. **All projects by status** includes Compass,
groups rows in the configured status order and summarizes project counts and
estimated days. **Project cards** adds a local SVG image to each card.

Change Beacon's frontmatter status to `done` and save. Its row and card leave
the views when the index updates. Undo the edit and save again to restore the
starting result.
Home's two views work with inferred properties too. The sample settings add
project, person and daily schemas under `schemas.types`. Project status is an
enum, owner is a person link, due is a date, estimate is a number and active is
a boolean. With a trusted, writable workspace, double-click a table status cell or
edit the note in the Explorer's **Properties** view to change its frontmatter.
To see a read-only view, run **Workspaces: Manage Workspace Trust** and
choose **Don't Trust**: the copy reopens in Restricted Mode, the views still
list the same rows, but no cell or Properties edit changes a note. Trust the
folder again to restore editing.

To export a view, run **MarkFolio: Export HTML** on home.md and open the
written file: its views are tables and cards with the rows the preview shows,
Atlas and Beacon, evaluated from the index at the moment of export. Delete the
exported file to undo.

Open [tasks-and-summaries.md](../workspace/tasks-and-summaries.md)
for a `from: tasks` list using `state` and `text`, and a grouped page table with
`aggregate` and `summaries`. Dana's note uses `owner == this` to list her projects.
The schemas demonstrate `related("owner")` and `backlinks("owner", "project")`
formulas. Formulas appear as `formula.<name>` in queries.

In hosts without workspace results, both blocks show their source placeholders.
VS Code document HTML, PDF and Word exports and slide HTML and PDF exports
evaluate these views against a pinned workspace index snapshot. If the
index is disabled, unavailable or cannot finish within the export's limits,
exports retain placeholders and report why; export again after the index
is ready or reduce the view's result size.

## Tags and embed references

The project notes use frontmatter tags and inline tags. A nested tag such as
`project/atlas` also belongs to its parent tag, `project`.

Home's embed reference is deliberately labeled. It resolves through the same
workspace index, but it does not insert Atlas's launch plan into the page.
MarkFolio currently renders an embed as source or a resolved link; content
expansion is a later feature.

## Reuse a note template

The commands below need a trusted folder: in Restricted Mode **New Note…**,
**New Note from Template…** and **Open Today's Daily Note** are refused, while
reading the index, links and views still works. Copying a template by hand
works either way.

Copy [the project template](../workspace/templates/project.md) into
the sample's `projects` folder, give it a new filename and edit its title,
status and owner. Replace `{{title}}`, `{{date}}` and `{{time}}` manually when
copying a file. Saving the note makes it eligible for the project views.
The template file itself stays outside their folder filter.

For a daily note, copy [the daily template](../workspace/templates/daily.md)
into a `daily` folder in the sample workspace. Give the copy a date-based
filename and edit its title and focus tasks. Replace its placeholders yourself;
the date is your choice, and the project views still select only the
`projects` folder.

The commands give the same result. The sample's
[workspace settings](../workspace/.markfolio/workspace.yml) set
`templates: templates` and daily notes in a `daily` folder, made from the daily
template. **New Note from Template…** lists `daily.md` and `project.md`, asks for
a title and expands `{{title}}`, `{{date}}` and `{{time}}` at the workspace root, which is
outside the project views until you move a project note into `projects`.
**New Note…** instead uses the selected type's folder, filename pattern and
template: choose `project` to create `projects/<title>.md`.
**Open Today's Daily Note** makes `daily/<date>.md` from the daily template.
Use **Open Previous Daily Note** and **Open Next Daily Note** from a daily note
to navigate nearby dates. The extension's daily-note and template settings,
listed on its page in the Extensions view, describe the other options.

## Find, rename and diagnose

Use **MarkFolio: Search Notes…** to search indexed notes: type `launch plan`
and pick Atlas's **Launch plan** heading to open Atlas there. **Rename Symbol**
(`F2`) on a wikilink target, heading or block ID proposes reference updates;
review those edits before applying them. Rename Atlas's `Launch plan` heading
and home's link and embed to it change with it; Undo reverses the rename in both
files. Moving a note in Explorer updates supported references too.

The index follows saved changes on its own. If links or views stay out of
date, or the index has stopped, run **MarkFolio: Rebuild Workspace Index** to
read the folder's files again. **MarkFolio: Reset Workspace Index** goes
further: it removes the folder's index cache and builds the index from the
files, as on a first open; links and views return once it finishes, and
nothing in the notes changes. To stop indexing, turn
`markfolio.index.enabled` off in Settings: wikilinks stay unresolved and
views show their source, while the cache stays until a reset removes it.
**Reset Setting** turns indexing back on.

For a reversible diagnostic exercise, give Beacon an unknown status to see
`MD-INDEX-INVALID-VALUE`, or misspell its owner link to see `MD-LINK-UNRESOLVED`.
Undo the change afterwards. `markfolio.index.problems` controls Problems scope;
`markfolio.index.cacheLocation` chooses the disposable cache's location.
Uncommenting `publication: disabled` in the workspace settings refuses
**Export Folder…** with `MD-INDEX-PUBLICATION-DISABLED`.

Return to the [front page](../README.md) or the [workspace samples](../workspace/README.md).
