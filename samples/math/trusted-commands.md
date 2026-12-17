# Trusted math commands

These commands need a host that permits MathJax's HTML extensions: VS Code
permits them in a trusted workspace and not in Restricted Mode, where each
command is refused with `MD-SECURITY-MATH-MACRO-BLOCKED`. A document cannot
permit them itself.

## HTML classes, styles and ids (`html`) {#html}

HTML extensions (`html`).

Off unless the host's policy allows HTML extensions; safe mode still filters class names and ids to MathJax's `mjx-` forms.

A class: $\class{mjx-highlight}{x + y}$.

A style: $\style{color: red}{z}$.

An id: $\cssId{mjx-eq-main}{E = mc^2}$.
