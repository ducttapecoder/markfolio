# Preview themes and CSS

Run **MarkFolio: Copy Samples to Folder…** first; the installed copy is read-only.

Open the copy as its own trusted folder, so the Workspace tab of Settings
writes the copy's settings. A folder whose own `.vscode/settings.json` sets the
theme, such as a repository that fixes it for its contributors, ignores a
change on the User tab.

Open this file in MarkFolio and change `markfolio.preview.theme` on the
Workspace tab of Settings: `vscode` follows the editor palette and fonts;
`markfolio-light` and `markfolio-dark` are fixed themes. Also compare the
`base-light`, `base-dark`, `github-light`, `github-dark`, `obsidian-light` and
`obsidian-dark` themes.

A setting stays as you leave it: Undo does not reverse it. To restore one,
use **Reset Setting** from its gear on the same tab of the Settings editor.

To try a local override, set `markfolio.preview.styles` in the copy to
`["markdown/custom-preview.css"]` on the Workspace tab. Paths are
relative to the workspace folder. Custom sheets load after the built-in theme;
remove the setting to restore its appearance. A host still controls which
local resources the preview can load. Workspace-defined styles are ignored
until the workspace is trusted; `.markdown-body` rules override theme rules.

## An accent to compare

Follow [the editing exercise](authoring.md), then load the stylesheet and look
at the line under this section's heading: the sheet sets `--md-accent` to a
burnt orange and draws each `h2` border in it, 2px wide. ==This highlight==
and the callout below keep their colours, since the sheet styles neither.
Remove the setting and the line returns to the theme's.

> [!TIP]
> Choose colours that remain readable in both light and dark themes.

```ts
const preview = { theme: "markfolio-light", codeTheme: "default" };
```

`markfolio.preview.codeTheme: editor` follows editor syntax colours;
`default` uses the preview's light/dark pair. Fixed choices such as
`github-dark`, `dracula` and `tokyo-night` retain their own background.
