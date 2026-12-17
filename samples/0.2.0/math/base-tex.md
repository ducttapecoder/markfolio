# Base TeX topics

TeX that needs no package, by topic; each case's heading anchor (`{#…}`) is its
stable case ID. Nothing here needs a trusted workspace.

## Accents and decorations {#base-accents-and-decorations}

Accents and decorations (base TeX).

### Accents

$\hat{a}$ $\check{b}$ $\tilde{c}$ $\acute{d}$ $\grave{e}$ $\dot{f}$ $\ddot{g}$ $\breve{h}$ $\bar{i}$ $\vec{j}$

### Wide accents

$\widehat{xyz}$ $\widetilde{abc}$ $\overline{a + b}$ $\underline{c + d}$ $\overrightarrow{AB}$ $\overleftarrow{CD}$

### Braces over and under

$$
\overbrace{a + b + c}^{\text{three}} = \underbrace{x + y}_{\text{two}}
$$

### Boxes

$\boxed{E = mc^2}$ and $\fbox{text}$.

Boxes of a set width, aligned left, right or centred: $\framebox[4em][l]{x}$, $\makebox[4em][r]{y}$ and $\framebox[4em]{z}$; a paragraph box that wraps its text:

$$
\parbox[t]{4cm}{a paragraph box holds text that wraps to its width}
$$

## Arrays and plain TeX matrices {#base-arrays}

Arrays and plain TeX matrices (base TeX).

### `array` with column alignment and rules

$$
\begin{array}{l|c|r}
\text{left} & \text{center} & \text{right} \\
\hline
1 & 2 & 3 \\
10 & 20 & 30
\end{array}
$$

$$
\left[ \begin{array}{cc|c} 1 & 0 & a \\ 0 & 1 & b \end{array} \right]
$$

Paragraph and fixed-width columns, no outer padding, and dashed rules:

$$
\begin{array}{p{2cm}c} a paragraph column that wraps & x \end{array}
\qquad
\begin{array}{w{c}{3em}w{r}{3em}} a & b \end{array}
\qquad
\begin{array}{@{}c@{}} \text{tight} \end{array}
$$

$$
\begin{array}{|c:c|}
\hline
a & b \\
\hdashline
c & d \\
\hline
\end{array}
$$

### Plain TeX matrices

$$
\matrix{a & b \cr c & d} \qquad \pmatrix{1 & 0 \cr 0 & 1} \qquad \cases{x & if $x > 0$ \cr 0 & otherwise}
$$

### `eqnarray`

$$
\begin{eqnarray}
y &=& x^2 + 2x + 1 \\
  &=& (x + 1)^2
\end{eqnarray}
$$

### `equation`

$$
\begin{equation}
E = mc^2
\end{equation}
$$

## Sums, integrals and functions {#base-big-operators-and-functions}

Big operators, limits and functions (base TeX).

### Sums, products and integrals

$$
\sum_{i=1}^{n} i^2 \quad \prod_{k=1}^{n} k \quad \coprod_{j} A_j \quad \int_a^b f(x)\,dx \quad \iint_D f \quad \iiint_V g \quad \oint_C \mathbf{F} \cdot d\mathbf{r}
$$

$$
\bigcup_{i} A_i \quad \bigcap_{i} B_i \quad \bigoplus_{k} V_k \quad \bigotimes_{k} W_k \quad \bigvee_{j} p_j \quad \bigwedge_{j} q_j \quad \bigsqcup_{n} C_n \quad \biguplus_{m} D_m \quad \bigodot_{l} E_l
$$

### Limits placement

Inline sums put their limits beside: $\sum_{i=1}^n i$; `\limits` and `\nolimits` choose: $\sum\limits_{i=1}^n i$ and $\int\nolimits_0^1 x$.

### Limits

$$
\lim_{x \to 0} \frac{\sin x}{x} = 1 \qquad \limsup_{n \to \infty} a_n \qquad \liminf_{n \to \infty} b_n \qquad \sup_{x \in S} x \qquad \inf_{y} y \qquad \max_{i} c_i \qquad \min_{j} d_j
$$

### Named functions

$\sin \theta$, $\cos \theta$, $\tan \theta$, $\cot \theta$, $\sec \theta$, $\csc \theta$, $\arcsin x$, $\arccos x$, $\arctan x$, $\sinh x$, $\cosh x$, $\tanh x$, $\coth x$, $\exp x$, $\log x$, $\ln x$, $\lg x$, $\det A$, $\dim V$, $\ker f$, $\hom(A, B)$, $\deg p$, $\arg z$, $\gcd(a, b)$, $\Pr(X)$.

### Modular arithmetic

$a \equiv b \pmod{n}$, $a \bmod n$ and $a \equiv b \pod{n}$.

## Delimiters {#base-delimiters}

Delimiters (base TeX).

### Growing with `\left` and `\right`

$$
\left( \frac{a}{b} \right) \quad \left[ \frac{a}{b} \right] \quad \left\{ \frac{a}{b} \right\} \quad \left| \frac{a}{b} \right| \quad \left\| \frac{a}{b} \right\| \quad \left\langle \frac{a}{b} \right\rangle
$$

A one-sided delimiter and `\middle`:

$$
\left. \frac{df}{dx} \right|_{x=0} \qquad \left\{ x \;\middle|\; x > 0 \right\}
$$

### Fixed sizes

$$
\big( \Big( \bigg( \Bigg( x \Bigg) \bigg) \Big) \big) \qquad \bigl[ x \bigr] \qquad \Bigl\{ y \Bigr\}
$$

### Floors, ceilings and others

$\lfloor x \rfloor$, $\lceil y \rceil$, $\langle u, v \rangle$, $\lgroup z \rgroup$, $\lmoustache w \rmoustache$, $\uparrow \Downarrow$ and $\backslash$.

## Fonts, styles and sizes {#base-fonts-and-styles}

Fonts, styles and sizes (base TeX).

### Math alphabets

$\mathrm{Roman}$, $\mathit{Italic}$, $\mathbf{Bold}$, $\mathsf{Sans}$, $\mathtt{Mono}$, $\mathcal{CAL}$, $\mathscr{SCR}$, $\mathbb{RZQ}$, $\mathfrak{Frak}$ and $\mathnormal{x}$.

Old-style switches: ${\rm r}$, ${\it i}$, ${\bf b}$, ${\sf s}$, ${\tt t}$ and ${\cal C}$.

### Math styles

$$
\displaystyle \sum_{i} x_i \quad \textstyle \sum_{i} x_i \quad \scriptstyle \sum_{i} x_i \quad \scriptscriptstyle \sum_{i} x_i
$$

### Sizes

$$
{\tiny a} {\scriptsize b} {\small c} {\normalsize d} {\large e} {\Large f} {\LARGE g} {\huge h} {\Huge i}
$$

### Text in math

$f(x) = 0 \text{ for all } x$, $\mbox{a box}$, $\hbox{an hbox}$ and $\textrm{roman}$ $\textbf{bold}$ $\textit{italic}$ $\textsf{sans}$ $\texttt{mono}$.

## Fractions, roots and scripts {#base-fractions-roots-scripts}

Fractions, roots and scripts (base TeX).

### Fractions

$\frac{a}{b}$, $\frac{1}{1 + \frac{1}{x}}$ and the plain TeX forms ${a \over b}$, ${n \choose k}$, ${a \atop b}$, ${n \brace k}$ and ${n \brack k}$.

$$
\frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}
$$

### Roots

$\sqrt{2}$, $\sqrt[3]{x}$, $\sqrt[n]{1 + x^2}$ and $\root 3 \of {y}$.

### Subscripts, superscripts and primes

$x_i$, $x^2$, $x_i^2$, $x_{i,j}^{(n)}$, $e^{-x^2}$, $f'(x)$, $f''(x)$, $f^{\prime}$, ${}^{14}_{6}C$ and $a_{b_{c_{d}}}$.

### Stacking

$\overset{!}{=}$, $\underset{x \to 0}{\longrightarrow}$, $a \stackrel{\text{def}}{=} b$ and $x \buildrel \Delta \over \longrightarrow y$.

## Letters and symbols {#base-letters-and-symbols}

Letters and symbols (base TeX).

### Greek letters

Lower case: $\alpha \beta \gamma \delta \epsilon \varepsilon \zeta \eta \theta \vartheta \iota \kappa \lambda \mu \nu \xi \pi \varpi \rho \varrho \sigma \varsigma \tau \upsilon \phi \varphi \chi \psi \omega$

Upper case: $\Gamma \Delta \Theta \Lambda \Xi \Pi \Sigma \Upsilon \Phi \Psi \Omega$

### Hebrew and other letters

$\aleph \hbar \imath \jmath \ell \wp \Re \Im \partial \infty$

### Binary operators

$a + b - c \times d \div e \pm f \mp g \cdot h \ast i \star j \circ k \bullet l \oplus m \ominus n \otimes o \oslash p \odot q \cap r \cup s \sqcap t \sqcup u \wedge v \vee w \setminus x \wr y \amalg z \dagger \ddagger$

### Relations

$a < b > c \le d \ge e \ne f \equiv g \sim h \simeq i \approx j \cong k \propto l \prec m \succ n \preceq o \succeq p \ll q \gg r \subset s \supset t \subseteq u \supseteq v \in w \ni x \notin y \mid z \parallel \perp \vdash \dashv \models \asymp \doteq \bowtie$

Negated with `\not`: $a \not= b \not\in C \not\subset D$

### Arrows

$\leftarrow \rightarrow \leftrightarrow \Leftarrow \Rightarrow \Leftrightarrow \uparrow \downarrow \updownarrow \Uparrow \Downarrow \Updownarrow \mapsto \longmapsto \longleftarrow \longrightarrow \Longleftarrow \Longrightarrow \hookleftarrow \hookrightarrow \leftharpoonup \rightharpoondown \rightleftharpoons \nearrow \searrow \swarrow \nwarrow \to \gets \iff$

### Miscellaneous symbols

$\forall x \exists y \neg p \emptyset \nabla \surd \top \bot \angle \triangle \backslash \prime \flat \natural \sharp \clubsuit \diamondsuit \heartsuit \spadesuit \ldots \cdots \vdots \ddots \%\ \$\ \#\ \&\ \_ \{ \}$

## Spacing and layout {#base-spacing-and-layout}

Spacing and layout (base TeX).

### Spaces

$a\,b$ (thin), $a\:b$ (medium), $a\;b$ (thick), $a\ b$ (space), $a\quad b$, $a\qquad b$, $a\!b$ (negative thin), $a\hspace{1em}b$, $a\kern 2mu b$, $a\mkern 18mu b$ and $a\mskip 9mu b$.

### Phantoms and struts

$\sqrt{x} + \sqrt{\vphantom{y}x}$, $a\phantom{bbb}c$, $a\hphantom{bbb}c$, $\smash{\frac{a}{b}}$, $\sqrt{\smash[b]{y}}$, $\sqrt{\mathstrut a}$ and $\sqrt{\strut b}$.

### Overlaps and shifts

$\rlap{/}x$, $\llap{/}y$, $x\raise 1ex {\hbox{up}}$, $x\lower 1ex {\hbox{down}}$ and $\mathrel{\rlap{\,/}=}$.

### Math classes

$a \mathbin{\#} b$, $a \mathrel{\#} b$, $\mathop{\mathrm{op}}_x$, $\mathord{+}$, $\mathopen{(} x \mathclose{)}$, $a \mathpunct{;} b$ and $\mathinner{x}$.

### Line breaks in display math

$$
a = b \\ c = d
$$

With extra space between the lines:

$$
a = b \\[1em] c = d
$$
