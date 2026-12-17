# TeX packages

Each loadable TeX package has a case here, alphabetically; each case's heading
anchor (`{#…}`) is its stable case ID. All of them render in any workspace,
chemistry (`mhchem`) included. Macros defined in one formula apply to later
formulas in the file, so copy a whole case with its definitions. The commands
that need a trusted workspace are in [trusted commands](trusted-commands.md).

## AMS commands and symbols (`ams`) {#ams-commands}

AMS commands and symbols (`ams`).

### Fractions and binomials

$\dfrac{a}{b}$, $\tfrac{c}{d}$, $\binom{n}{k}$, $\dbinom{n}{k}$, $\tbinom{n}{k}$ and $\genfrac{[}{]}{0pt}{}{n}{k}$.

$$
\cfrac{1}{1 + \cfrac{1}{1 + \cfrac{1}{1 + \cdots}}}
$$

### Operators

$\operatorname{lcm}(a, b)$, $\operatorname*{arg\,max}_{x} f(x)$ and, defined once, $\DeclareMathOperator{\Tr}{Tr} \Tr A$.

### Equation tags

$$
E = mc^2 \tag{1.1}
$$

$$
a^2 + b^2 = c^2 \tag*{Pythagoras}
$$

### Stacking

$\sideset{_a^b}{_c^d}\sum$ and $\sideset{}{'}\sum_{n} a_n$.

### Extensible arrows

$A \xrightarrow{f} B$ and $C \xleftarrow[\text{below}]{\text{above}} D$.

### Multiple integrals

$\iiiint h$ and $\idotsint k$.

### Delimiters

$\lvert x \rvert$, $\lVert v \rVert$, $\implies$ and $\impliedby$.

### Limits

$\injlim A$, $\projlim B$, $\varliminf a_n$, $\varlimsup b_n$, $\varinjlim C$ and $\varprojlim D$.

### Accents

$\mathring{A}$

### AMS symbols

$\leqslant \geqslant \lesssim \gtrsim \nleq \ngeq \subsetneq \supsetneq \varnothing \complement \nexists \therefore \because \square \blacksquare \lozenge \checkmark \circledR \maltese \mho \eth \beth \gimel \daleth$

$\leftleftarrows \rightrightarrows \twoheadrightarrow \rightsquigarrow \curvearrowright \circlearrowleft \Lsh \Rsh \upharpoonright \multimap$

$\ltimes \rtimes \boxplus \boxtimes \circledast \dotplus \intercal \barwedge \veebar \centerdot$


## AMS environments (`ams`) {#ams-environments}

AMS environments (`ams`).

### `align`, `align*` and `alignat`

$$
\begin{align}
f(x) &= (x + 1)^2 \\
     &= x^2 + 2x + 1
\end{align}
$$

$$
\begin{align*}
a &= b & c &= d \\
e &= f & g &= h
\end{align*}
$$

$$
\begin{alignat}{2}
x &= y + z & \quad u &= v
\end{alignat}
$$

### `gather`, `split` and `equation*`

$$
\begin{gather}
a = b \\
c = d
\end{gather}
$$

$$
\begin{equation*}
\begin{split}
(a + b)^2 &= a^2 + 2ab + b^2 \\
          &\ge 4ab
\end{split}
\end{equation*}
$$

### `aligned`, `gathered` inside other math

$$
\left\{ \begin{aligned} x + y &= 1 \\ x - y &= 0 \end{aligned} \right.
$$

### `multline` and `flalign`

$$
\begin{multline}
a + b + c + d + e \\
+ f + g + h + i + j
\end{multline}
$$

$$
\begin{flalign}
a &= b & c &= d
\end{flalign}
$$

### Matrices

$$
\begin{matrix} a & b \\ c & d \end{matrix} \quad
\begin{pmatrix} a & b \\ c & d \end{pmatrix} \quad
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \quad
\begin{Bmatrix} x \\ y \end{Bmatrix} \quad
\begin{vmatrix} a & b \\ c & d \end{vmatrix} \quad
\begin{Vmatrix} u \\ v \end{Vmatrix}
$$

Inline, a small matrix: $\left( \begin{smallmatrix} a & b \\ c & d \end{smallmatrix} \right)$.

### `cases`

$$
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}
$$

### Multi-line subscripts

$$
\sum_{\substack{0 \le i \le m \\ 0 < j < n}} P(i, j) \qquad \prod_{\begin{subarray}{l} i \in I \\ j \in J \end{subarray}} a_{ij}
$$

## Commutative diagrams (`amscd`) {#amscd}

Commutative diagrams (`amscd`).

$$
\begin{CD}
A @>f>> B @>g>> C \\
@VhVV @VVkV @VVlV \\
D @>>m> E @>>n> F
\end{CD}
$$

Arrows left and up, an equals sign, a vertical bar and an empty cell:

$$
\begin{CD}
A @<<< B @= C \\
@AAA @| @. \\
D @. E @<<< F
\end{CD}
$$

## Background and padding boxes (`bbox`) {#bbox}

Background and padding boxes (`bbox`).

A background colour: $\bbox[yellow]{x + y}$.

Padding: $\bbox[5px]{E = mc^2}$.

Both, around display math:

$$
\bbox[lightblue,8px]{\frac{a}{b} = c}
$$

With a border style:

$$
\bbox[5px,border:2px solid red]{\int_0^1 f}
$$

## Bold symbols (`boldsymbol`) {#boldsymbol}

Bold symbols (`boldsymbol`).

Bold Greek letters and operators, which `\mathbf` leaves upright or plain: $\boldsymbol{\alpha + \beta}$, $\boldsymbol{\nabla} \cdot \boldsymbol{F}$ and $\boldsymbol{x}^{\boldsymbol{T}}$.

$$
\boldsymbol{\Sigma} = \boldsymbol{U} \boldsymbol{\Lambda} \boldsymbol{U}^{\top}
$$

## Dirac notation and sets (`braket`) {#braket}

Dirac notation and sets (`braket`).

Bras and kets: $\bra{\phi}$, $\ket{\psi}$ and growing ones, $\Bra{\frac{a}{b}}$ and $\Ket{\frac{c}{d}}$.

Inner products and matrix elements:

$$
\braket{\phi | \psi} \qquad \Braket{\phi | \frac{\partial^2}{\partial t^2} | \psi}
$$

Set-builder notation: $\set{x \mid x > 0}$ and $\Set{x \in \mathbb{R} | x^2 < 2}$.

## Cancelling (`cancel`) {#cancel}

Cancelling (`cancel`).

Strikes through math: $\cancel{x}$, $\bcancel{y}$ and $\xcancel{z}$.

$$
\frac{\cancel{3} x}{\cancel{3}} = x \qquad \cancelto{0}{x - x}
$$

## Numbered cases (`cases`) {#cases}

Numbered cases (`cases`).

Each case is a row of its own, written in text mode with math in `$...$`:

$$
\begin{numcases}{|x| =}
x & for $x \ge 0$ \\
-x & for $x < 0$
\end{numcases}
$$

$$
\begin{subnumcases}{f(x) =}
1 & if $x > 0$ \\
0 & otherwise
\end{subnumcases}
$$

## Centred negation (`centernot`) {#centernot}

Centred negation (`centernot`).

A slash through the middle of a long relation: $A \centernot\implies B$ and $a \centernot\longrightarrow b$, where `\not` would sit at the start.

Any symbol over another: $x \centerOver{=}{/} y$.

## Colour (`color`) {#color}

Colour (`color`).

Colour switches and arguments: ${\color{red} x} + y$, $\textcolor{blue}{z}$ and $\color[rgb]{0,0.5,0} w$.

Coloured boxes hold text, with math in `$...$`; the dollar-backtick form keeps those dollars inside the math: $`\colorbox{yellow}{$a + b$}`$ and $`\fcolorbox{red}{yellow}{$c$}`$.

A named colour, defined once and used later in the document: $\definecolor{brand}{RGB}{200,30,90}$ then $\color{brand} v$ and $\textcolor{brand}{u}$.

Other models: $\color[gray]{0.5} g$ and $\color[RGB]{0,128,255} h$.

## Emphasized equations (`empheq`) {#empheq}

Emphasized equations (`empheq`).

A brace on the left of an aligned system:

$$
\begin{empheq}[left=\empheqlbrace]{align}
x + y &= 1 \\
x - y &= 0
\end{empheq}
$$

Text on both sides:

$$
\begin{empheq}[left={f(x) = \empheqlbrace}, right={\empheqrbrace \text{ (piecewise)}}]{align}
&x^2 & x \ge 0 \\
&-x & x < 0
\end{empheq}
$$

## Enclosures (`enclose`) {#enclose}

Enclosures (`enclose`).

$\enclose{circle}{x}$, $\enclose{box}{y}$, $\enclose{roundedbox}{z}$, $\enclose{updiagonalstrike}{a}$, $\enclose{downdiagonalstrike}{b}$, $\enclose{horizontalstrike}{c}$, $\enclose{verticalstrike}{d}$ and $\enclose{updiagonalarrow}{e}$.

Sides: $\enclose{top}{f}$, $\enclose{bottom}{g}$, $\enclose{left}{h}$, $\enclose{right}{i}$ and $\enclose{top,bottom,left,right}{j}$.

Notations: $\enclose{radical}{k}$, $\enclose{actuarial}{n}$, $\enclose{madruwb}{m}$ and $\enclose{phasorangle}{p}$.

Combined, and with attributes:

$$
\enclose{circle,updiagonalstrike}{\frac{a}{b}} \qquad \enclose{horizontalstrike}[mathcolor=red]{x + y}
$$

With `\enclose`'s own geometry options:

$$
\enclose{circle}[data-padding=4, data-thickness=2]{x} \qquad \enclose{updiagonalarrow}[data-arrowhead=2]{y}
$$

Long division:

$$
3 \enclose{longdiv}{1234}
$$

## More extensible arrows (`extpfeil`) {#extpfeil}

More extensible arrows (`extpfeil`).

$A \xtwoheadrightarrow{f} B$, $C \xtwoheadleftarrow{g} D$, $a \xlongequal{\text{def}} b$ and $u \xtofrom{\text{swap}} v$.

A new arrow, defined once and used later in the document: $\Newextarrow{\xRightarrow}{5,10}{0x21D2}$ then $P \xRightarrow{\text{so}} Q$.

## Units (`gensymb`) {#gensymb}

Units (`gensymb`).

$90\degree$, $20\celsius$, $5\,\ohm$, $3\,\micro\text{m}$ and $1\perthousand$.

## Mathematical tools (`mathtools`) {#mathtools}

Mathematical tools (`mathtools`).

### Colon relations

$a \coloneqq b$, $c \eqqcolon d$, $e \Coloneqq f$, $g \dblcolon h$ and $x \approxcolon y$.

### Cases in display style

$$
f(x) = \begin{dcases} \frac{1}{x} & x > 0 \\ 0 & \text{otherwise} \end{dcases}
\qquad
\begin{rcases} a > 0 \\ b > 0 \end{rcases} \implies ab > 0
$$

### Starred matrices with column alignment, and small delimited matrices

$$
\begin{pmatrix*}[r] -1 & 2 \\ 3 & -4 \end{pmatrix*} \qquad \begin{bmatrix*}[l] a & bb \\ ccc & d \end{bmatrix*}
$$

Inline: $\begin{bsmallmatrix} a & b \\ c & d \end{bsmallmatrix}$ and $\begin{psmallmatrix} 1 & 0 \\ 0 & 1 \end{psmallmatrix}$.

### Multi-line equations inside other math

$$
\begin{multlined}
a + b + c + d \\
+ e + f + g
\end{multlined}
$$

$$
\begin{lgathered} a \\ bb \end{lgathered} \qquad \begin{rgathered} a \\ bb \end{rgathered}
$$

### Overlapping and cramped

$\sum_{\mathclap{1 \le i \le n}} x_i$, $\mathllap{/}x$, $\mathrlap{/}y$ and $\cramped{x^2}$.

### Brackets over and under

$$
\overbracket{a + b}^{x} \qquad \underbracket{c + d}_{y}
$$

### Arrows

$A \xleftrightarrow{f} B$, $C \xLeftrightarrow{g} D$, $E \xhookrightarrow{h} F$ and $G \xhookleftarrow{k} H$.

### Prescripts and split fractions

$\prescript{14}{6}{\mathrm{C}}$ and

$$
\frac{\splitfrac{a + b + c}{+ d + e}}{f} \qquad \splitdfrac{x}{y}
$$

### Paired delimiters, defined once and used later in the document

$\DeclarePairedDelimiter{\abs}{\lvert}{\rvert}\DeclarePairedDelimiter{\ceil}{\lceil}{\rceil}$

$\abs{x}$, $\abs*{\frac{a}{b}}$, $\abs[\big]{y}$ and $\ceil{z}$.

### Limits side by side

$$
\adjustlimits\lim_{n \to \infty} \sup_{m \ge n} a_{nm}
$$

### Vertical dots within an alignment

$$
\begin{align*}
a &= b \\
\vdotswithin{=} \\
&= c
\end{align*}
$$

### Tag forms

$$
\newtagform{brackets}{[}{]} \usetagform{brackets} E = mc^2 \tag{2}
$$

### Spread lines

$$
\begin{spreadlines}{1em}
\begin{gathered} a \\ b \end{gathered}
\end{spreadlines}
$$

### Boxes of a set width

$\mathmakebox[4em][r]{x}$ and $\mathmakebox[4em][l]{y}$.

### Parentheses as commands

$\lparen x \rparen$

## Chemistry (`mhchem`) {#mhchem}

Chemistry (`mhchem`).

On by default; a host can leave the `mhchem` package out.

Formulas and charges: $\ce{H2O}$, $\ce{CO2}$, $\ce{SO4^2-}$, $\ce{Ba^2+}$ and $\ce{[Cu(NH3)4]^2+}$.

Reactions:

$$
\ce{2 H2 + O2 ->[\Delta] 2 H2O}
$$

$$
\ce{SO4^2- + Ba^2+ -> BaSO4 v}
$$

$$
\ce{A <=> B} \qquad \ce{C <=>> D} \qquad \ce{E <-> F}
$$

Isotopes and bonds: $\ce{^{227}_{90}Th+}$, $\ce{CH3-CH=CH2}$ and $\ce{HC#CH}$.

Physical units: $\pu{123 kJ/mol}$ and $\pu{1.2e3 m/s}$.

A nested reaction:

$$
\ce{Zn^2+ <=>[+ 2OH-][+ 2H+] Zn(OH)2 v}
$$

## Macros (`newcommand`) {#newcommand}

Macros (`newcommand`).

Definitions are document-wide: a macro defined in one expression works in every later one.

$\newcommand{\R}{\mathbb{R}}\newcommand{\norm}[1]{\left\lVert #1 \right\rVert}$

For every $x \in \R^n$, $\norm{x} \ge 0$.

An optional argument with a default: $\newcommand{\pair}[2][x]{(#1, #2)}$ then $\pair{y}$ and $\pair[a]{b}$.

Redefining a command: $\renewcommand{\epsilon}{\varepsilon}$ then $\epsilon > 0$.

Plain TeX definitions: $\def\half{\frac{1}{2}}$ then $\half$, and $\let\eps\varepsilon$ then $\eps$.

A new environment: $\newenvironment{bracketed}{\left[}{\right]}$ then

$$
\begin{bracketed} \frac{a}{b} \end{bracketed}
$$

## Text symbols (`textcomp`) {#textcomp}

Text symbols (`textcomp`).

Symbols for text mode, inside `\text`: $\text{\textdegree\ \textcelsius}$, $\text{\texteuro\ \textyen\ \textsterling}$, $\text{\textcopyright\ \textregistered\ \texttrademark}$, $\text{\textsection\ \textparagraph\ \textdagger}$ and $\text{\textmu\ \textohm\ \textonehalf}$.

## Text-mode macros (`textmacros`) {#textmacros}

Text-mode macros (`textmacros`).

Without this package `\text` shows its content as written; with it, text mode reads its own macros.

Font changes: $\text{bold \textbf{b}, italic \textit{i}, mono \texttt{t}}$ and $\text{\textsf{sans}, \textrm{roman}, \textup{upright}, \emph{emphasized}}$.

Dashes and quotes: $\text{pages 1--2, a pause---here, ``quoted''}$.

Accents: $\text{caf\'e, na\"ive, h\^otel, se\~nor}$.

Spaces and special characters: $\text{a\quad b\, c}$ and $\text{\$5, 50\%, \& \#1}$.

Sizes: $\text{\Large big \small small}$.

Math inside text, in the dollar-backtick form because the TeX holds dollars: $`\text{if $x > 0$ then $y$}`$.

## Unicode characters (`unicode`) {#unicode}

Unicode characters (`unicode`).

A character by its code point, hexadecimal or decimal: $\unicode{x263A}$, $\unicode{8364}$ and $\unicode{x2665}$.

## Upright Greek (`upgreek`) {#upgreek}

Upright Greek (`upgreek`).

Lower case: $\upalpha \upbeta \upgamma \updelta \upepsilon \uppi \upmu \upomega$.

Upper case: $\Upgamma \Updelta \Uptheta \Uppi \Upsigma \Upomega$.

In units: $5\,\upmu\text{m}$.

## Verbatim (`verb`) {#verb}

Verbatim (`verb`).

TeX shown as written: $\verb|\frac{a}{b}|$, $\verb!x_1 & y!$ and, in the dollar-backtick form because the TeX holds dollars, $`\text{code: }\verb+$x$+`$.
