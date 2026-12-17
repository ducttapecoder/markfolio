# MarkFolio

**The Markdown preview that knows where your document is going.** MarkFolio is a VS Code extension that renders math,
Mermaid diagrams, charts, highlighted code and callouts as you type, exports to HTML, PDF, Word and slides, and tells
you what GitHub, Obsidian, GitLab, Pandoc, Quarto or MyST will show differently.

![MarkFolio: a Markdown document beside its live preview, with math, a callout and a Mermaid diagram](https://raw.githubusercontent.com/ducttapecoder/markfolio/main/images/preview-dark.png)

## Install

Get [MarkFolio from the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=ducttapecoder.markfolio),
or run `code --install-extension ducttapecoder.markfolio`. It needs VS Code 1.103 or later.

## Guide and samples

- [Read the guide and samples online](https://ducttapecoder.github.io/markfolio/). Every page is the sample's own
  Markdown, exported to HTML by MarkFolio.
- [Download the samples as one archive](https://ducttapecoder.github.io/markfolio/markfolio-samples.zip), unpack it and
  open `getting-started.md` in VS Code.
- The [Markdown sources](https://github.com/ducttapecoder/markfolio/tree/main/samples) are in this repository. The
  extension has its own version's copy: run **MarkFolio: Open Guide** or **MarkFolio: Copy Samples to Folder…**.

## Support

Report a bug or suggest an idea in the [issues](https://github.com/ducttapecoder/markfolio/issues).
[The support page](https://github.com/ducttapecoder/markfolio/blob/main/SUPPORT.md) says what helps.

## What is in this repository

The samples, the website's pages, the listing's images and the issue tracker. The extension's source is not here. The
`main` branch and the website hold the latest release. The tag `v<version>` holds each release as it was published, and
tags never move.

`markfolio.vsix.sha256` is the SHA-256 of the released package, `markfolio-<version>.vsix`. To check a package of that
name, put the file from the version's tag beside it and run:

```sh
sha256sum --check markfolio.vsix.sha256
```
