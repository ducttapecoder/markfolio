# Preparing a travel note

This example separates rendering here from portability to another reader. Use
Universal flavor first, then select GitHub as the compatibility target.

[[_TOC_]]

## Important detail

The train departs at ==09:30==. MarkFolio renders the highlight; GitHub does not
interpret this form as highlighted text.

Departure
: The time the train leaves, rather than the time to arrive at the station.

The TOC marker, highlighted text and definition list have GitHub compatibility
diagnostics. Their expected codes are `MD-COMPAT-GITHUB-TOC-MARKER`,
`MD-COMPAT-GITHUB-HIGHLIGHT` and `MD-COMPAT-GITHUB-DEFINITION-LIST`.
In diagnostic mode the document still uses the Universal reading. Strict mode
can leave the unsupported forms literal.

## Single tilde

The ~old departure time~ is written with one tilde on each side. Universal keeps
the tildes literal. Selecting the GitHub **flavor** gives them strikethrough
meaning; choosing only a GitHub compatibility **target** does not change them.
