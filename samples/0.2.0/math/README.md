# Explore math

Start with [math syntax](syntax.md). Open that file in MarkFolio and compare the
source with the rendered formulas. Then browse
[fractions, roots and scripts](base-tex.md#base-fractions-roots-scripts) and
[sums, integrals and functions](base-tex.md#base-big-operators-and-functions).
The [TeX packages](packages.md) add more commands. Each example's heading
anchor is a stable ID you can link to.

## What to expect

MathJax renders inline math, display math, `math` fences and GitHub's
dollar-backtick form. Word export converts supported formulas to editable
equations. A formula rendering in a browser does not by itself prove its Word
layout; the gallery has separate equation-conversion tests.

Chemistry commands such as `\ce` and `\pu` (`mhchem`) are on by default.
HTML-related math commands require a host that permits the extension: VS Code
permits it in a trusted workspace and not in Restricted Mode. Those commands
are in [trusted commands](trusted-commands.md); other hosts need not render
them without a diagnostic. Documents cannot enable privileged commands by
requesting broader permissions in metadata.

Copy a complete example, including any command definitions it needs. Math
macros may affect later formulas in the same document. The
[math and diagrams guide](../guide/math-and-diagrams.md) explains
defaults, advanced examples and fallbacks.

## Every example

[Math syntax forms](syntax.md):

- [Math inside other Markdown](syntax.md#syntax-contexts)
- [Display math on its own lines](syntax.md#syntax-display-block)
- [Display math in running text](syntax.md#syntax-display-in-paragraph)
- [Fenced math blocks](syntax.md#syntax-fenced)
- [GitHub's dollar-backtick math](syntax.md#syntax-github-backtick)
- [Inline math with dollars](syntax.md#syntax-inline-dollar)

[Base TeX topics](base-tex.md):

- [Accents and decorations](base-tex.md#base-accents-and-decorations)
- [Arrays and plain TeX matrices](base-tex.md#base-arrays)
- [Sums, integrals and functions](base-tex.md#base-big-operators-and-functions)
- [Delimiters](base-tex.md#base-delimiters)
- [Fonts, styles and sizes](base-tex.md#base-fonts-and-styles)
- [Fractions, roots and scripts](base-tex.md#base-fractions-roots-scripts)
- [Letters and symbols](base-tex.md#base-letters-and-symbols)
- [Spacing and layout](base-tex.md#base-spacing-and-layout)

[TeX packages](packages.md):

- [AMS commands and symbols (`ams`)](packages.md#ams-commands)
- [AMS environments (`ams`)](packages.md#ams-environments)
- [Commutative diagrams (`amscd`)](packages.md#amscd)
- [Background and padding boxes (`bbox`)](packages.md#bbox)
- [Bold symbols (`boldsymbol`)](packages.md#boldsymbol)
- [Dirac notation and sets (`braket`)](packages.md#braket)
- [Cancelling (`cancel`)](packages.md#cancel)
- [Numbered cases (`cases`)](packages.md#cases)
- [Centred negation (`centernot`)](packages.md#centernot)
- [Colour (`color`)](packages.md#color)
- [Emphasized equations (`empheq`)](packages.md#empheq)
- [Enclosures (`enclose`)](packages.md#enclose)
- [More extensible arrows (`extpfeil`)](packages.md#extpfeil)
- [Units (`gensymb`)](packages.md#gensymb)
- [Mathematical tools (`mathtools`)](packages.md#mathtools)
- [Chemistry (`mhchem`)](packages.md#mhchem)
- [Macros (`newcommand`)](packages.md#newcommand)
- [Text symbols (`textcomp`)](packages.md#textcomp)
- [Text-mode macros (`textmacros`)](packages.md#textmacros)
- [Unicode characters (`unicode`)](packages.md#unicode)
- [Upright Greek (`upgreek`)](packages.md#upgreek)
- [Verbatim (`verb`)](packages.md#verb)

[Trusted math commands](trusted-commands.md), which need a trusted workspace:

- [HTML classes, styles and ids (`html`)](trusted-commands.md#html)
