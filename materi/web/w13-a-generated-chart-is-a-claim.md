# A Generated Chart Is a Claim · EA234506 Week 13

Sumber: https://giga-iv.github.io/course/lectures/w13-a-generated-chart-is-a-claim/index.html

[Skip to the lecture](https://giga-iv.github.io/course/lectures/w13-a-generated-chart-is-a-claim/index.html#hook)

\[Deskripsi visual: Back to the EA234506 course index\]

[![GIGA](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EA234506  
Information Visualization · GIGA](https://giga-iv.github.io/course/index.html "Back to the course index")Valid, legal, readable

Lab theme

\[Deskripsi visual: Sections\]

\[Deskripsi visual: Cover\]

Information Visualization · EA234506Week 13 of 16 · two mini-lectures, 11 and 8 minutes

# A generated chart is a claim, not evidence

A chat AI turns your sentence into a chart spec. Everything you did not say, it decides for you. A generated chart that renders cleanly is not evidence that it is right. Check it three ways, then repair it once and check again.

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
3.  03The NL2VIS pipeline
4.  04Where NL2VIS comes from
5.  05What a prompt leaves open
6.  06Five parts of a prompt
7.  07Writing and cutting one prompt
8.  08Six families of failure
9.  09Valid, legal, readable
10.  10Human-AI co-debugging
11.  11Your call
12.  12Resolution
13.  13Self-check
14.  14Reflection
15.  15Three things to carry forward

Outcome (CPMK 4, Sub-CPMK 2): _Generate visualisations from natural language using large language models and critically evaluate the results against perceptual criteria._ Session: Wednesday 25 November 2026, in the classroom. Reading: Mini-lecture A, _From Words to a Spec_, and Mini-lecture B, _How Generated Charts Fail_. Carries forward from Week 12 (reading a spec in four slots: MARK, X, Y, EXTRA), Week 11 (describing a chart in words for someone who cannot see it) and Weeks 2 and 3 (the perceptual criteria).

\[Deskripsi visual: Why it matters\]

## A prompt is an incomplete spec

Three figures frame the session: how many choices one vague prompt _\[Glosarium — Prompt (instruksi): The text you send to the model. Bahasa Indonesia: prompt, instruksi.\]_ leaves open, how many question and chart pairs it took to make the task measurable, and how many families of failure all render cleanly. Two of them are counts from the readings, not measurements. Each is a constraint you will write against this morning.

> **\[Interaktif — klik "prompt"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Three figures frame the session: how many choices one vague prompt leaves open, how many question and chart pairs it took to make the task measurable, and how many families of failure all render cleanly. Two of them are counts from the readings, not measurements. Each is a constraint you will write against this morning.

8

Choices one vague prompt leaves open

Mark, x and y, aggregation, binning, order, colour, filter and text, counted from the list in Mini-lecture A, section 3. A count from the reading, not a measurement.

25750

Question and chart pairs in nvBench

The first large benchmark for the task, over 780 tables from 105 domains. Source: Luo, Tang and Li (2021), arXiv:2112.12926.

6

Families of generated-chart failure

All six render cleanly. Source: Mini-lecture B, section 2. A count from the reading, not a measurement.

\[Deskripsi visual: Gi's question\]

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

I typed “show the sales” into a chat AI. It gave me a chart with a title, tidy axes and a professional look. Why would I check it before I show it?

\[Deskripsi visual: ga, thinking\]

Ga

Because the sentence did not say which chart. It could have drawn bars, a line or a pie, and all three obey “show the sales”. Whatever you left open, the model filled in with a default.

\[Deskripsi visual: gi, thinking\]

Gi

So the chart I got is the chart I asked for, plus every choice the model made without telling me?

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

Yes. A prompt is an incomplete spec. Last week you learned to read a spec in four slots, and that is how you see what the model decided. Today you learn to write the sentence, to audit what comes back, and to repair it once.

Last week you read a spec and predicted its picture. You learned that a spec is not what someone meant, it is what they wrote. This week someone else writes the spec: a large language model _\[Glosarium — Large language model, LLM (model bahasa besar): The kind of model behind a chat AI; it writes text and code. Bahasa Indonesia: model bahasa besar.\]_ , the same kind of chat AI you already use for code and essays. You write one sentence, or a short paragraph, and it writes the spec.

> **\[Interaktif — klik "large language model"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Last week you read a spec and predicted its picture. You learned that a spec is not what someone meant, it is what they wrote. This week someone else writes the spec: a large language model, the same kind of chat AI you already use for code and essays. You write one sentence, or a short paragraph, and it writes the spec.

> A prompt is an incomplete spec. Every choice your prompt leaves open, the model fills in, silently and usually with a default _\[Glosarium — Default (nilai bawaan): The choice a library or model makes when you do not specify one. Bahasa Indonesia: nilai bawaan, default.\]_
> 
> > **\[Interaktif — klik "default"\]**
> > 
> > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> > 
> > A prompt is an incomplete spec. Every choice your prompt leaves open, the model fills in, silently and usually with a default. The chart you get is the chart you asked for plus every default the model chose.
> 
> . The chart you get is the chart you asked for plus every default the model chose.

That is why this skill matters. A chart from a chat AI almost always runs, almost always has a title and tidy axes, and almost always looks professional. Whether it answers your question depends on choices you may never have made consciously: the order of the bars, whether values were summed or averaged, whether the scores were grouped into bins, which colours were used. If you did not say it, the model decided it.

\[Deskripsi visual: The NL2VIS pipeline\]

## From a question and a table to a chart

The pipeline has four parts, and only one of them is readable by a person. Walk it from top to bottom.

\[Grafik/SVG: A four-box diagram from top to bottom: question and table, model, spec, chart. The box named in the current step is outlined heavily. — label: renderer draws · Question and table · “Which month is driest?” + month, rain\_mm · ◀ now · Model (large language model) · writes a spec or plotting code · Spec · "mark": "line", "x": "month", · "y": "rain\_mm", "data": … · A person can read and check this. · Chart · drawn by the renderer\]

1 · Inputs

\[Grafik/SVG: A four-box diagram from top to bottom: question and table, model, spec, chart. The box named in the current step is outlined heavily. — label: renderer draws · Question and table · “Which month is driest?” + month, rain\_mm · Model (large language model) · writes a spec or plotting code · ◀ now · Spec · "mark": "line", "x": "month", · "y": "rain\_mm", "data": … · A person can read and check this. · Chart · drawn by the renderer\]

2 · Model

\[Grafik/SVG: A four-box diagram from top to bottom: question and table, model, spec, chart. The box named in the current step is outlined heavily. — label: renderer draws · Question and table · “Which month is driest?” + month, rain\_mm · Model (large language model) · writes a spec or plotting code · Spec · "mark": "line", "x": "month", · "y": "rain\_mm", "data": … · A person can read and check this. · ◀ now · Chart · drawn by the renderer\]

3 · Spec

\[Grafik/SVG: A four-box diagram from top to bottom: question and table, model, spec, chart. The box named in the current step is outlined heavily. — label: renderer draws · Question and table · “Which month is driest?” + month, rain\_mm · Model (large language model) · writes a spec or plotting code · Spec · "mark": "line", "x": "month", · "y": "rain\_mm", "data": … · A person can read and check this. · Chart · drawn by the renderer · ◀ now\]

4 · Renderer

Step by step

### A question and a table go in

NL2VIS means natural language to visualisation. A question and a table go in. The model sees exactly three things: the words of your request, the data you pasted, and whatever it learned in training.

### A model writes a spec

A model writes a spec (or plotting code). Everything the prompt does not say, the model decides.

### The spec is the part you can read

The spec is the only part a person can read and check. Last week’s skill is today’s safety check.

### A renderer draws the chart

A renderer draws the chart. If it draws, you know only that the spec is valid; legality and readability are not yet checked.

Diagram drawn for this page from in-class core block 1. The example question and the spec fragment use the rainfall data of section 5, which the reading says are invented for teaching.

In class · core 1

The NL2VIS pipeline

NL2VIS _\[Glosarium — NL2VIS (bahasa alami ke visualisasi): Natural language to visualisation: turning a sentence and a table into a chart. Bahasa Indonesia: bahasa alami ke visualisasi.\]_ means _natural language to visualisation_.

A **question** and a **table** go in. A **model** writes a **spec** (or plotting code). A **renderer** draws the chart.

The spec is the only part a person can read and check. **Last week’s skill is today’s safety check.**

Everything the prompt does not say, the model decides.

### What the model sees, and what it does not

When you send a prompt, the model sees exactly three things: the words of your request, the data you pasted, and whatever it learned in training. It does not see the chart in your head. It does not know who will read the chart or what they must do with it, unless you say so. It does not know the perceptual criteria of Weeks 2 and 3 unless you ask for them.

### A human stand-in for the model

That is the same position as the runner team in Round 1, who sees your prompt and your data but not your target card. The runner team is a human stand-in for the model.

\[Deskripsi visual: Where NL2VIS comes from\]

## Where NL2VIS comes from

The wish to ask a computer for a chart in plain language is old. The field changed in two steps. The first step was data. The second step was large language models. A benchmark _\[Glosarium — Benchmark (tolok ukur): A fixed set of tasks with correct answers, used to measure methods. Bahasa Indonesia: tolok ukur, benchmark.\]_ like nvBench is what lets researchers report how often a method is right on thousands of shared questions, instead of “this method looks good on our three examples”.

> **\[Interaktif — klik "benchmark"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The wish to ask a computer for a chart in plain language is old. The field changed in two steps. The first step was data. The second step was large language models. A benchmark like nvBench is what lets researchers report how often a method is right on thousands of shared questions, instead of “this method looks good on our three examples”.

The checking and the ambiguity came after it. The undated entry below is placed where the reading places it.

2.  2010s
    
    #### Rule-based systems such as NL4DV
    
    Research systems parsed a question into the data fields and the analytic task it mentioned and then picked a chart with rules. They worked, but only for the kinds of sentences their rules expected.
    
3.  2021
    
    #### nvBench: the data step
    
    A team from Tsinghua University released the first large benchmark for the task: 25,750 pairs of a natural-language question and the chart that answers it, over 780 tables from 105 domains such as sport, colleges and hospitals. They converted an existing benchmark of questions paired with database queries into charts, then had experts and crowd workers check the results.
    
4.  Second step
    
    #### Large language models
    
    A model trained on enormous amounts of text and code already knows what a Vega-Lite spec or a matplotlib script looks like. Given a table and a question, it can write one directly. You do not need a special NL2VIS system any more; a general chat AI will do it.
    
5.  2024
    
    #### VisEval: the checking step
    
    A team from Microsoft Research and ShanghaiTech University published a benchmark for judging generated charts: 2,524 queries over 146 databases. It received the Best Paper award at IEEE VIS 2024. Its main contribution is not the queries but the checking.
    
6.  2025
    
    #### nvBench 2.0: the ambiguity step
    
    A benchmark built around imprecise language, so that one question can have several reasonable charts: 7,878 ambiguous queries, each with all the charts that would be acceptable answers.
    

> The convenience hides the problem this course cares about. A rule-based system fails loudly: it says “I did not understand”. A language model fails quietly: it always returns something plausible.

Sources: Narechania, Srinivasan and Stasko (2021) for NL4DV; Luo, Tang and Li (2021) for nvBench; Chen et al. (2024) for VisEval; Luo et al. (2025) for nvBench 2.0. The 2010s date for the rule-based systems is the reading’s own.

\[Deskripsi visual: What a prompt leaves open\]

## What a prompt leaves open

Think back to the four slots from Week 12. Each slot holds choices, and each choice has a default the model will use if you say nothing. Here is one year of invented rainfall data, drawn five ways as you scroll. Each step names the choice that is open.

Bars, alphabetical months

\[Grafik/SVG: Twelve bars of rainfall with the months in alphabetical order, Apr, Aug, Dec, Feb, Jan, Jul, Jun, Mar, May, Nov, Oct, Sep. — label: 0 · 100 · 200 · 300 · rain\_mm · Apr · Aug · Dec · Feb · Jan · Jul · Jun · Mar · May · Nov · Oct · Sep\]

Twelve bars in alphabetical month order: the seasons cannot be followed from left to right.

1 · Order

Bars, calendar order

\[Grafik/SVG: Twelve bars of rainfall in calendar order, tallest in January, shortest in August. — label: 0 · 100 · 200 · 300 · rain\_mm · Jan · Feb · Mar · Apr · May · Jun · Jul · Aug · Sep · Oct · Nov · Dec\]

Twelve bars in calendar order: January is tallest at 330 mm and August shortest at 20 mm.

2 · Mark

Pie

\[Grafik/SVG: A pie with twelve slices, one per month, labelled Jan to Dec. — label: Jan · Feb · Mar · Apr · May · Jun · Jul · Aug · Sep · Oct · Nov · Dec\]

A twelve-slice pie: the slices are labelled but cannot be compared with any precision.

3 · Mark

Line, y axis not from zero

\[Grafik/SVG: The same line on a y axis that starts at 20, so the August point sits on the baseline. — label: 20 · 100 · 200 · 300 · rain\_mm · Jan · Feb · Mar · Apr · May · Jun · Jul · Aug · Sep · Oct · Nov · Dec · Aug 20 mm\]

A line in calendar order whose axis starts at 20, so August (20 mm) rests on the floor of the chart.

4 · Y axis

Line with points, y from zero

\[Grafik/SVG: A line with points through the twelve monthly values, January to December, on a y axis that starts at zero: high from January to March, lowest in August. — label: 0 · 100 · 200 · 300 · rain\_mm · Jan · Feb · Mar · Apr · May · Jun · Jul · Aug · Sep · Oct · Nov · Dec\]

A line with points in calendar order on an axis from zero: wet from November to March, dry from June to September.

5 · Closed

Choice by choice

### ORDER: alphabetical

A column of month names may be treated as names in alphabetical order instead of months in calendar order. Here the same twelve values, with Apr first and Sep last.

### MARK: bars

Bars, a line, points, an area, a heatmap, a pie. A vague prompt (“show the sales”) allows all of them. The order is now closed, but the mark is still the model’s choice.

### MARK: a pie

The same twelve numbers as a pie. Twelve slices cannot be compared the way twelve bar heights can, and no wet or dry season is visible. Nothing in the prompt ruled it out.

### Y AXIS: where it starts

A line in calendar order, so mark and order are closed. The y axis here starts at the smallest value, not at zero, so August (20 mm) sits on the floor of the chart as if no rain fell.

### Closed: a line from zero

The line with points, months in calendar order, y from zero. This is the chart the viewer can use to see the wet and dry seasons, and it is the target of the model prompt in the next section.

Figures drawn for this page from the twelve rainfall values in the reading’s build brief: Jan 330, Feb 290, Mar 260, Apr 180, May 110, Jun 70, Jul 40, Aug 20, Sep 30, Oct 80, Nov 170, Dec 280 (mm). The data are invented for teaching. The five charts are drawn by hand in SVG, not rendered by Vega-Lite, so a real model may draw them differently.

-   MARK
    
    Bars, a line, points, an area, a heatmap, a pie. A vague prompt (“show the sales”) allows all of them.
    
-   X and Y
    
    Which column goes on which axis, and with what type. A column of month names may be treated as names in alphabetical order instead of months in calendar order.
    
-   Aggregation
    
    If a category appears in several rows, the values must be combined. Sum, mean, count, median: each gives a different chart. A mean wait time is a wait someone experiences; a sum of wait times over three weeks is not.
    
-   Binning
    
    Forty exam scores can be forty separate bars _\[Glosarium — Bin (kelompok rentang): A range of values grouped into one bar, as in a histogram. Bahasa Indonesia: bin, kelompok rentang.\]_ or six bins. Only the bins show the distribution.
    

> **\[Interaktif — klik "bars"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Forty exam scores can be forty separate bars or six bins. Only the bins show the distribution.

-   Order
    
    Bars sorted by value, by name, or in the order of the data. Only sorting by value makes a ranking visible.
    
-   Colour
    
    Which field gets colour, and with which palette. A model may colour every bar differently “to look nice”, which removes any one bar’s ability to stand out.
    
-   Filter
    
    “Top 10” is a filter _\[Glosarium — Filter (penyaring): Keeping only some rows, such as the top 10. Bahasa Indonesia: filter, penyaring.\]_ the model may drop.
    

> **\[Interaktif — klik "filter"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> “Top 10” is a filter the model may drop.

-   Text
    
    Title, axis labels and units.
    

Each of these is a decision. If the prompt does not make it, the model makes it. Usually the model chooses the library’s default, and sometimes it chooses something it has seen often in its training data. Neither is chosen for your reader.

A recent benchmark, **nvBench 2.0** (2025), was built precisely around this problem. Its authors point out that people express their needs in imprecise language, so one question can have several reasonable charts. A prompt like “compare the gross of these movies” could mean local gross or world gross. They built 7,878 ambiguous _\[Glosarium — Ambiguous (ambigu): Allowing more than one reasonable reading. Bahasa Indonesia: ambigu, bermakna ganda.\]_ queries, each with all the charts that would be acceptable answers. The lesson for you is simple: **if your prompt allows several charts, you should not be surprised that you got one you did not want.**

> **\[Interaktif — klik "ambiguous"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A recent benchmark, nvBench 2.0 (2025), was built precisely around this problem. Its authors point out that people express their needs in imprecise language, so one question can have several reasonable charts. A prompt like “compare the gross of these movies” could mean local gross or world gross. They built 7,878 ambiguous queries, each with all the charts that would be acceptable answers. The lesson for you is simple: if your prompt allows several charts, you should not be surprised that you got one you did not want.

\[Deskripsi visual: Five parts of a prompt\]

## Five parts of a prompt

You do not need clever tricks. You need to close the choices that matter for your reader. The prompt frame on the board has five parts.

1.  1 · TASK
    
    **Say what the viewer must do.** “The viewer must see which stall sells the most” carries more information than “make a bar chart”, because it implies a sort and a comparison. A model that knows the task can sometimes choose well on its own; a model that only knows the chart type cannot.
    
2.  2 · DATA
    
    **Use the exact column names.** If the column is called wait\_min, write wait\_min, not “waiting time”. Exact names reduce the chance that the model invents a column that does not exist.
    
3.  3 · MARK
    
    **Name the shape.** Bars, a line with points, a heatmap.
    
4.  4 · ENCODING
    
    **Name the choices with defaults.** What goes on x and on y; the order (sorted by value, largest first; or Monday to Friday); the aggregate (mean, not sum); the bin (steps of 10); what gets colour, and the palette; any filter (top 10). This is where most of your 60 words should go, because this is where the model’s defaults are most likely to be wrong for your task.
    
5.  5 · STYLE
    
    **Text and colour.** The title, the axis labels with units, and colours where they carry meaning (one highlighted bar in an accent colour, the rest grey).
    

You do not need all five every time. In Round 1 you have 60 words, so you must choose. Ask: **which choice is the model most likely to get wrong for this chart?** Spend your words there.

### The same data, with and without one word

“Show the sales of each stall” leaves the order open. The word _sorted_ closes it, and only a sorted bar chart makes the ranking visible. Same six invented numbers, two different charts.

Ayam Geprek744

Bakso Pak Kumis412

Gado-gado187

Mie Ayam530

Nasi Padang655

Soto Lamongan298

Canteen portions sold per stall in one week, in alphabetical order (the order a model may choose). The six values are invented for teaching, from the lecturer’s key. Which stall sells the most is hard to see.

Ayam Geprek744

Nasi Padang655

Mie Ayam530

Bakso Pak Kumis412

Soto Lamongan298

Gado-gado187

The same six values, sorted largest first. Ayam Geprek sells the most, at 744 portions. Same data, different picture, and one word did it.

### Three further habits

1.  Habit 1
    
    **Fix the output format.** The start prompt _\[Glosarium — Start prompt (prompt pembuka): The fixed lines that set the output format: one Vega-Lite spec, data inline. Bahasa Indonesia: prompt pembuka.\]_ on the board asks for exactly one Vega-Lite v5 JSON spec, with the data inside it, and nothing else. That makes the answer something you can paste into the Vega Editor and read. A model asked loosely may return Python code, an explanation, or a picture description instead.
    

> **\[Interaktif — klik "start prompt"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Fix the output format. The start prompt on the board asks for exactly one Vega-Lite v5 JSON spec, with the data inside it, and nothing else. That makes the answer something you can paste into the Vega Editor and read. A model asked loosely may return Python code, an explanation, or a picture description instead.

3.  Habit 2
    
    **Start a new chat for each run.** A chat AI remembers the conversation. If your earlier messages talked about pie charts, the next answer may lean that way. A new chat means the prompt alone decides.
    
4.  Habit 3
    
    **Write down which model and when.** Models change from month to month, and the same prompt can give a different chart on another day or another model. A result you cannot reproduce is weak evidence. This is the reproducibility _\[Glosarium — Reproducible (dapat direproduksi): Someone else can get the same result from the same input. Bahasa Indonesia: dapat direproduksi.\]_ idea from Week 12, applied to prompts.
    

> **\[Interaktif — klik "reproducibility"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Write down which model and when. Models change from month to month, and the same prompt can give a different chart on another day or another model. A result you cannot reproduce is weak evidence. This is the reproducibility idea from Week 12, applied to prompts.

In class · core 2

Prompt strategies

Close the choices that matter for the reader. Five parts: **TASK** (what the viewer must do) · **DATA** (exact column names) · **MARK** · **ENCODING** (x, y, order, aggregate _\[Glosarium — Aggregate (agregat): A summary such as sum, mean or count, computed before drawing. Bahasa Indonesia: agregat.\]_ , bin, colour, filter) · **STYLE** (title, labels, colours).

> **\[Interaktif — klik "aggregate"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Close the choices that matter for the reader. Five parts: TASK (what the viewer must do) · DATA (exact column names) · MARK · ENCODING (x, y, order, aggregate, bin, colour, filter) · STYLE (title, labels, colours).

Spend your words where the model’s **default** is most likely to be wrong.

Fix the format (one Vega-Lite spec). New chat every run. Write down the model.

Class vote: _“Which word helps the model most? 1 ‘nice’, 2 ‘sorted’, 3 ‘modern’.”_ The answer is 2: it is the only word that closes a choice.

\[Deskripsi visual: Writing and cutting one prompt\]

## The model: writing and cutting one prompt

In class the lecturer writes a prompt live for a case that matches none of the ten Round 1 targets: monthly rainfall in Surabaya for one year, twelve rows, columns `month` and `rain_mm`. The data are invented for teaching. The target is a line with points, months in calendar order, y from zero, and a title with the unit.

Prompt A · the first try

Compare the months of rainfall.

5 words. Mark, order, axis start, title: nothing is closed. The model can draw bars, a line or a pie, with the months in alphabetical order.

1 · Too vague

Prompt B · the five parts of the frame

TASKThe viewer must see the wet and dry seasons.9

DATAUse columns month and rain\_mm.5

MARKDraw a line with points.5

ENCODINGMonths in calendar order on x, rain\_mm on y starting at zero.12

STYLETitle: Monthly rainfall, Surabaya (mm).5

The numbers on the right are the words in each part. Calendar order is the default the lecturer fears most, so ENCODING carries the most words.

2 · The frame

Word count against the 60-word limit

Prompt A**5 words**

Prompt B**36 words**

060 words (the Round 1 limit)

Prompt B has 36 words, well under 60, and it closes the choices that Prompt A left open.

3 · Counting

The four slots, read from the chart

\[Grafik/SVG: Prompt B drawn: a line with points, January to December, y from zero. — label: 0 · 100 · 200 · 300 · Jan · Feb · Mar · Apr · May · Jun · Jul · Aug · Sep · Oct · Nov · Dec\]

MARK

a line with points

X

month, in calendar order

Y

rain\_mm, starting at zero

EXTRA

title: Monthly rainfall, Surabaya (mm)

4 · Running it

Think aloud

### First try, said aloud as a mistake

“My first prompt is: Compare the months of rainfall. Too vague. Compare how? The model can draw bars, a line or a pie. It can put the months in alphabetical order. I closed nothing.”

### Using the frame

“The viewer must see the wet and dry seasons. That is the TASK. The columns are month and rain\_mm. That is DATA. I want a line with points. That is MARK. Months in calendar order on x, rain\_mm on y starting at zero. That is ENCODING, and calendar order is the default I most fear. Title: Monthly rainfall, Surabaya (mm). That is STYLE.”

### Counting

The prompt is 36 words, well under 60. The habit being modelled is the one Round 1 asks for: say what the viewer must do, then name the choice you are most afraid the model will get wrong.

### Running it

The lecturer pastes the start prompt with this request and the data into a new chat, copies the JSON into the Vega Editor, and shows the chart. Then the class checks the four slots with fingers: MARK right? X right? Y right? EXTRA right?

The two prompts are the lecturer’s, from Mini-lecture A, section 5. Word counts are computed on this page by splitting on spaces: 5 for the first try, and 9, 5, 5, 12 and 5 for the five parts, 36 in all, as the reading says. The chart is drawn by hand from the twelve invented rainfall values.

If the first, vague prompt is also run, the class usually sees at least one slot that the model filled differently. The habit being modelled is the one Round 1 asks for: **say what the viewer must do, then name the choice you are most afraid the model will get wrong.**

\[Deskripsi visual: Six families of failure\]

## Six families of failure, all of which render

In Round 1 you compared a generated chart with the chart you meant. Most of your crosses were probably PROMPT failures: a choice you never made, which the model made for you. Some may have been MODEL failures: you said it, and the model did something else.

Every failure in this lecture produces a chart that renders, has tidy axes and looks professional. **Polish is not evidence. A generated chart is a claim, and you check a claim before you show it to anyone.** Use the buttons in each panel to swap the generated chart for the one that was intended.

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

> **\[Interaktif — klik "Intended"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Generated: the chart is valid and tidy, but June and July were retyped and the July low is gone.

Library visitors per month, 2025

\[Grafik/SVG: Intended chart: visitors rise to 5320 in May, drop to 3100 in June and 2450 in July, then recover to 6100 in November. — label: 0 · 2000 · 4000 · 6000 · visitors · J · F · M · A · M · J · J · A · S · O · N · D · 3100 · 2450\]

Intended: the holiday low is July, 2450 visitors.

Compare the table with `data.values`.

June

July

Your table

3100

2450

data.values

5150

5400

1 · Hallucinated data

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

> **\[Interaktif — klik "Intended"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Generated: size repeats temperature and shade repeats kWh, and the building is not encoded at all.

Daily maximum temperature against electricity use, three buildings

\[Grafik/SVG: Intended chart: three groups of points, one per building, each in its own colour and shape, all rising with temperature. — label: 0 · 150 · 300 · 450 · 29 · 31 · 33 · 35 · max temperature (°C) · kWh per day · Informatics · Library · Rectorate\]

Intended: colour and shape carry the building, so the three buildings can be compared.

Viewer’s task: Does electricity use rise with temperature, and is it the same for every building?

2 · Hallucinated field or extra encoding

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

> **\[Interaktif — klik "Intended"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> wait\_min (sum of 3 weeks)
> 
> 37
> 
> Generated: weekdays are alphabetical and the values are sums over three weeks, which is not a wait anyone experiences.

Waiting time for a free lab PC, by weekday (3 weeks)

\[Grafik/SVG: Intended chart: mean wait by weekday, Monday to Friday, longest on Wednesday at 30 minutes. — label: 0 · 10 · 20 · 30 · mean wait (minutes) · 12.3 · Mon · 22.0 · Tue · 30.0 · Wed · 18.3 · Thu · 7.7 · Fri\]

Intended: Monday to Friday, the mean wait peaks on Wednesday at 30 minutes.

Viewer’s task: On which weekday is the typical wait longest?

3 · Misleading default

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

> **\[Interaktif — klik "Intended"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> 66
> 
> 73
> 
> Generated: one bar per distinct score, every bar one or two tall, so the distribution is invisible.

Midterm scores of 40 students

\[Grafik/SVG: Intended chart: students per bin of 10 points; the bins from 60 to 79 hold 10 and 11 students. — label: 0 · 4 · 8 · 12 · number of students · 1 · 30s · 3 · 40s · 5 · 50s · 10 · 60s · 11 · 70s · 6 · 80s · 4 · 90s\]

Intended: bins of 10 show that most students fall between 60 and 79.

Viewer’s task: How are the scores distributed? Where do most students fall?

4 · Task mismatch

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

> **\[Interaktif — klik "Intended"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Augmented Reality
> 
> Blockchain
> 
> Cloud Computing
> 
> Network Security
> 
> Robotics
> 
> Generated: all fifteen courses, alphabetical, fifteen hues, so nothing stands out and the top 10 filter is gone.

Top 10 electives by enrolment (Information Visualisation highlighted)

\[Grafik/SVG: Intended chart: the ten largest electives sorted by students, grey bars with Information Visualisation in the accent colour, fifth from the top. — label: 0 · 20 · 40 · 60 · Machine Learning · 62 · Deep Learning · 58 · Data Mining · 51 · Natural Language Processing · 47 · Information Visualisation · 45 · Big Data · 44 · Human-Computer Interaction · 41 · Computer Vision · 38 · Computer Graphics · 36 · Game Development · 33\]

Intended: ten bars sorted by enrolment, Information Visualisation highlighted in the fifth row.

Viewer’s task: Where does Information Visualisation rank among the ten largest electives?

5 · Dropped instruction

\[Deskripsi visual: Show the generated chart or the intended chart\]

GeneratedIntended

New students per year, two programmes

\[Grafik/SVG: Intended chart: two lines in different lightness, blue-toned circles for Informatics and ochre squares for Information Systems, each labelled at its end. — label: 0 · 100 · 200 · 300 · new students · 2019 · 2020 · 2021 · 2022 · 2023 · 2024 · 2025 · Informatics · Information Systems\]

Intended: two lines that differ in lightness and shape, each labelled directly, so they stay apart for every viewer.

Viewer’s task: Compare the growth of the two programmes over time.

6 · Perceptual fault

Family by family

### Hallucinated data

The start prompt asks the model to put the data inside the spec, so the model retypes your table into data.values. Retyping is generation, not copying, and a model can change a number while doing it. On the library-visitors backup card, June and July were retyped with values close to their neighbours, and the holiday low disappeared. The spec is perfectly valid. Only the numbers lie. You catch this only by comparing data.values with your table.

### Hallucinated field or extra encoding

The model refers to a column that does not exist, because a name like share or percentage seemed likely. Depending on the library, the chart then renders empty, or as equal slices, or with an error. A related failure is an encoding nobody asked for: a size channel or a colour gradient that repeats a field already on an axis. On the temperature backup card, size repeats temperature and colour repeats electricity, so the building, the one thing the task asked to compare, is not encoded at all.

### Misleading default

The model writes a spec that is legal but leaves a library default in place, or picks a common one: categories in alphabetical order instead of by value or by weekday; sum where a mean was needed; a smoothed line that moves peaks between hours; an axis that does not start at zero under bars. You met these in Week 12 as gotchas in hand-written specs. A model produces them for the same reason a hurried person does: they are the path of least effort.

### Task mismatch

The chart answers a different question. Forty exam scores drawn as forty separate bars of height one or two show every score but hide the distribution, which was the question.

### Dropped instruction

The prompt said “top 10” or “highlight Information Visualisation”, and the output ignores it. Long prompts make this more likely; the model attends to some parts and not others.

### Perceptual fault

The chart is legal and complete, but a reader cannot do the task: two lines in pure red and green, which a viewer with red-green colour-vision deficiency cannot separate; a diverging red-yellow-green scale on a quantity that only goes one way, which invents a meaningful middle; fifteen bars in fifteen hues, so nothing stands out. This family is where Weeks 2 and 3 come back as the standard.

Constructed examples. The generated charts are constructed to show each family clearly. They are examples of documented NL2VIS failure modes, not outputs of any real model, and the data are invented for teaching. Each is a kind of failure reported in the literature and easy to reproduce with today’s chat AIs. Charts are drawn by hand in SVG from the specs of the lecturer’s key, not rendered by Vega-Lite. The deliberately faulty pure green and pure red are the hex values in the key (#2ca02c and #d62728); the fifteen hues in the fifth panel are made up on this page to show the fault. Computed here, not stated in the reading: the weekday means (12.3, 22.0, 30.0, 18.3 and 7.7 minutes), the bin counts of the 40 scores (1, 3, 5, 10, 11, 6 and 4) and Information Visualisation’s rank among the top ten (fifth).

In class · core 3

How generated charts fail

Six families: **hallucinated _\[Glosarium — Hallucination (halusinasi model): Output that the model produced but that is not supported by the input, such as a changed number or an invented column. Bahasa Indonesia: halusinasi (model).\]_ data** · **hallucinated field or extra encoding** · **misleading default _\[Glosarium — Misleading default (pengaturan bawaan yang menyesatkan): A default choice (sort, aggregate, scale, smoothing) that misleads the reader. Bahasa Indonesia: pengaturan bawaan yang menyesatkan.\]_** (sort, aggregate, scale, smoothing) · **task mismatch _\[Glosarium — Task mismatch (ketidaksesuaian tugas): A chart that answers a different question from the one asked. Bahasa Indonesia: ketidaksesuaian tugas.\]_** · **dropped instruction** · **perceptual fault**.

> **\[Interaktif — klik "misleading default"\]**
> 
> (sort, aggregate, scale, smoothing) · task mismatch · dropped instruction · perceptual fault.

> **\[Interaktif — klik "hallucinated"\]**
> 
> data · hallucinated field or extra encoding · misleading default (sort, aggregate, scale, smoothing) · task mismatch · dropped instruction · perceptual fault.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Six families: hallucinated data · hallucinated field or extra encoding · misleading default (sort, aggregate, scale, smoothing) · task mismatch · dropped instruction · perceptual fault.

All six **render cleanly**. A chart that looks professional is not evidence that it is right.

Class vote: _“The spec renders and has a title. Is it correct? 1 yes, 2 not yet known.”_ The answer is 2.

\[Deskripsi visual: Valid, legal, readable\]

## Three checks: valid, legal, readable

An invalid chart cannot be judged for legality, and an illegal chart is not worth making readable. Watch four charts move through the gates and stop where they fail.

\[Grafik/SVG: No chart has been checked yet. Four generated charts wait at the start: a pie that uses a field not in the data, the library line, the two programme lines, and a repaired chart. — label: VALID · LEGAL · READABLE · pie, · field “share” · library · visitors · two · programmes · repaired · chart\]

No chart has been checked yet. Four generated charts wait at the start: a pie that uses a field not in the data, the library line, the two programme lines, and a repaired chart.

The three gates

\[Grafik/SVG: The pie stops at VALID: its field is not in the data, so the chart breaks or comes out empty. Legality fails with it. The other three charts render. — label: VALID · LEGAL · READABLE · pie, · field “share” · ✕ stopped at VALID · library · visitors · two · programmes · repaired · chart\]

The pie stops at VALID: its field is not in the data, so the chart breaks or comes out empty. Legality fails with it. The other three charts render.

1\. Valid

\[Grafik/SVG: The library line stops at LEGAL: it renders, but two of its numbers were retyped and no longer match the table. — label: VALID · LEGAL · READABLE · pie, · field “share” · ✕ stopped at VALID · library · visitors · ✕ stopped at LEGAL · two · programmes · repaired · chart\]

The library line stops at LEGAL: it renders, but two of its numbers were retyped and no longer match the table.

2\. Legal

\[Grafik/SVG: The two programme lines stop at READABLE: legal, but a viewer cannot tell the lines apart. Only the repaired chart passes all three, in order. — label: VALID · LEGAL · READABLE · pie, · field “share” · ✕ stopped at VALID · library · visitors · ✕ stopped at LEGAL · two · programmes · ✕ stopped at READABLE · repaired · chart · ✓ passes all three\]

The two programme lines stop at READABLE: legal, but a viewer cannot tell the lines apart. Only the repaired chart passes all three, in order.

3\. Readable

Gate by gate

### How researchers decide

In 2024 a team from Microsoft Research and ShanghaiTech University published VisEval, a benchmark for exactly this. It looks at each generated chart on three dimensions, and these are the three green stickies in Round 2. The checks come in order.

### Validity: does the code produce a chart at all?

A spec with a syntax error, a missing bracket or an impossible combination fails here. This is the easiest check, and the renderer does it for you.

### Legality: does the chart meet the query?

Right fields, right aggregate, right sort, right filter, right chart type, and, for us, the right data. Legality is where you compare against the request and against the table.

### Readability: is it easy to read?

Overlapping labels, a legend outside the canvas, text that overflows, poor colour choices. In this course you score it yourself, with the criteria of Weeks 2 and 3, and the entry must name a criterion, not just “it looks bad”.

Diagram drawn for this page. The four charts are the constructed examples of the previous section; the key lists the failing check for each (field not in the data: valid and legal; retyped numbers: legal; red against green: readable). Validity in the reading means “the code produces a chart at all”. Whether a missing field renders empty or errors depends on the library, so the pie is shown stopped at the first gate.

How do researchers decide whether a generated chart is good? VisEval contains 2,524 queries over 146 databases, and its main contribution is not the queries but the checking. The paper’s own example shows how ordinary these failures are: when asked for a stacked bar chart of ships, one model mapped the sum of tonnage to the y axis instead of a count and left out a legend, and another ignored the sort the query asked for. VisEval uses automated checkers and a model to score readability _\[Glosarium — Readability (keterbacaan): A viewer can read the chart and do the task. Bahasa Indonesia: keterbacaan.\]_ . In this course you score it yourself, with the criteria of Weeks 2 and 3:

> **\[Interaktif — klik "readability"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> How do researchers decide whether a generated chart is good? VisEval contains 2,524 queries over 146 databases, and its main contribution is not the queries but the checking. The paper’s own example shows how ordinary these failures are: when asked for a stacked bar chart of ships, one model mapped the sum of tonnage to the y axis instead of a count and left out a legend, and another ignored the sort the query asked for. VisEval uses automated checkers and a model to score readability. In this course you score it yourself, with the criteria of Weeks 2 and 3:

-   Detail
    
    Detail needs luminance contrast; hue alone carries little detail.
    
-   Hue
    
    Hue is for categories, and only a few of them.
    
-   Order
    
    Ordered values need a lightness ramp in one hue (a sequential scale _\[Glosarium — Sequential scale (skala sekuensial): A colour scale from light to dark in one hue, for ordered values. Bahasa Indonesia: skala sekuensial.\]_ ), not a rainbow and not a diverging scale _\[Glosarium — Diverging scale (skala divergen): A colour scale with two hues meeting at a meaningful midpoint. Bahasa Indonesia: skala divergen.\]_ with no real midpoint.
    

> **\[Interaktif — klik "sequential scale"\]**
> 
> ), not a rainbow and not a diverging scale with no real midpoint.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Ordered values need a lightness ramp in one hue (a sequential scale), not a rainbow and not a diverging scale with no real midpoint.

-   Red and green
    
    Never red against green as the only cue.
    
-   Pop out
    
    One target should pop out (salience _\[Glosarium — Salience (kemenonjolan): How strongly one element stands out from the rest. Bahasa Indonesia: salience, kemenonjolan.\]_ ): one accent colour against grey.
    

> **\[Interaktif — klik "salience"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> One target should pop out (salience): one accent colour against grey.

-   Ranking
    
    A ranking needs a sorted order.
    

The checks come in order. An invalid chart cannot be judged for legality _\[Glosarium — Legality (kesesuaian dengan permintaan): The chart matches the request and the data. Bahasa Indonesia: legalitas, kesesuaian dengan permintaan.\]_ , and an illegal chart is not worth making readable. In Round 2 you fill the three stickies in that order, and the READABLE sticky must name a criterion, not just “it looks bad”. The renderer does the validity _\[Glosarium — Validity (validitas): The spec produces a chart. Bahasa Indonesia: validitas.\]_ check for you; legality is where you compare against the request and against the table.

> **\[Interaktif — klik "legality"\]**
> 
> , and an illegal chart is not worth making readable. In Round 2 you fill the three stickies in that order, and the READABLE sticky must name a criterion, not just “it looks bad”. The renderer does the validity check for you; legality is where you compare against the request and against the table.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The checks come in order. An invalid chart cannot be judged for legality, and an illegal chart is not worth making readable. In Round 2 you fill the three stickies in that order, and the READABLE sticky must name a criterion, not just “it looks bad”. The renderer does the validity check for you; legality is where you compare against the request and against the table.

In class · core 4

Evaluating and co-debugging

**nvBench** (2021) made NL2VIS measurable: 25,750 question and chart pairs. **VisEval** (2024) checks three things, in order: **VALID** (does it render), **LEGAL** (does it match the request and the data), **READABLE** (can a viewer do the task; for us, Weeks 2 and 3).

The loop: **diagnose** (PROMPT or MODEL) · **name the criterion** · **repair once** · **verify everything**, because every regeneration is a new chart.

Class vote: _“Which check does a field that is not in the data fail first? 1 valid, 2 readable.”_ The answer is 1 (the chart breaks or comes out empty), and legality fails with it.

\[Deskripsi visual: Human-AI co-debugging\]

## Human-AI co-debugging _\[Glosarium — Co-debugging (debugging bersama): Finding and fixing faults through a loop of human checks and model regeneration. Bahasa Indonesia: debugging bersama (manusia dan AI).\]_

Once you have found a fault, you repair it. With a chat AI the repair is another prompt, and that creates a loop.

1.  1 · DIAGNOSE
    
    Decide whether the fault is PROMPT or MODEL. If you never said “sort by value”, repairing with “sort by value” is a fix to your prompt. If you said it and the model ignored it, repeating it louder may not help; you may need to say it differently, or put it first, or check the spec line yourself.
    
2.  2 · NAME THE CRITERION
    
    “Change the colours” is not a repair, it is a wish. “Use one blue and one orange line, because the viewer must tell the programmes apart and red against green fails for colour-blind viewers” is a repair: it names the change, the task and the criterion.
    
3.  3 · REPAIR ONCE
    
    Send the generated spec back with one sentence: Change \_\_\_ to \_\_\_, because the viewer must \_\_\_. One change at a time lets you see what the repair did.
    
4.  4 · VERIFY EVERYTHING
    
    This is the step people skip. A chat AI does not edit a spec the way you edit a file; it regenerates _\[Glosarium — Regenerate (membangkitkan ulang): The model writes a new answer, not an edit of the old one. Bahasa Indonesia: membangkitkan ulang.\]_ it. The new spec may fix your problem and quietly change something else: a new colour scheme, a dropped title, a retyped number. So after every repair you verify _\[Glosarium — Verify (memverifikasi): Check that a repair worked and broke nothing else. Bahasa Indonesia: memverifikasi.\]_ all three dimensions again. In Round 2 a third team does this verification, silently, and gives a verdict: FIXED, PARTLY or NOT.
    

> **\[Interaktif — klik "regenerates"\]**
> 
> it. The new spec may fix your problem and quietly change something else: a new colour scheme, a dropped title, a retyped number. So after every repair you verify all three dimensions again. In Round 2 a third team does this verification, silently, and gives a verdict: FIXED, PARTLY or NOT.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> This is the step people skip. A chat AI does not edit a spec the way you edit a file; it regenerates it. The new spec may fix your problem and quietly change something else: a new colour scheme, a dropped title, a retyped number. So after every repair you verify all three dimensions again. In Round 2 a third team does this verification, silently, and gives a verdict: FIXED, PARTLY or NOT.

The point of the loop is that **the human stays responsible for the chart**. The model writes faster than you, but it does not know your reader, and it does not check its own work against your table. You do.

\[Deskripsi visual: Your call\]

Your call

The generated chart: New students per year, two programmes

\[Grafik/SVG: Generated chart: two lines, one pure green and one pure red, with a colour-only legend. — label: 0 · 100 · 200 · 300 · new students · 2019 · 2020 · 2021 · 2022 · 2023 · 2024 · 2025 · Informatics · Information Systems\]

Generated: pure green and pure red lines, identified by colour alone, which a viewer with red-green colour-vision deficiency cannot separate. Viewer’s task: Compare the growth of the two programmes over time. You never said anything about colour, so this is a PROMPT failure. Which repair do you send?

\[Deskripsi visual: gi, thinking\]

You have found the fault and named it. Which repair do you send?

Change the colours.Use one blue and one orange line, because the viewer must tell the programmes apart and red against green fails for colour-blind viewers.Make it nicer.

> **\[Interaktif — klik "Make it nicer."\]**
> 
> Nicer is not a criterion, so nobody can verify it. A model may change fonts, add a title or shift every colour, and the red and green lines could stay exactly as they were. It is the same kind of word as “modern” in the class vote: it closes no choice.

> **\[Interaktif — klik "Use one blue and one orange line, because the viewer must tell the programmes apart and red against green fails for colour-blind viewers."\]**
> 
> THIS PATH HOLDS
> 
> This path holds. It follows the frame: Change \_\_\_ to \_\_\_, because the viewer must \_\_\_. It names the change (blue and orange), the task (tell the programmes apart) and the criterion (red against green fails). Two colours that differ in lightness also keep the lines apart in grey. Then verify everything: valid, legal and readable, since the model regenerated the spec.

> **\[Interaktif — klik "Change the colours."\]**
> 
> WHERE THIS PATH BREAKS
> 
> This is a wish, not a repair. It names no change, no task and no criterion, so the model is free to pick any colours, including another pair that a viewer with red-green colour-vision deficiency cannot separate. And because a chat AI regenerates the whole spec, you would also have to check that the title and the numbers survived.
> 
> Try another path

The three repairs are the three in the build brief for this lecture. The feedback on each is written for this page from the loop above. The chart is the constructed example from the previous section.

\[Deskripsi visual: Resolution\]

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So the chart was never the evidence. The spec is, and I check it three ways, in order: valid, legal, readable.

\[Deskripsi visual: ga, cheer\]

Ga

And you close the choices that matter before you ask, then repair once and verify everything, because every regeneration is a new chart. The model writes faster than you, but it does not know your reader, and it does not check its own work against your table. You do.

\[Deskripsi visual: Self-check\]

## Self-check

Six questions from the two readings, three from each. Answer in your head first, then reveal the answer.

1.  Question 1
    
    Your prompt says “show waiting time per weekday”. The data have three rows per weekday. Name two choices the model must make that you did not.
    
    Hide the answer
    
    The aggregate, for example mean or sum; and the order of the weekdays. Also the mark.
    
2.  Question 2
    
    Why does “the viewer must see which stall sells the most” help more than “make a bar chart”?
    
    Hide the answer
    
    It states the task, which implies sorting and comparing, so it closes more choices.
    
3.  Question 3
    
    You have 60 words. Where should most of them go?
    
    Hide the answer
    
    To the choices the model’s defaults are most likely to get wrong for this task: order, aggregate, bin, colour, filter.
    
4.  Question 4
    
    A generated spec renders, with a title and tidy axes. What do you know about its correctness?
    
    Hide the answer
    
    Only that it is valid; legality and readability are not yet checked.
    
5.  Question 5
    
    How can a model change your data when you pasted it correctly?
    
    Hide the answer
    
    It retypes the table into data.values, and retyping is generation, so a number can change.
    
6.  Question 6
    
    Two lines are pure red and pure green. Which criterion do they break, and what is a repair?
    
    Hide the answer
    
    Red against green as the only cue fails for red-green colour-vision deficiency; use two colours that differ in lightness, such as blue and orange, or label the lines directly.
    

> **\[Interaktif — klik "Show the answer"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Show the answer

\[Deskripsi visual: Reflection\]

Take one chart you generated or will generate for Individual Assignment 4 (a). Name one choice your prompt left open, and what the model probably decided. Name the check (VALID, LEGAL or READABLE) that would catch a wrong decision, and the criterion you would cite. Then write the one repair sentence: Change \_\_\_ to \_\_\_, because the viewer must \_\_\_.

Nobody marks this. It stays in your browser, and it is a first draft of your audit for Individual Assignment 4 (a).

0 words of 30Saved on this device

\[Deskripsi visual: Three things to carry forward\]

## Three things to carry forward

1.  01
    
    A prompt is an incomplete spec. Every choice it leaves open, the model fills in, silently and usually with a default. Close the choices that matter for the reader (TASK, DATA, MARK, ENCODING, STYLE) and spend your words where the default is most likely to be wrong.
    
2.  02
    
    A generated chart that renders cleanly is not evidence that it is right. All six families of failure render. Check in order: VALID (does it render), LEGAL (does it match the request and the data), READABLE (can a viewer do the task, by the criteria of Weeks 2 and 3).
    
3.  03
    
    Repair once, with one targeted sentence: Change \_\_\_ to \_\_\_, because the viewer must \_\_\_. Then verify everything, because the model regenerates the whole spec. The human stays responsible for the chart.
    

\[Deskripsi visual: ga, cheer\]

Carries forward

Into Round 1 (Prompt Relay) and Round 2 (Audit and Repair) of this morning, Quiz 8, and Individual Assignment 4 (a). The assignment asks you to do alone what your team did this morning, three times, on a dataset you have not seen. The marks go to the audit and the repair, not to how impressive the first chart looks. Week 14 turns to model behaviour and uncertainty (Individual Assignment 4 (b)).

![](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Information Visualization (EA234506), Week 13 of 16. Prepared for classroom use. Lecturer’s prose is kept verbatim from Mini-lecture A and Mini-lecture B, including the four in-class core blocks. The two Gi and Ga dialogues, the pipeline and gate diagrams, and the feedback on each repair path are written for this page. Every chart was drawn for it by hand in SVG from invented teaching data (the rainfall twelve in the reading, the rest from the lecturer’s Target and Backup Key), and none is traced from a paper or from Ware. The generated charts are constructed examples of documented failure modes, not outputs of any real model. Sources, as cited in the readings: Luo, Tang and Li (2021), nvBench, arXiv:2112.12926; Luo et al. (2025), nvBench 2.0, arXiv:2503.12880; Narechania, Srinivasan and Stasko (2021), NL4DV, IEEE TVCG 27(2); Chen, Zhang, Xu, Ren and Yang (2024), VisEval, IEEE TVCG (IEEE VIS 2024), arXiv:2407.00981; Vega-Lite documentation; Ware (2020), Information Visualization: Perception for Design, 4th ed. (chapters 3 to 5: lightness, colour, salience).