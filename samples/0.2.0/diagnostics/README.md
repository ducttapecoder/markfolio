# Understanding differences and diagnostics

These examples deliberately show a difference or a refusal. Keep them separate
from a first successful document preview.

| Example | Setup | Expected outcome |
| --- | --- | --- |
| [Compatibility](compatibility.md) | Universal flavor, then a GitHub compatibility target in diagnostic mode | Marked text, a definition list and a TOC render in MarkFolio but are reported as nonportable to GitHub |
| [Single tilde](compatibility.md#single-tilde) | Compare Universal with the GitHub flavor | Single-tilde text stays literal in Universal and is strikethrough in the GitHub flavor |
| [Restricted HTML](restricted-html.md) | Default sanitized HTML policy | The frame is removed, the surrounding text remains and a security diagnostic explains removal |
| [Conflict gallery](conflicts-and-targets.md) | Compare flavor policies and compatibility targets | Different readings and explicitly planned forms |
| [Quick fixes](quick-fixes.md) | Follow its target/feature table | Ten safe rewrite kinds to try in a copy |
| [Security and fallbacks](security-and-fallbacks.md) | Default policy, no local resource roots | Removed handlers, blocked URLs, a refused local path, missing note and unknown code language |
| [Mermaid fallbacks](mermaid-fallbacks.md) | Default policy; remote resources blocked | Invalid and unavailable diagrams keep readable source, remote images are refused, and theme requests leave the host's theme unchanged |

The [compatibility guide](../guide/compatibility.md) explains why
changing a flavor is different from selecting a compatibility target. Under a
strict target, unsupported syntax can remain literal instead of rendering.

Do not enable wider host permissions just to hide a diagnostic.
