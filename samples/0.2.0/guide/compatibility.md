# Check compatibility before publishing

MarkFolio accepts the implemented Markdown features together under its default
Universal flavor. A compatibility target asks a separate question: what will a
particular external renderer do with this document?

## Compare a deliberate difference

1. In your copy of the samples (step 1 of [the first preview](../README.md#open-your-first-preview)),
   open [the compatibility sample](../diagnostics/compatibility.md)
   and its MarkFolio preview.
2. Run **MarkFolio: Select Compatibility Target** and choose GitHub with
   **Report differences**.
3. Inspect the warnings in Problems. Follow one to its source and read its
   hint. The sample explains which constructs are deliberate differences.
4. Try **Strict** to leave unsupported syntax literal in the preview.
5. Restore the folder's earlier choice: pick its entry in the picker again,
   or **No target** if none was set, as in a fresh copy of the samples.

Each choice writes `markfolio.compatibility.target`,
`markfolio.compatibility.mode` and `markfolio.preview.flavor` into the open
folder's `.vscode/settings.json`, or into your user settings when no folder is
open. Undo does not reverse a setting, so restore it as in step 5.

The preview is an aid to checking syntax; it does not run GitHub or certify
pixel-for-pixel output there. A target's rules describe a surveyed context,
such as a repository file or reading view, at a recorded revision of that
renderer.

## Flavor and target have different jobs

| Choice | What it controls | When to change it |
| --- | --- | --- |
| Flavor | The reading of syntax that has competing meanings | Your source relies on another ecosystem's interpretation |
| Report differences | Diagnostics for a selected external target | You want to keep MarkFolio's full preview while checking portability |
| Strict | Diagnostics and literal treatment of unsupported syntax | You want to see where that target would not recognize a form |
| Target fidelity | Strict handling plus the target's conflict policy | You want the target's interpretation of ambiguous forms |

A stricter recognition threshold is a portability difference. It does not
always mean the source has two meanings. Likewise, a feature being accepted by
the parser does not prove an external renderer or every export format supports
it.

## Act on a warning

Read the hint and choose a form appropriate for the document's destination.
Where a safe rewrite is available, the lightbulb offers a quick fix or **Fix
all** for that kind of issue. Each edit is undoable. The extension's page in
the Extensions view ("Compatibility targets") lists the supported targets and
rewrite examples.

An empty Problems panel is not a universal compatibility guarantee: checks can
be partial or not surveyed. The target picker stores its choice in the
workspace settings, so reopening the same project restores its target.

`markfolio.diagnostics.level` (`warning` by default) is the lowest severity
Problems lists. With GitHub chosen as above, set it to `error`: the sample's
warnings leave Problems, while the compatibility item in the status bar still
counts them. Use **Reset Setting** from its gear to restore it.

To try one fix, run **MarkFolio: Copy Samples to Folder…**, open the copy's
[quick-fix exercises](../diagnostics/quick-fixes.md) and choose GitHub with
**Report differences**. Put
the cursor on the table's `MD-COMPAT-GITHUB-TABLE-DELIMITER-MIN` problem and
apply the lightbulb's fix: the delimiter row `| - | - |` becomes
`| --- | --- |` and the problem goes. Undo restores the row and the problem.
Then restore the target as above.

Use [the quick-fix exercises](../diagnostics/quick-fixes.md) to try
all ten rewrite kinds with their applicable targets. Compare
[the flavor gallery](../diagnostics/conflicts-and-targets.md) for
subscripts, notes, callouts, references, dollars, HTML and line breaks.
Planned directives and custom task markers are explicitly labeled there.

## Distinguish portability from a denied operation

[Restricted HTML](../diagnostics/restricted-html.md) demonstrates
sanitization, which applies independently of compatibility. A document cannot
enable scripts, load arbitrary local files or override the host's security
policy. Those removals are the same in a trusted folder and in Restricted Mode.

Restricted Mode is the host narrowing its own policy. To see it (nothing is
written to any file):

1. With the folder trusted, open the
   [Mermaid configuration comparison](../mermaid/styling.md#style-config-palette)
   in the preview. Its **Styled** diagram applies its author palette, with no
   `MD-SECURITY-MERMAID-CONFIG-IGNORED` in Problems.
2. Run **Workspaces: Manage Workspace Trust** and choose **Don't Trust**. The
   window reloads in Restricted Mode. Open the preview again: the **Styled**
   diagram draws like **Normal**, and Problems lists
   `MD-SECURITY-MERMAID-CONFIG-IGNORED`.
3. Choose **Trust** in the same editor to restore the folder.

For rich content, check the
[math and diagram prerequisites](math-and-diagrams.md); for workspace features,
check the [workspace guide](workspace.md).
