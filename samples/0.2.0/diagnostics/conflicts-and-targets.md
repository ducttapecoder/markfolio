# Compare flavor policies

Run **MarkFolio: Copy Samples to Folder…** first, and open the copy as the
folder: choosing a flavor or target writes the folder's settings.

This is a deliberate conflict gallery. Select a flavor, then compare the
source and preview. A compatibility target alone leaves the chosen flavor's
meaning intact; Strict can leave unsupported forms literal. Target fidelity
also applies the target's flavor policy.

## Tildes and notes

H~2~O and ~old departure time~ compare Universal's literal tildes, GitHub's
strikethrough and Pandoc/Quarto's subscript policy. Subscript shorthand is
planned: selecting Pandoc/Quarto keeps it literal and reports
`MD-CONFLICT-UNIMPLEMENTED-RESOLUTION`. Two tildes give ~~old time~~.

An inline note follows this sentence.^[A note written where it is used.]
GitHub, GFM Spec, GitLab and MultiMarkdown flavors leave the caret form literal.

This undefined reference is intentional.[^missing] Universal warns with
`MD-PARSE-FOOTNOTE-UNDEFINED`; GFM Spec leaves it literal. MultiMarkdown's
inline interpretation is unimplemented and reports that limitation.

## Mentions, references and anchors

Ask @alice about [@doe2024]. Email me@example.com remains an email address.
Universal uses context; GitHub/GitLab prefer platform references;
Pandoc/Quarto/MyST prefer citations. A citation is not a resolved bibliography.

### Café & Tea!

Inspect the heading's generated ID under GitHub, GitLab, Obsidian, Pandoc,
MyST and MultiMarkdown policies. Use an explicit ID when you need one stable
anchor across these policies.

[[Note]] has a matching CommonMark reference definition. Universal reads a
wikilink; GitHub/GFM Spec/Pandoc read brackets around the reference link.
The embed ![[Note]] is a workspace placeholder here, not copied content.

[Note]: https://example.com

## Callouts and HTML

> [!faq]- Folded question
> Universal allows custom types and folding. GitHub's limited alert policy
> leaves this quote literal with `MD-CONFLICT-CALLOUT-LIMITED`.

> [!warning] **Bold** title
> GitLab titles keep the asterisks as plain title text.

<div>
*Markdown inside raw HTML*
</div>

Universal leaves Markdown in this HTML block unparsed; Pandoc/Quarto parse it.

## Dollars, lines and colons

Compare $5 and $10, $ x $, inline $$x^2$$ and $`a_1`$ across flavors.
The math gallery explains which delimiter readings are approximations.

First source line
Second source line

Obsidian turns the soft newline above into a hard break.

::: {.note}
This is an attributed div under Universal and Pandoc/Quarto.
:::

:::{note}
This is a planned MyST directive under Universal/MyST; Pandoc reads a div
and diagnoses its unrepresentable braced class.
:::

:smile: At line start this is emoji under Universal and literal field-name
syntax under MyST, whose field lists are not implemented.

Custom tasks such as `- [~] deferred` and `- [?] question` are planned syntax,
not interactive task states. Standard `- [ ]` and `- [x]` tasks are built.

## Target exercises

Try CommonMark, GFM Spec, GitHub, GitLab, Obsidian, Pandoc, Quarto, MyST,
kramdown and MultiMarkdown in Select Compatibility Target. Each checks a
surveyed renderer context. API callers can request
`{ "family": "github", "context": "issue-comment" }`; a context different
from the surveyed one reports `MD-COMPAT-GITHUB-TARGET-APPROXIMATED` (info).
This is an approximation notice, not a separate flavor.
