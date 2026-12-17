+++
title = "A note with TOML metadata"
author = "Example team"
tags = ["example", "documentation"]
status = "draft"
+++

# TOML metadata

This complete document uses `+++` delimiters instead of YAML's `---`. Its title,
author, tags and status are metadata, while this paragraph is body content.

Keep the frontmatter at the file's start. A Markdown reader that does not
recognize TOML frontmatter may display it as ordinary text; use a compatibility
target when preparing a document for another reader.

Compare [the YAML form](metadata-yaml.md).
