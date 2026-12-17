# Try the editing commands

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Open the copy's file beside its preview. Make your edits, then undo them to
repeat the exercise. A setting you change stays changed, since Undo reverses
text only: restore it with **Reset Setting** from its gear in Settings.

Rename the `Table practice` heading, then run
**MarkFolio: Update Table of Contents**: the source region below gets the new
heading's link. `markfolio.toc.updateOnSave` can keep it current.
Unlike `[[_TOC_]]`, these links are ordinary Markdown saved in the file.
**MarkFolio: Insert Table of Contents** refuses here, since the file has a
region already: delete the region's lines, from its opening comment to its
closing one, leave the cursor on that empty line and run it. A new region
lists the three sections. Undo the insertion and your deletion to restore the
original.

<!-- toc depth=3 min=2 -->

- [Formatting practice](#formatting-practice)
- [Table practice](#table-practice)
- [Shared notes and nested containers](#shared-notes-and-nested-containers)

<!-- /toc -->

## Formatting practice

Select a few words here and try `Toggle Emphasis (*)`, `Toggle Strong (**)`,
``Toggle Inline Code (`)``, `Toggle Strike-through (~~)` and `Insert Link [text](url)…`.
On a heading, try `Promote Heading (## → #)` and `Demote Heading (# → ##)`.
Use `Toggle Bullet List (-)`, `Toggle Ordered List (1.)`,
`Toggle Task List (- [ ])` and `Toggle Task Done ([x])` on these lines.
At the end of the last task, press Enter: a new task item starts. Press Enter
again on the empty item to end the list; Tab and Shift+Tab move an item a
level. Undo removes each step. These list keys follow
`markfolio.editor.listKeys`: `auto` (the default) leaves them to Markdown All in
One when that extension is installed, and `off` gives Enter, Tab and Backspace
back to VS Code, so Enter then starts a plain line.

- [ ] Review the labels
- [x] Check the rendered result

:tada: A shortcode at the start of a paragraph works too.
Adjacent shortcodes: :+1::tada:.

## Table practice

Put the cursor in this deliberately unaligned table and run each command from
the editor's context menu or the Command Palette: **Format Table** aligns its
pipes; **Insert Table Row Above**, **Insert Table Row Below**, **Insert Table
Column Left** and **Insert Table Column Right** add an empty row or column;
**Delete Table Row** and **Delete Table Column** remove the cursor's;
**Move Table Row Up**, **Move Table Row Down**, **Move Table Column Left** and
**Move Table Column Right** swap it with its neighbour; **Next Table Cell** and
**Previous Table Cell** move the cursor. Undo reverses each edit.
Japanese text and emoji exercise display width rather than string length.
In the Count column, run Align Table Column… and choose left: the colons of
its delimiter row change and the preview's numbers move to the left.
The `markfolio.table.format` setting selects aligned or compact output.

| Label |Count| Ready |
| --- | ---: | :---: |
| 日本語 |2|🎉|
| Review | 10 | Yes |

## Shared notes and nested containers

The first claim uses a shared note.[^shared] The second uses the same number.[^shared]
Hover either reference in the preview to inspect the note and its backlinks.
With `markfolio.preview.footnotes.previewOnHover` off, hovering shows nothing,
and clicking a reference still moves to its note.

:::: {.panel #summary-panel}
[A named span]{#review-status .mark title="Review status"} sits in the outer panel.

::: {.note}
The inner container closes before the outer one.
:::
::::

[^shared]: This note has more than one block.

    Its second paragraph stays inside the note.

    - Keep both references.
    - Follow either backlink to its original paragraph.
