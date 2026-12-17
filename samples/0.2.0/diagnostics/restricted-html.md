# When HTML is removed

This example intentionally requests an embedded frame. The default HTML policy
removes it and reports a security diagnostic; opening the preview must not load
the frame's destination.

<iframe title="Deliberately removed frame" src="https://example.com/"></iframe>

This paragraph should remain visible after the frame is removed. Inspect the
diagnostic and its hint, then remove the unsupported HTML from your own document
or replace it with an ordinary [link](https://example.com/).

Document metadata cannot grant permission to keep a refused element. For an
example of permitted HTML, see [document structure](../markdown/structure.md#safe-html).
