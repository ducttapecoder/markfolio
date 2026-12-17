# Deliberate security refusals and fallbacks

These examples are intentionally unsuitable for a clean starter. The default
host policy removes event handlers and script URLs; document text cannot
grant permission to keep them.

<div onclick="alert(1)">This text remains, without its event handler.</div>

<a href="javascript:alert(1)">This label remains, without a script URL.</a>

Expect `MD-SECURITY-ATTRIBUTE-REMOVED` and `MD-SECURITY-URL-BLOCKED`.

## Local resource boundary

![A deliberately refused local resource](../markdown/custom-preview.css)

With no allowed resource roots, this local request is refused with
`MD-SECURITY-PATH-OUTSIDE-ROOT`. This existing file is a stylesheet, not a
recommended image. Granting the whole sample collection as a resource root
changes this exercise's prerequisites; the path refusal is host-dependent.

## Missing note

An undefined reference is deliberately left here.[^undefined]
Expect `MD-PARSE-FOOTNOTE-UNDEFINED` under Universal flavor.

## Unknown code language

```not-a-language
Readable source survives a missing grammar.
```

Expect `MD-RENDER-CODE-LANGUAGE-UNKNOWN`; the fence falls back to plain code.

## Metadata exercise

In a separate scratch Markdown document, try this complete source. The fence
below only displays the example; it does not change this document's policy.

```yaml
---
securityPolicy:
  allowRemoteResources: true
export:
  bogus: true
---
# Metadata diagnostic exercise
```

Under a host that denies remote resources, preview reports
`MD-SECURITY-WIDENING-IGNORED`: frontmatter cannot grant that permission.
Export the scratch document to HTML to see
`MD-RENDER-EXPORT-METADATA-UNKNOWN-KEY` for `export.bogus`; remove the unknown
key to resolve it. Export metadata validation happens during export, so the
ordinary preview does not promise that export diagnostic.
