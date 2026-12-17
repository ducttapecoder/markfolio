---
title: A note with YAML metadata
author: Example team
tags:
  - example
  - documentation
status: draft
---

# YAML metadata

The opening block belongs at the very start of the file. MarkFolio reads it as
metadata; it is not a table or a visible paragraph in the document body.

The `title` and `author` can be used by exports. A workspace index reads the
tags and properties. A standalone preview does not display every metadata key
as a page element, and metadata cannot grant security permissions.

Compare [the TOML form](metadata-toml.md). Choose one frontmatter form per file.
