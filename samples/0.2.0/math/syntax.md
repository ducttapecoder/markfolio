# Math syntax forms

Each way of writing math has a case here; each case's heading anchor (`{#…}`) is
its stable case ID. Compare the source with the rendered formulas: dollars that
don't delimit math stay text. Nothing here needs a trusted workspace.

## Math inside other Markdown {#syntax-contexts}

Math in other Markdown constructs.

### A heading with $\pi$

- A list item: $\nabla \cdot \mathbf{E} = \rho / \varepsilon_0$
  1. Nested: $x^n$

| Quantity | Expression |
|---|---|
| Kinetic energy | $\tfrac{1}{2} m v^2$ |
| Mass-energy | $E = m c^2$ |

> A block quote: $\lim_{n \to \infty} \frac{1}{n} = 0$.

> [!NOTE]
> A callout: $\displaystyle \lim_{n\to\infty} \left(1 + \frac{1}{n}\right)^n = e$.

Emphasis around math: *the slope $m$*, **the intercept $b$**, and a [link with $x$](https://example.com).

A footnote with math.[^note]

Term
: A definition with $f(x) = x^2$.

[^note]: The Gaussian integral $\int e^{-x^2}\,dx$ has no elementary antiderivative.

## Display math on its own lines {#syntax-display-block}

Display math: `$$...$$` on its own lines.

$$
\int_0^1 x^2 \, dx = \frac{1}{3}
$$

A display block can span several lines of TeX:

$$
f(x) = a_0
  + a_1 x
  + a_2 x^2
$$

- In a list item:

  $$
  e^{i\pi} + 1 = 0
  $$

> In a block quote:
>
> $$
> \nabla \times \mathbf{B} = \mu_0 \mathbf{J}
> $$

## Display math in running text {#syntax-display-in-paragraph}

Display math in running text: `$$...$$` inside a paragraph.

A paragraph-level display, $$a^2 + b^2 = c^2$$, stays inside its paragraph but is typeset in display style.

It is display math even mid-sentence: the sum $$\sum_{i=1}^{n} i$$ is drawn with limits above and below.

Alone on a line, `$$...$$` is still a paragraph of its own, display math in running text:

$$\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$$

## Fenced math blocks {#syntax-fenced}

Fenced math: ```` ```math ````.

```math
\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}
```

A tilde fence works too:

~~~math
\oint_C \mathbf{F} \cdot d\mathbf{r} = 0
~~~

A fence can carry an id and classes:

```math {#eq-gauss .important}
\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}
```

A longer fence can hold three backticks in its TeX:

````math
\text{a ``quoted'' word}
````

## GitHub's dollar-backtick math {#syntax-github-backtick}

GitHub's dollar-backtick form: ``$`...`$``.

The backtick form protects TeX that Markdown would otherwise read: $`\sqrt{x_1 * y_1 * z_1}`$ keeps its asterisks.

Underscores and brackets stay TeX too: $`a_b + c_d`$ is not emphasis and $`[x]_{y}`$ is not a link.

A plain one: $`\alpha + \beta = \gamma`$.

## Inline math with dollars {#syntax-inline-dollar}

Inline math: `$...$`.

Inline math sits in running text: $E = mc^2$, $a^2 + b^2 = c^2$ and $\sqrt{x}$.

A subscript and a superscript together: $x_i^2$; Greek letters: $\alpha$, $\beta$.

Math can touch punctuation: $x$, $y$; and ($z$).

Dollars that are not math stay text: it costs $5 and then $10 more, an escaped \$ sign, and $ spaced $ dollars.
