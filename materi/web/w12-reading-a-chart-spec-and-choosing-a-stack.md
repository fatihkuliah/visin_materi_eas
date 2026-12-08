# Reading a Chart Spec and Choosing a Stack · EA234506 Week 12

Sumber: https://giga-iv.github.io/course/lectures/w12-reading-a-chart-spec-and-choosing-a-stack/index.html

[Skip to the lecture](https://giga-iv.github.io/course/lectures/w12-reading-a-chart-spec-and-choosing-a-stack/index.html#hook)

\[Deskripsi visual: Back to the EA234506 course index\]

[![GIGA](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EA234506  
Information Visualization · GIGA](https://giga-iv.github.io/course/index.html "Back to the course index")What breaks first

Lab theme

\[Deskripsi visual: Sections\]

\[Deskripsi visual: Cover\]

Information Visualization · EA234506Week 12 of 16 · two mini-lectures, 11 and 8 minutes

# A spec is what you wrote, not what you meant

The modern visualisation toolchain. Last week you wrote a chart in words so that a team who never saw it could draw it. This week the words are code, and you do the reverse: someone hands you a few lines of text, and you have to say what picture they will draw. Then you choose a stack for your own final project from three facts: how big the data is, what the viewer must do, and where it runs.

Begin the lectureScroll at your own pace, the page holds your place.

\[Deskripsi visual: Gi\]

\[Grafik/SVG — label: ?\]

Gi

\[Deskripsi visual: Ga\]

Ga

Gi asks the questions you are probably about to ask. Ga answers them.

\[Deskripsi visual: Contents\]

What we cover

1.  01Why it matters
2.  02Gi's question
3.  03Four slots of a spec
4.  04Reading one spec aloud
5.  05One small word: field type
6.  06Who draws the shapes?
7.  07What breaks first
8.  08Can someone else get it again?
9.  09How the morning uses it
10.  10Your call
11.  11Resolution
12.  12Reflection
13.  13Three things to carry forward

Outcome (CPMK 4, Sub-CPMK 1): _Select and justify a visualisation technology stack for a given data scale, task and platform._ Session: Wednesday 18 November 2026, in the classroom. Reading: Mini-lecture A, _Reading a Chart Spec_, and Mini-lecture B, _Scale and Reproducibility_. Carries forward from Weeks 02 and 03 (the perceptual criteria for judging a chart) and Week 11 (a chart described in words so that a team who never saw it can draw it).

\[Deskripsi visual: Why it matters\]

## A chart is a recipe, and the recipe has limits

Three numbers frame the session: the point where a declarative _\[Glosarium — Declarative (deklaratif): Describing what chart you want, and letting the library decide how to draw it. Bahasa Indonesia: deklaratif.\]_ tool stops by default, what a GPU _\[Glosarium — GPU (kartu grafis): The graphics processor; it draws very many marks in parallel. Bahasa Indonesia: kartu grafis.\]_ framework draws in a browser, and what another person needs in order to get your chart again. None is a measurement from this course. Each is a constraint you will design against when you write your stack choice.

> **\[Interaktif — klik "declarative"\]**
> 
> tool stops by default, what a GPU framework draws in a browser, and what another person needs in order to get your chart again. None is a measurement from this course. Each is a constraint you will design against when you write your stack choice.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Three numbers frame the session: the point where a declarative tool stops by default, what a GPU framework draws in a browser, and what another person needs in order to get your chart again. None is a measurement from this course. Each is a constraint you will design against when you write your stack choice.
> 
> 4949

5000

Rows before Altair raises MaxRowsError

By default Altair puts the data inside the chart spec and sends it to the browser, so above this it raises MaxRowsError. Source: Altair documentation, "Large Datasets".

2 million

Points in the Deck.gl demonstration

The original announcement showed two million points on a map, drawn in a browser by a GPU framework. Source: Uber Engineering (2016).

4

Things a reproducible pipeline carries

Data, code, versions and one command to run it. Source: Mini-lecture B, section 3. A count from the course reading, not a measurement.

\[Deskripsi visual: Gi's question\]

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

Last week I wrote a chart in words so that a team who never saw it could draw it. This week someone hands me a few lines of text and says it is a chart. How do I know which picture it will draw?

\[Deskripsi visual: ga, thinking\]

Ga

A chart spec is a short recipe. Any tool that can read the recipe will draw the same picture. If one line of the recipe is wrong, the picture is wrong, and no error message will tell you.

\[Deskripsi visual: gi, thinking\]

Gi

And if the picture is right, but the data is two million rows? Or my teammate cannot run it on another computer?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

Those are the other two questions: how much data decides the tool, and what a chart must carry so that someone else can get it again. The recipe comes first. Then you choose a stack, from three facts, by next Tuesday.

That last sentence of the claim is the reason this skill matters now. In Week 13 you will ask an AI tool to write chart specs from a sentence in plain language. The tool will return something that runs and looks like a chart. Whether it is the chart you asked for depends on a handful of small words in the spec: the mark, the field type, the aggregate, the scale. A reader who cannot read those words cannot catch the mistake.

\[Deskripsi visual: Four slots of a spec\]

## Four slots to read a spec

The idea that a chart can be described by a small set of parts is older than the web. In 1999 the statistician Leland Wilkinson published a book called _The Grammar of Graphics_. His argument was that charts are not a fixed menu of types (bar chart, pie chart, scatter plot) but combinations of a few independent parts, in the way sentences are combinations of words. A bar chart and a scatter plot differ in one part, the mark _\[Glosarium — Mark (tanda grafis): The shape drawn for each row of data: bar, point, line, area. Bahasa Indonesia: mark, tanda grafis.\]_ .

> **\[Interaktif — klik "mark"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The idea that a chart can be described by a small set of parts is older than the web. In 1999 the statistician Leland Wilkinson published a book called The Grammar of Graphics. His argument was that charts are not a fixed menu of types (bar chart, pie chart, scatter plot) but combinations of a few independent parts, in the way sentences are combinations of words. A bar chart and a scatter plot differ in one part, the mark.

A chart is **data**, plus a mark, plus encodings _\[Glosarium — Encoding (pengodean): The link from a data field to a visual channel such as x, y, colour or size. Bahasa Indonesia: pengodean.\]_ (x, y, colour, size), plus the scales _\[Glosarium — Scale (skala): The rule that turns a data value into a position or a colour. Bahasa Indonesia: skala.\]_ that turn values into positions and colours. That is the grammar of graphics _\[Glosarium — Grammar of graphics (tata bahasa grafik): The idea that a chart is built from independent parts: data, mark, encodings, scales. Bahasa Indonesia: tata bahasa grafik.\]_ . A spec _\[Glosarium — Spec (spesifikasi): A short text that lists the parts of a chart so that a library can draw it. Bahasa Indonesia: spesifikasi.\]_ lists those parts in words. A library _\[Glosarium — Library (pustaka): Code written by others that you call to draw the chart. Bahasa Indonesia: pustaka.\]_ reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.

> **\[Interaktif — klik "spec"\]**
> 
> lists those parts in words. A library reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.

> **\[Interaktif — klik "grammar of graphics"\]**
> 
> . A spec lists those parts in words. A library reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.

> **\[Interaktif — klik "scales"\]**
> 
> that turn values into positions and colours. That is the grammar of graphics. A spec lists those parts in words. A library reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.

> **\[Interaktif — klik "encodings"\]**
> 
> (x, y, colour, size), plus the scales that turn values into positions and colours. That is the grammar of graphics. A spec lists those parts in words. A library reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A chart is data, plus a mark, plus encodings (x, y, colour, size), plus the scales that turn values into positions and colours. That is the grammar of graphics. A spec lists those parts in words. A library reads the spec and draws. Today you sort what you read into four slots. Each slot can be misread on its own, which is why each has its own tick or cross.

\[Deskripsi visual: The model spec as JSON: six data rows, mark point, x hours quantitative, y score quantitative, color course nominal.\]

{

  "data": { "values": \[

    { "hours": 2, "score": 55, "course": "IF" },

    { "hours": 4, "score": 62, "course": "IF" },

    { "hours": 6, "score": 74, "course": "IF" },

    { "hours": 3, "score": 48, "course": "SI" },

    { "hours": 5, "score": 60, "course": "SI" },

    { "hours": 8, "score": 79, "course": "SI" }

  \] },

  "mark": "point",MARK

  "encoding": {

    "x": { "field": "hours", "type": "quantitative" },X

    "y": { "field": "score", "type": "quantitative" },Y

    "color": { "field": "course", "type": "nominal" }EXTRA

  }

}

The recipe

"mark": "point"

\[Grafik/SVG: Six rows drawn as six dots: hours on x, score on y. — label: 0 · 2 · 4 · 6 · 8 · 10 · 0 · 50 · 100 · hours · score\]

"mark": "bar"

\[Grafik/SVG: The same six rows drawn as six bars. — label: 0 · 2 · 4 · 6 · 8 · 10 · 0 · 50 · 100 · hours · score\]

1 · MARK

\[Grafik/SVG: Two number lines for the same six hours values: on a quantitative ruler the dots sit at 2, 3, 4, 5, 6 and 8 with a gap before 8; on a nominal list each value gets an equal slot. — label: QUANTITATIVE: A RULER · 0 · 2 · 4 · 6 · 8 · 10 · NOMINAL: A LIST OF LABELS · 2 · 3 · 4 · 5 · 6 · 8\]

2 · X

No aggregate: six rows, six dots

\[Grafik/SVG: Six dots, one per row, each at its own height. — label: 0 · 2 · 4 · 6 · 8 · 10 · 0 · 50 · 100 · hours · score\]

aggregate: mean, grouped by course

\[Grafik/SVG: Two bars, one per course: the mean score of IF is about 63.7 and of SI about 62.3. — label: 0 · 50 · 100 · mean of score · 63.7 · IF · 62.3 · SI\]

3 · Y

"course" as nominal: two colours, two shapes

\[Grafik/SVG: Six dots in two colours and two shapes, IF as circles and SI as squares, with a legend of two entries. — label: 0 · 2 · 4 · 6 · 8 · 10 · 0 · 50 · 100 · hours · score · IF · SI\]

The legend is where this slot is read.

4 · EXTRA

Slot by slot

### The recipe

A spec is a short recipe. Any tool that can read the recipe will draw the same picture. If one line of the recipe is wrong, the picture is wrong, and no error message will tell you.

### MARK

What shape is drawn for each row of data: a bar, a point, a line, an area, a rectangle? This spec says "mark": "point", so each row is one dot. Change that one word to "bar" and the same six rows draw six bars.

### X

What does the horizontal position show, and what type is that field? Type decides whether the axis is a ruler (quantitative or temporal) or a list of labels (nominal or ordinal), and in what order the labels run.

### Y

What does the vertical position show, and is the value raw, or summed, averaged or counted first? Is the axis scale linear or something else? Here there is no aggregate, so each row is its own dot at its own height.

### EXTRA

Everything else: colour, size, stacking, binning, layers, scale choices, a second axis. This is where most surprises hide. Here, colour shows course, type nominal: two separate colours and a legend with two entries.

Figures drawn for this page from the model spec in Mini-lecture A. The six rows are invented for teaching, as the reading says. The two means in the Y step (about 63.7 for IF, about 62.3 for SI) are computed here from those six rows, they are not in the reading. IF is drawn as a circle and SI as a square, so colour is never the only carrier of meaning.

\[Deskripsi visual: Reading one spec aloud\]

## Reading one spec aloud

In class the lecturer reads one short spec aloud and fills the four slots on screen, including one wrong first try said aloud. The spec is the model above, written so that it matches none of the ten Round 1 specs. The data are invented for teaching. The think-aloud goes in this order, using the same sentence frame you will use in Round 1: _“The mark is \_\_\_. The x axis shows \_\_\_ (type \_\_\_). The y axis shows \_\_\_ (aggregate \_\_\_).”_

1.  1 · MARK · a wrong first try
    
    “My first answer for MARK was bar, because I saw the word score and thought of a score chart. Too fast. The spec says mark: point. So each row is one dot.”
    
    The habit being modelled: say what you first thought, then say which line of the spec corrected you.
    
2.  2 · X
    
    “The x axis shows hours, type quantitative. So it is a ruler, not a list of labels.”
    
3.  3 · Y
    
    “The y axis shows score, type quantitative, and there is no aggregate. So each row is its own dot at its own height. Six rows, six dots.”
    
4.  4 · EXTRA
    
    “Colour shows course, type nominal. So two separate colours, IF and SI, and a legend with two entries.”
    

Then the prediction in one sentence: _“The chart will show six dots, two colours, rising from left to right. I am least sure about whether the two courses overlap.”_

In class · core 1

A chart is a recipe

A chart is **data**, plus a **mark**, plus **encodings** (x, y, colour, size), plus the **scales** that turn values into positions and colours. That is the **grammar of graphics**.

A **spec** lists those parts in words. A **library** reads the spec and draws.

Every field in a spec has a **type**: _nominal_ (names), _ordinal_ (ordered names), _quantitative_ (numbers), _temporal_ (dates). **The type changes the picture.**

Today you learn to read four slots: **MARK, X, Y, EXTRA.**

\[Deskripsi visual: One small word: field type\]

## One small word changes the picture

A field is a column of the data table. Its type _\[Glosarium — Field type (tipe field): Nominal, ordinal, quantitative or temporal. It changes how the field is drawn. Bahasa Indonesia: tipe (field).\]_ tells the library how to treat the values, and the library will draw different things for the same numbers depending on the type.

> **\[Interaktif — klik "type"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A field is a column of the data table. Its type tells the library how to treat the values, and the library will draw different things for the same numbers depending on the type.

-   Nominal _\[Glosarium — Nominal: Names with no order.\]_ means names with no order: course names, provinces, clusters labelled 1, 2, 3. A nominal x axis shows one slot per name. Colour for a nominal field uses separate hues.

> **\[Interaktif — klik "Nominal"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Nominal means names with no order: course names, provinces, clusters labelled 1, 2, 3. A nominal x axis shows one slot per name. Colour for a nominal field uses separate hues.

-   Ordinal _\[Glosarium — Ordinal: Names with an order.\]_ means names with an order, such as small, medium, large. Slots are shown in that order, and colour usually runs from light to dark.

> **\[Interaktif — klik "Ordinal"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Ordinal means names with an order, such as small, medium, large. Slots are shown in that order, and colour usually runs from light to dark.

-   Quantitative _\[Glosarium — Quantitative (kuantitatif): Numbers that can be compared and added. Bahasa Indonesia: kuantitatif.\]_ means numbers you can add and compare. A quantitative axis is a ruler. A quantitative colour scale is a smooth gradient.

> **\[Interaktif — klik "Quantitative"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Quantitative means numbers you can add and compare. A quantitative axis is a ruler. A quantitative colour scale is a smooth gradient.

-   Temporal _\[Glosarium — Temporal: Dates and times.\]_ means dates and times. A temporal axis is a ruler in calendar time.

> **\[Interaktif — klik "Temporal"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Temporal means dates and times. A temporal axis is a ruler in calendar time.

If month names are typed as nominal and nobody gave the library an order, the library will usually sort them alphabetically, and April comes before January. When the spec gives an explicit order, `"sort": ["Jan","Feb","Mar","Apr","May","Jun"]`, the calendar order is shown.

Neither of those is a bug in the library. The library did what the spec said. This is the central lesson of the whole morning: **a spec is not what you meant, it is what you wrote.**

Jan12

Feb15

Mar14

Apr18

May21

Jun19

Months with an explicit sort: Jan to Jun, in calendar order. The six values are invented for teaching in the reading.

Apr18

Feb15

Jan12

Jun19

Mar14

May21

The same six numbers typed nominal with no sort given: Apr, Feb, Jan, Jun, Mar, May. Same data, different picture, and no error message.

### The same trap with numbers used as names

If the numbers 1, 2 and 3 identify three clusters and you mark the field as quantitative, the library will draw a smooth gradient from light to dark, and a reader will think cluster 2 is “in between” clusters 1 and 3. If you mark the field as nominal, you get three separate colours.

cluster typed nominal

\[Grafik/SVG: Six points in three separate colours and shapes, one for each of clusters 1, 2 and 3. — label: 1 · 2 · 3\]

Three separate colours and three shapes. Three groups.

cluster typed quantitative

\[Grafik/SVG: Six points shaded in one smooth light to dark gradient by cluster number 1, 2 and 3. — label: cluster · 1 · 2 · 3\]

One smooth gradient. Cluster 2 now looks "in between" clusters 1 and 3.

Figures drawn for this page from the six invented cluster points in the reading’s build brief. Clusters are also told apart by shape, so colour is not the only carrier.

\[Deskripsi visual: Who draws the shapes?\]

## Who draws the shapes?

Declarative _\[Glosarium — Declarative (deklaratif): Describing what chart you want, and letting the library decide how to draw it. Bahasa Indonesia: deklaratif.\]_ means you describe what you want and the library works out how to draw it. You say “put hours on x, score on y, colour by course, draw points,” and the library chooses the axis range, the tick marks, the legend and the colours. Vega-Lite, Observable Plot and Altair are declarative. The price of this convenience is that you only get what the library’s grammar can express.

> **\[Interaktif — klik "Declarative"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Declarative means you describe what you want and the library works out how to draw it. You say “put hours on x, score on y, colour by course, draw points,” and the library chooses the axis range, the tick marks, the legend and the colours. Vega-Lite, Observable Plot and Altair are declarative. The price of this convenience is that you only get what the library’s grammar can express.

Imperative _\[Glosarium — Imperative (imperatif): Writing the drawing steps yourself, one shape at a time. Bahasa Indonesia: imperatif.\]_ means you write the steps yourself. D3 is the standard example. D3 does not draw charts. It gives you tools (scales, axes, shape generators, ways to join data to page elements) and you assemble the chart one shape at a time. The price is more code and more care. The reward is that you can draw anything you can imagine, including shapes no library has.

> **\[Interaktif — klik "Imperative"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Imperative means you write the steps yourself. D3 is the standard example. D3 does not draw charts. It gives you tools (scales, axes, shape generators, ways to join data to page elements) and you assemble the chart one shape at a time. The price is more code and more care. The reward is that you can draw anything you can imagine, including shapes no library has.

\[Deskripsi visual: The same scatter plot in four tools\]

Observable PlotAltairVega-LiteD3

> **\[Interaktif — klik "D3"\]**
> 
> HOW: YOU DRAW EVERY SHAPE
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> WHAT: YOU DESCRIBE THE CHART

> **\[Interaktif — klik "Vega-Lite"\]**
> 
> A small JSON object. This is the spec from the model above.

> **\[Interaktif — klik "Altair"\]**
> 
> Python. It writes the Vega-Lite spec for you.
> 
> alt.Chart(df).mark\_point().encode(x="hours", y="score", color="course")
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> JavaScript. One function call whose arguments name the data, the mark and the channels.
> 
> Plot.dot(data, { x: "hours", y: "score", stroke: "course" }).plot()

How: you draw every shapeThe scales, the dots and the join written out. Axes and legend would need more lines.

\[Deskripsi visual: D3 code\]

const x = d3.scaleLinear(\[0, 10\], \[40, 360\]);
const y = d3.scaleLinear(\[0, 100\], \[260, 20\]);
svg.selectAll("circle").data(data).join("circle")
  .attr("cx", d => x(d.hours))
  .attr("cy", d => y(d.score))
  .attr("r", 4);

The same scatter plot in four tools, shortened to the essential lines, as in the reading. The first three say what. The fourth says how. The Observable team describes the relationship between its tools in a similar way: Plot is meant for quick exploratory charts, and D3 remains the tool for custom explanatory graphics (Observable, 2021).

A useful rule for the rest of the morning: **choose the highest-level tool that can draw the chart you need.** Start declarative. Move to D3 only when the chart you need has a shape or an interaction that the grammar cannot express. Move to a GPU library only when the amount of data forces it.

In class · core 2

Declarative against imperative

**Declarative** (Observable Plot, Vega-Lite, Altair): you describe the chart, the library draws it. Fast to write, easy to read, limited to what the grammar can say.

**Imperative** (D3): you draw every shape yourself. Slow to write, nothing is off limits.

**Altair writes Vega-Lite for you.** Reading a Vega-Lite spec is therefore the skill that carries across all three declarative tools.

Class vote: _“You need a custom shape that no library has. 1: Vega-Lite. 2: D3.”_ The answer is 2.

\[Deskripsi visual: What breaks first\]

## What breaks first when the data grows

The rule so far has one more condition. **The tool you choose must still work when the data is the size your project actually has.** A chart tool draws marks, and the number it can draw comfortably depends on how it draws them. There are three main ways a browser can put a mark on the screen.

-   SVG _\[Glosarium — SVG: A way of drawing where every mark is a separate page element.\]_
    
    Every mark is its own element in the page. This is what D3 normally produces. Each element can be styled, read by a screen reader and clicked on, which is a real advantage. The cost is that the browser has to keep track of every element, so the page becomes slower as the number of marks grows.
    

> **\[Interaktif — klik "SVG"\]**
> 
> A WAY OF DRAWING WHERE EVERY MARK IS A SEPARATE PAGE ELEMENT.

-   Canvas _\[Glosarium — Canvas: A way of drawing where marks are painted as pixels on one surface.\]_
    
    The library paints pixels into one drawing surface. There is no element per mark, so it copes with many more marks than SVG. The price is that individual marks are no longer separate objects: the library has to work out for itself which mark the pointer is over.
    

> **\[Interaktif — klik "Canvas"\]**
> 
> CANVAS
> 
> A WAY OF DRAWING WHERE MARKS ARE PAINTED AS PIXELS ON ONE SURFACE.

-   GPU rendering (WebGL _\[Glosarium — WebGL: The established browser interface to the GPU.\]_ and WebGPU _\[Glosarium — WebGPU: The newer browser interface to the GPU, now in major browsers.\]_ )
    
    The marks are sent to the graphics card, which draws a very large number of them in parallel. This is how libraries such as Deck.gl and regl-scatterplot show millions of points. The price is a more specialised tool and a steeper learning curve.
    

> **\[Interaktif — klik "WebGPU"\]**
> 
> AND WebGPU
> 
> WEBGPU
> 
> THE NEWER BROWSER INTERFACE TO THE GPU, NOW IN MAJOR BROWSERS.

> **\[Interaktif — klik "WebGL"\]**
> 
> GPU RENDERING (WebGL
> 
> WEBGL
> 
> THE ESTABLISHED BROWSER INTERFACE TO THE GPU.
> 
> AND WebGPU)
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> GPU RENDERING (WebGL AND WebGPU)

The exact number at which one method stops being comfortable depends on the device, the browser and the chart, so **this page gives no universal threshold.** When your project needs one, take it from the library’s documentation or measure it on your own data, and write the figure in your `STACK.md`. Try it on your own device:

\[Deskripsi visual: How to draw the dots\]

SVG: one element per dotCanvas: one surface of pixelsCounts per cell

> **\[Interaktif — klik "Counts per cell"\]**
> 
> Time to draw: 23 ms, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: 325.

> **\[Interaktif — klik "Canvas: one surface of pixels"\]**
> 
> Time to draw: 22 ms, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: 1.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Time to draw: 11 ms, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: 501.

Number of dots: **10,000**

> **\[Interaktif — klik "slider = 5100"\]**
> 
> Number of dots: 5,100
> 
> 86
> 
> 103
> 
> 134
> 
> 57
> 
> Time to draw: 30 ms, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: 507.

> **\[Interaktif — klik "slider = 200"\]**
> 
> Number of dots: 200
> 
> Time to draw: 25 ms, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: 205.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Number of dots: 500

\[Deskripsi visual: A grid of cells. Each cell shows the count of dots that fall in it, and darker cells hold more dots.\]

\[Grafik/SVG — label: 2 · 5 · 3 · 5 · 4 · 1 · 1 · 2 · 2 · 3 · 3 · 1 · 2 · 8 · 11 · 21 · 15 · 22 · 24 · 11 · 5 · 9 · 2 · 6 · 17 · 31 · 53 · 47 · 26 · 14 · 2 · 3 · 9 · 19 · 27 · 39 · 55 · 49 · 54 · 24 · 22 · 6 · 1 · 19 · 71 · 152 · 169 · 153 · 105 · 39 · 7 · 1 · 2 · 5 · 23 · 39 · 66 · 85 · 92 · 88 · 73 · 54 · 22 · 22 · 3 · 11 · 6 · 38 · 101 · 201 · 273 · 261 · 141 · 62 · 11 · 3 · 10 · 29 · 43 · 68 · 93 · 131 · 98 · 116 · 55 · 46 · 25 · 20 · 20 · 16 · 37 · 85 · 200 · 223 · 223 · 143 · 62 · 11 · 1 · 6 · 28 · 43 · 81 · 83 · 120 · 122 · 105 · 64 · 40 · 32 · 21 · 21 · 30 · 60 · 80 · 122 · 136 · 117 · 68 · 20 · 10 · 5 · 19 · 42 · 44 · 68 · 80 · 77 · 76 · 59 · 38 · 37 · 22 · 51 · 68 · 92 · 70 · 75 · 56 · 31 · 27 · 9 · 4 · 2 · 1 · 3 · 13 · 29 · 41 · 44 · 54 · 47 · 26 · 32 · 22 · 34 · 42 · 47 · 61 · 76 · 89 · 51 · 58 · 24 · 26 · 13 · 7 · 2 · 4 · 7 · 9 · 11 · 20 · 12 · 19 · 17 · 17 · 26 · 44 · 50 · 71 · 68 · 70 · 76 · 56 · 40 · 21 · 17 · 8 · 1 · 9 · 4 · 4 · 6 · 7 · 2 · 17 · 25 · 33 · 53 · 47 · 68 · 56 · 71 · 47 · 35 · 20 · 5 · 3 · 3 · 1 · 1 · 2 · 7 · 15 · 20 · 29 · 31 · 47 · 42 · 46 · 26 · 18 · 16 · 10 · 6 · 1 · 1 · 8 · 14 · 23 · 27 · 23 · 25 · 31 · 20 · 22 · 15 · 8 · 4 · 2 · 1 · 1 · 4 · 5 · 13 · 10 · 10 · 20 · 16 · 10 · 8 · 11 · 4 · 2 · 1 · 2 · 1 · 2 · 5 · 5 · 9 · 5 · 4 · 2 · 1 · 4 · 1 · 1\]

Time to draw: **18 ms**, on your device, now (one reading, it varies from run to run). Elements the drawing adds to the page: **539**.

MaxRowsError: this DataFrame has more than 5000 rows.

This illustrates the message Altair raises. It is not a live Altair run, and this demo is not Altair. The three ways out are in the list below.

The dots are generated randomly in this browser. GPU libraries go further than SVG or canvas, and the exact limits depend on the device, so this page draws no GPU version and states no threshold. Move the slider and find the slow point on your own machine.

### Altair has a default row limit

By default Altair puts the data inside the chart spec and sends it to the browser. To protect the browser, it raises a MaxRowsError _\[Glosarium — MaxRowsError (galat batas baris): The Altair error raised above 5,000 rows by default. Bahasa Indonesia: galat batas baris.\]_ when a DataFrame has more than 5,000 rows. The documentation lists the options (Altair documentation, “Large Datasets”):

> **\[Interaktif — klik "MaxRowsError"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> By default Altair puts the data inside the chart spec and sends it to the browser. To protect the browser, it raises a MaxRowsError when a DataFrame has more than 5,000 rows. The documentation lists the options (Altair documentation, “Large Datasets”):

1.  aggregate or sample _\[Glosarium — Sample (sampel): Drawing only a part of the rows. Bahasa Indonesia: sampel.\]_ the data before plotting,

> **\[Interaktif — klik "sample"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> aggregate or sample the data before plotting,

3.  write the data to a file and let the chart point to that file, or
4.  use the VegaFusion _\[Glosarium — VegaFusion: An Altair data transformer that does data work in Python before the spec is built.\]_ data transformer, which does the data work in Python before the spec is built.

> **\[Interaktif — klik "VegaFusion"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> use the VegaFusion data transformer, which does the data work in Python before the spec is built.

The error is not a failure. It is a warning that you are sending too much data to the browser in one go.

### Deck.gl is built for very large data

Deck.gl is a WebGL-powered framework designed for exploring and visualising large data sets. Its original announcement described high-performance rendering of millions of points or vertices and showed a demonstration with two million points on a map (Uber Engineering, 2016). Its current versions build on a rendering layer called luma.gl, which supports WebGL2 and is being extended to WebGPU (deck.gl release notes, v9).

### The first question is not “which GPU library?”

The most useful lesson about scale is that a large dataset is often not a large chart. A chart of two million taxi trips does not need two million marks if the question is “where are pick-ups densest?” You can aggregate _\[Glosarium — Aggregate (agregat): A summary computed before drawing, such as sum, mean or count. Bahasa Indonesia: agregat.\]_ first: count the trips in each map cell, and draw a few thousand cells. Aggregating before drawing is cheaper, and often a better chart, because the viewer sees the pattern instead of a cloud of overlapping dots. Move to a GPU library when the task really needs every individual mark, or when you need to zoom and filter the full data live.

> **\[Interaktif — klik "aggregate"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The most useful lesson about scale is that a large dataset is often not a large chart. A chart of two million taxi trips does not need two million marks if the question is “where are pick-ups densest?” You can aggregate first: count the trips in each map cell, and draw a few thousand cells. Aggregating before drawing is cheaper, and often a better chart, because the viewer sees the pattern instead of a cloud of overlapping dots. Move to a GPU library when the task really needs every individual mark, or when you need to zoom and filter the full data live.

You can see the same move in the demonstration above: choose “Counts per cell” and the same dots become a grid of counts.

### WebGPU in one paragraph

WebGPU is the newer interface that lets a web page use the graphics card. As of November 2026 it works in current Chrome and Edge, in Firefox 141 on Windows (with Apple-silicon macOS support in later versions), and in Safari 26 on macOS, iOS and iPadOS, while Linux and Android support is still in progress for Firefox (web.dev, “WebGPU is now supported in major browsers”). The consequence for a stack choice is the platform question: if your viewers use a phone or a kiosk browser you do not control, check the browser first, and keep the WebGL fallback in mind.

WebGPU support, as checked on 17 November 2026 in the lesson plan. Source: web.dev. Check your viewer’s device.

Browser

Support

Chrome and Edge

Version 113

Firefox

Version 141 on Windows; 145 on Apple-silicon macOS. Linux and Android still in progress.

Safari

Version 26 on macOS, iOS and iPadOS

In class · core 3

Scale decides the tool

**SVG:** one element per mark. Easy to style and click. Slows down as marks grow.

**Canvas:** one surface of pixels. Handles more marks, loses per-mark objects.

**GPU (WebGL, WebGPU):** the graphics card draws the marks. Deck.gl and regl-scatterplot show millions of points.

**Altair stops at 5,000 rows by default** and says so with `MaxRowsError`. Past that: aggregate or sample first, point to a file, or use VegaFusion.

**A large data set is not always a large chart.** Aggregate before you reach for the GPU.

Class vote: _“Two million points on a map, in a browser. 1: Vega-Lite. 2: Deck.gl.”_ The answer is 2.

\[Deskripsi visual: Can someone else get it again?\]

## Can someone else get the same chart?

A chart that only works on your laptop, today, with the packages you happened to install last month, is not finished. Your final project is assessed and demonstrated by other people. A teammate, a marker or you yourself in four months will need to run it again. Reproducible _\[Glosarium — Reproducible (dapat direproduksi): Another person can get the same result by following your instructions. Bahasa Indonesia: dapat direproduksi.\]_ here means: another person, on another computer, can get the same chart from your repository by following your instructions. A reproducible pipeline _\[Glosarium — Pipeline (alur kerja): The steps from data to final chart. Bahasa Indonesia: alur kerja.\]_ carries four things.

> **\[Interaktif — klik "Reproducible"\]**
> 
> here means: another person, on another computer, can get the same chart from your repository by following your instructions. A reproducible pipeline carries four things.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A chart that only works on your laptop, today, with the packages you happened to install last month, is not finished. Your final project is assessed and demonstrated by other people. A teammate, a marker or you yourself in four months will need to run it again. Reproducible here means: another person, on another computer, can get the same chart from your repository by following your instructions. A reproducible pipeline carries four things.

1.  1 · DATA
    
    The data, or a clear way to get it. If the data cannot be shared, a small sample file, and a note on where the full data lives.
    
2.  2 · CODE
    
    The code, in version control, so that every change has a record.
    
3.  3 · VERSIONS
    
    Libraries change. A chart that was correct with one version of a library can look different, or fail, with another. A file that records the exact versions you used (for example requirements.txt for Python or a lock file such as package-lock.json for JavaScript) removes this problem.
    
4.  4 · ONE COMMAND
    
    One command to run it, written in the README. If a newcomer needs to guess the order of the steps, the pipeline is not reproducible yet.
    

### Notebooks: what they give and what they hide

A Jupyter notebook or an Observable notebook is excellent for exploring and for explaining. It shows code, result and commentary together. The risk is hidden state _\[Glosarium — Hidden state (status tersembunyi): Something a notebook remembers that is not visible in its cells. Bahasa Indonesia: status tersembunyi.\]_ . In a notebook, cells can be run in any order, and a cell can depend on a variable that was set by a cell you later deleted. The notebook on your screen may then show a chart that a fresh run from top to bottom would not produce. A simple test of reproducibility is to restart the kernel, run all cells in order, and see whether the same chart appears.

> **\[Interaktif — klik "hidden state"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A Jupyter notebook or an Observable notebook is excellent for exploring and for explaining. It shows code, result and commentary together. The risk is hidden state. In a notebook, cells can be run in any order, and a cell can depend on a variable that was set by a cell you later deleted. The notebook on your screen may then show a chart that a fresh run from top to bottom would not produce. A simple test of reproducibility is to restart the kernel, run all cells in order, and see whether the same chart appears.

A notebook alone is therefore not a reproducible pipeline. A notebook plus the four items above can be.

### What this means for the smoke test

This morning’s last hands-on step is a small pipeline in miniature, a smoke test _\[Glosarium — Smoke test (uji awal): A quick check that the basic path works: one chart, one command. Bahasa Indonesia: uji awal.\]_ . You open your repository, draw one chart from your own data with the stack you chose, and write a short `STACK.md` that names the stack, the reason (three lines), the limit (one line), the one command to run it, and the versions. Then you commit it with a message that begins “Stack v1:”. Your `STACK.md` is the first page of Checkpoint 2.

> **\[Interaktif — klik "smoke test"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> This morning’s last hands-on step is a small pipeline in miniature, a smoke test. You open your repository, draw one chart from your own data with the stack you chose, and write a short STACK.md that names the stack, the reason (three lines), the limit (one line), the one command to run it, and the versions. Then you commit it with a message that begins “Stack v1:”. Your STACK.md is the first page of Checkpoint 2.

In class · core 4

A reproducible pipeline

Another person can get your chart again if the repository carries four things: **DATA** (or a way to get it), **CODE**, **VERSIONS**, and **ONE COMMAND** that runs it.

A notebook shows the result but can hide the order of the cells. **Restart and run all** is the test.

Class vote: _“Your repository has a data file, a script and a README. Which is missing? 1: the versions. 2: nothing.”_ The answer is 1.

\[Deskripsi visual: How the morning uses it\]

## How the morning uses it

The steps of the Run Card, in order, with the clock times of the lesson plan for Wednesday 18 November (the plan assumes a 09:40 start). Round 1 reads specs. Round 2 chooses stacks. The smoke test commits one.

2.  10:04
    
    #### READ and PREDICT
    
    READ your spec alone. Silent. Do not run it. PREDICT. Four slots: MARK, X, Y, EXTRA. Sketch the picture.
    
3.  10:12
    
    #### PASS and CHECK
    
    The next team gets the picture card. CHECK silently: tick or cross each slot, circle the worst, write the spec line.
    
4.  10:20
    
    #### FIX
    
    We missed \_\_\_, because the spec says \_\_\_ (line \_\_\_). Optional: paste your spec into the Vega Editor.
    
5.  10:46
    
    #### BUILD the stack card
    
    DATA, TASK, PLATFORM. Then, hidden: STACK, WHY, NOT, LIMIT. Hide it again. PASS to team minus 1.
    
6.  10:55
    
    #### CHOOSE, OPEN, FIX and GROWTH
    
    CHOOSE from DATA, TASK, PLATFORM only. OPEN. AGREE, SPLIT or DIFFERENT. Circle the slot. FIX and GROWTH.
    
7.  11:16
    
    #### SMOKE TEST
    
    One chart, your data, your stack. STACK.md. Commit: "Stack v1:".
    

\[Deskripsi visual: Your call\]

Your call

Round 2 asks you to write three facts, and then a choice. DATA: how many rows and columns, and where does the data live. TASK: what must the viewer do. PLATFORM: where does it run. The stack menu has four letters. **A** is declarative (Plot, Vega-Lite, Altair). **B** is imperative (D3). **C** is GPU (Deck.gl, regl-scatterplot). **P** is a reproducible pipeline that you add to any of the other three. Here is a worked model, which is not any team’s case: a one-page printed annual report with 40 rows, read once on paper.

-   DATA
    
    40 rows, two columns, a CSV file.
    
-   TASK
    
    Compare four totals.
    
-   PLATFORM
    
    A4 print, read once on paper.
    

\[Deskripsi visual: gi, thinking\]

Which letter do you choose, and why?

B: D3, because it is powerfulA: a declarative library, Plot or Vega-LiteC: a GPU library, to be safeP: a reproducible pipeline, and nothing else

> **\[Interaktif — klik "P: a reproducible pipeline, and nothing else"\]**
> 
> P is not a way of drawing. It is a reproducible pipeline that you add to any of the other three, so choosing P alone leaves the chart without a tool. The pipeline matters (data, code, versions, one command), but it sits on top of A, B or C.

> **\[Interaktif — klik "C: a GPU library, to be safe"\]**
> 
> Forty rows need no graphics card. Move to a GPU library when the task really needs every individual mark, or when you need to zoom and filter the full data live. Here the task is four totals read once on paper. Choosing C buys a more specialised tool and a steeper learning curve for no gain, and it has no reason, no rejected alternative and no limit behind it.

> **\[Interaktif — klik "A: a declarative library, Plot or Vega-Lite"\]**
> 
> THIS PATH HOLDS
> 
> This path holds. DATA: 40 rows, two columns, a CSV file. TASK: compare four totals. PLATFORM: A4 print. Not B, because no custom shape is needed. Not C, because forty rows need no graphics card. The limit: it cannot draw a shape its grammar does not have, and for that you would need D3. At a hundred times the rows it still works, because the task is a four-bar summary after aggregation. Then add P, a reproducible pipeline, to it.

> **\[Interaktif — klik "B: D3, because it is powerful"\]**
> 
> WHERE THIS PATH BREAKS
> 
> This is the weak answer from the reading. "We choose D3 because it is powerful" names no data size, no task and no platform, and the neighbouring team, who sees only the three facts, will probably choose something different. On these facts it is also wrong: no custom shape is needed, so nothing here asks you to draw every shape by hand.
> 
> Try another path

What a weak answer looks like

> “We choose D3 because it is powerful.”

It names no data size, no task and no platform, and the neighbouring team, who sees only the three facts, will probably choose something different. A strong answer needs a **reason**, a **rejected alternative** and a **limit**: what this stack cannot do, and what would happen if the data grew a hundred times.

\[Deskripsi visual: Resolution\]

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So my question was never "which tool is best". It is: what did the spec say, how big is the data, and can someone else get the chart again?

\[Deskripsi visual: ga, cheer\]

Ga

Yes. A spec is not what you meant, it is what you wrote. Choose the highest-level tool that can draw the chart you need, and write the three facts, the reason and the limit down. A weak answer names no data size, no task and no platform.

\[Deskripsi visual: Reflection\]

Take your own final project. Write its three facts: DATA (rows, columns, where it lives), TASK (what the viewer must do) and PLATFORM (where it runs). Then write: We choose \_\_\_ because the data is \_\_\_, the task is \_\_\_ and the platform is \_\_\_. We do not choose \_\_\_, because \_\_\_. This stack cannot \_\_\_. Finish with the slot of a spec (MARK, X, Y or EXTRA) that you are most likely to misread, and the spec line that would cause it.

Nobody marks this. It stays in your browser, and it is the first draft of your STACK.md for Checkpoint 2.

0 words of 30Saved on this device

\[Deskripsi visual: Three things to carry forward\]

## Three things to carry forward

1.  01
    
    A chart is data, a mark, encodings and scales. Read four slots, MARK, X, Y and EXTRA. A spec is not what you meant, it is what you wrote: one wrong small word (a type, an aggregate, a scale) gives a wrong picture, and no error message tells you.
    
2.  02
    
    Choose the highest-level tool that can draw the chart you need. Start declarative (Plot, Vega-Lite, Altair). Move to D3 only when the grammar cannot express the shape. Move to a GPU library only when the amount of data forces it, and aggregate before you reach for it.
    
3.  03
    
    A stack choice starts from three facts, DATA, TASK and PLATFORM, and ends with a reason, a rejected alternative and a limit. It is reproducible when the repository carries the data, the code, the versions and one command.
    

\[Deskripsi visual: ga, cheer\]

Carries forward

Into Round 1 and Round 2 of this morning, the smoke test and your STACK.md, Quiz 7 (weeks 11 and 12), and Checkpoint 2 of the final project, due Tuesday 24 November. In Week 13 an AI tool will hand you a spec, and you must be able to read it.

![](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Information Visualization (EA234506), Week 12 of 16. Prepared for classroom use. Lecturer’s prose is kept verbatim from Mini-lecture A and Mini-lecture B, including the four in-class core blocks. Every figure on this page was drawn for it from the reading’s invented teaching data: the model spec, the months and the cluster points. The two course means in the Y step are computed from the six model rows. The dot demonstration is generated at random in your browser and its timings are yours, not a benchmark. None of the drawings is traced from a paper or from Ware. Outside sources, as cited in the readings: Altair documentation, “Large Datasets”; Uber Engineering (2016), deck.gl; deck.gl release notes, v9; web.dev, “WebGPU is now supported in major browsers” (checked 17 November 2026); Observable (2021); Wilkinson (1999), _The Grammar of Graphics_, Springer; Vega-Lite, Observable Plot and Altair documentation.