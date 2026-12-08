# Draw the Spread, Name What the Display Cannot Show · EA234506 Week 14

Sumber: https://giga-iv.github.io/course/lectures/w14-draw-the-spread/index.html

[Skip to the lecture](https://giga-iv.github.io/course/lectures/w14-draw-the-spread/index.html#hook)

\[Deskripsi visual: Back to the EA234506 course index\]

[![GIGA](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EA234506  
Information Visualization · GIGA](https://giga-iv.github.io/course/index.html "Back to the course index")Judging a forecaster

Lab theme

\[Deskripsi visual: Sections\]

\[Deskripsi visual: Cover\]

Information Visualization · EA234506Week 14 of 16 · two mini-lectures, 13 and 7 minutes spoken

# Draw the spread, name what the display cannot show

A forecast is a spread of tomorrows, not one number. Draw the spread, or the reader will decide on a number that rarely happens. Every model display shows some things and hides others. Say exactly what it shows, and name what it cannot.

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
3.  03Three ways to draw a forecast
4.  04Where these displays come from
5.  05Counting a decision
6.  06Judging a forecaster
7.  07Projections
8.  08Attribution and leakage
9.  09Error analysis
10.  10A display serves a decision
11.  11Your call
12.  12Resolution
13.  13Self-check
14.  14Reflection
15.  15Three things to carry forward

Outcome (CPMK 4, Sub-CPMK 3): _Visualise and interpret the behaviour of a machine learning model, including an explicit representation of uncertainty._ Session: Wednesday 2 December 2026, online on Zoom. Reading: Mini-lecture A, _Drawing What a Model Does Not Know_, and Mini-lecture B, _Reading a Model Without Overclaiming_. Carries forward from Week 2 (what the eye estimates well and badly), Week 3 (one salient target), Week 4 (what a projection loses), Week 11 (describing a chart in words) and Week 13 (a model fills every choice you leave open).

\[Deskripsi visual: Why it matters\]

## The numbers can be correct and the decision still wrong

Three figures frame the session: how many equally likely tomorrows one quantile dotplot _\[Glosarium — Quantile dotplot (dotplot kuantil): A forecast drawn as a fixed number of equally likely dots, usually 20. Bahasa Indonesia: dotplot kuantil.\]_ holds, how much of the variance a two-dimensional picture can hide, and how few lost visitors a model with a good-looking accuracy actually catches. All three come from the readings and the Week 14 kiosk files, and all the data are invented for teaching.

> **\[Interaktif — klik "quantile dotplot"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Three figures frame the session: how many equally likely tomorrows one quantile dotplot holds, how much of the variance a two-dimensional picture can hide, and how few lost visitors a model with a good-looking accuracy actually catches. All three come from the readings and the Week 14 kiosk files, and all the data are invented for teaching.

20

Equally likely tomorrows in one quantile dotplot

Each dot is one slice that holds 5% of the probability. Source: Mini-lecture A, section 2, after Kay, Kola, Hullman and Munson (2016). A count from the reading, not a measurement.

35%

Of the variance a PCA plot keeps when its axes read 18% and 17%

Source: Mini-lecture B, self-check question 1. For the kiosk data the first two components keep 17.8% and 17.4%, which is 35.2% (added on this page from source/kiosk\_facts.json).

12 of 57

Lost visitors the kiosk model catches, at an accuracy of 83.2%

A model that always answers completed scores 83.5% on the same 346 test sessions. Source: Mini-lecture B, section 9, and source/kiosk\_facts.json. Invented for teaching.

\[Deskripsi visual: Gi's question\]

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

My model says tomorrow’s sales will be 114 portions, between 62 and 157 on 9 days in 10. That is a number and a range. Why is that not enough to decide how much to cook?

\[Deskripsi visual: ga, thinking\]

Ga

Because a range does not say where the days pile up. Your forecast could be one smooth bell, or two humps with almost nothing between them. The bar draws both the same way.

\[Deskripsi visual: gi, thinking\]

Gi

And when the model is not a forecast, but a map of clusters, a chart of which input mattered, an accuracy? Those look like evidence already.

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

They render cleanly, and that is the danger. Today you learn to draw what a model does not know, and to say exactly what each display shows and what it cannot.

For three weeks you checked charts that someone had specified: a person in Week 12, a chat AI in Week 13. This week the thing being drawn is a model’s answer itself. A model that forecasts tomorrow’s sales, or the chance that a visitor finishes a task, does not really know one answer. It knows a range of answers and how likely each one is.

> A forecast _\[Glosarium — Forecast (prakiraan): A model’s statement about a future value, ideally as a distribution. Bahasa Indonesia: prakiraan.\]_
> 
> > **\[Interaktif — klik "forecast"\]**
> > 
> > is a distribution: a spread of possible tomorrows, each with a likelihood. A chart that shows only one number, or one number with a range, hides the shape of that spread, and the shape is often exactly what a decision depends on.
> > 
> > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> > 
> > A forecast is a distribution: a spread of possible tomorrows, each with a likelihood. A chart that shows only one number, or one number with a range, hides the shape of that spread, and the shape is often exactly what a decision depends on.
> 
> is a distribution _\[Glosarium — Distribution (sebaran, distribusi): All possible values and how likely each one is. Bahasa Indonesia: sebaran (distribusi).\]_ : a spread of possible tomorrows, each with a likelihood. A chart that shows only one number, or one number with a range, hides the shape of that spread, and the shape is often exactly what a decision depends on.

That is why this topic belongs in a visualisation course and not only in a statistics course. The numbers can be correct and the decision still wrong, because the picture made the reader believe something the numbers never said: that the middle value is the likely one, that the range is evenly filled, that the forecast was wrong because one day landed far from the middle.

The second half of the session turns to the displays that machine learning teams use to look at their models. Their danger is the one you met in Week 13. They are produced by code, they render cleanly, and they look like evidence.

> Each of these displays answers one narrow question well and invites several questions it cannot answer. Overclaiming _\[Glosarium — Overclaim (klaim berlebihan): A statement that goes beyond what a display supports. Bahasa Indonesia: klaim berlebihan.\]_
> 
> > **\[Interaktif — klik "Overclaiming"\]**
> > 
> > _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> > 
> > Each of these displays answers one narrow question well and invites several questions it cannot answer. Overclaiming means reading the second kind of answer off a display that only supports the first.
> 
> means reading the second kind of answer off a display that only supports the first.

The habit this lecture trains is a pair of sentences you will write in Round 2 and again in Individual Assignment 4 (b):

> The display shows that \_\_\_. It does not show \_\_\_, so we would need \_\_\_.

\[Deskripsi visual: Three ways to draw a forecast\]

## Three ways to draw one forecast

The same invented forecast, for the stall Es Teh & Gorengan Mbak Lia: twenty values, mean 114, a 90% interval _\[Glosarium — Interval (interval 90%): A range expected to contain the outcome on 9 days in 10. Bahasa Indonesia: interval (interval 90%).\]_ from 62 to 157. Scroll from the interval, to its hidden shape, to dots, to one possible tomorrow at a time.

> **\[Interaktif — klik "interval"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The same invented forecast, for the stall Es Teh & Gorengan Mbak Lia: twenty values, mean 114, a 90% interval from 62 to 157. Scroll from the interval, to its hidden shape, to dots, to one possible tomorrow at a time.

Interval

\[Grafik/SVG: A bar from 62 to 157 portions with a dot at the mean, 114, under the label 90% interval. — label: Where do most tomorrows pile up? · The bar does not say. · 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180 · mean 114 · 90% interval, 62 to 157 portions\]

A forecast drawn as a mean and a 90% interval: the reader sees a number and a range, and nothing about where the days pile up.

1 · Interval

Interval over a bell

\[Grafik/SVG: The same bar and mean under a smooth bell curve centred on 114. — label: 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180 · mean 114 · 90% interval, 62 to 157 portions\]

The same interval over a smooth bell: here most days would sit near 114.

2 · Bell

Interval over the real shape

\[Grafik/SVG: The same bar and mean under the real shape of the forecast: two humps, one near 70 portions and one near 140, with almost nothing between 86 and 123. — label: almost nothing here · 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180 · mean 114 · 90% interval, 62 to 157 portions\]

The same interval over the real shape: two humps with almost nothing between 86 and 123. The mean, 114, sits in the empty gap.

3 · Two humps

Quantile dotplot, 20 dots

\[Grafik/SVG: Twenty dots in bins of ten portions: eight dots between 50 and 90, none between 90 and 120, twelve between 120 and 170. — label: 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180 · gap\]

Eight dots in the left hump, twelve in the right hump, and a gap with no dots between 86 and 123. Each dot is one equally likely tomorrow.

4 · Dots

Hypothetical outcome plot

\[Grafik/SVG: One possible tomorrow is highlighted: 64 portions. — label: 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180\]

**Tomorrow, outcome 2: 64 portions.** So far: 1 in the left hump, 1 in the right hump.

PlayNext outcome

> **\[Interaktif — klik "Next outcome"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Tomorrow, outcome 1: 148 portions. So far: 0 in the left hump, 1 in the right hump.

> **\[Interaktif — klik "Pause"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Pause

One dot at a time is picked as tomorrow. It jumps between the two humps, a little more often to the right, where twelve of the twenty dots sit.

5 · HOP

Draw it three ways

### The interval: a number and a range

The most common picture of uncertainty is a point with a bar. It is short, it fits in a table cell, and every reader has seen it. Its weakness is what it leaves out.

### The same bar over a bell

Two forecasts with the same mean and the same interval can be completely different inside. One can be a smooth bell with most days near the middle.

### The same bar over two humps

Another can be two separate humps: about 70 portions on rainy days and about 140 on dry days, with almost nothing in between. The interval draws both of them as the same bar.

### The quantile dotplot

A quantile dotplot draws the same forecast as a small number of dots, usually 20. Each dot is one equally likely outcome: the forecast is cut into 20 slices that each hold 5% of the probability, and each slice becomes a dot placed at its middle value.

### The hypothetical outcome plot

A hypothetical outcome plot, or HOP, shows uncertainty as an animation. Each frame shows one possible outcome drawn from the forecast. The frames play one after another, so the reader sees the outcomes jump around and gets a feeling for how often each kind of outcome happens.

Figures drawn for this page from the 20 values of forecast F3 in the build brief of Mini-lecture A: 58, 64, 68, 71, 73, 76, 80, 86, 123, 129, 133, 136, 138, 141, 143, 146, 148, 151, 155, 161. The data are invented for teaching. The bell in step 2 is drawn on this page with the same mean and interval (standard deviation computed from the interval, about 29). The two-hump curve in step 3 is a smooth curve computed on this page from the 20 values. The frame sequence of the HOP is a fixed pseudo-random sequence made for this page, so it replays the same way.

In class · core 1

A forecast is a distribution

Three ways to draw one:

**Interval:** a number and a range. Short and familiar, but the **shape is hidden**.

**Quantile dotplot:** 20 dots, each one an **equally likely** tomorrow. You do not estimate an area; you **count**.

**Hypothetical outcome plot (HOP _\[Glosarium — Hypothetical outcome plot, HOP (plot hasil hipotetis): An animation showing one possible outcome per frame. Bahasa Indonesia: plot hasil hipotetis.\]_ ):** one possible tomorrow per frame, shown one after another. You **see** the spread as variation.

> **\[Interaktif — klik "HOP"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Hypothetical outcome plot (HOP): one possible tomorrow per frame, shown one after another. You see the spread as variation.

Frequency framing _\[Glosarium — Frequency framing (pembingkaian frekuensi): Saying “3 in 10” instead of “0.3”. Bahasa Indonesia: pembingkaian frekuensi.\]_ : _“5 dots of 20 above the line = about 1 day in 4.”_

> **\[Interaktif — klik "Frequency framing"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Frequency framing: “5 dots of 20 above the line = about 1 day in 4.”

Poll: _“An interval says 47 to 164. Is 100 the most likely value? 1 yes, 2 cannot tell.”_ The answer is 2: an interval says where most tomorrows fall, not where they pile up.

### What readers bring to an interval

Readers also bring habits to an interval. Many read the middle as “the answer” and the ends as rare, as if every interval were a bell. Many read the bar as a hard edge, as if nothing could happen outside it, although a 90% interval is wrong on purpose about one day in ten.

The most common picture of uncertainty also hides two different forecasts behind one bar. In the picture above, the mean, 114, falls in the gap where no dot sits at all.

### Why the dots help

The idea was introduced by Matthew Kay, Tara Kola, Jessica Hullman and Sean Munson in 2016, in a study of bus arrival predictions on phones called _When (ish) is my bus?_. A rider who wants to know “what is the chance the bus has already gone if I arrive in 8 minutes?” can count the dots to the left of 8. In their study, readers’ probability estimates from 20-dot quantile dotplots were less variable than from density plots, the smooth curves that show the same information as an area. Counting a small number of discrete objects is something people do reliably; judging what share of an irregular area lies to one side of a line is not.

A later experiment by Michael Fernandes and colleagues (2018) asked people to decide when to leave for a bus, with real money at stake for good decisions. Quantile dotplots and cumulative distribution plots led to better decisions than a single predicted time or a text description of the uncertainty. The point for this course is not that dots are always best. It is that **the display decides what the reader can compute**, and a decision needs a number the reader can compute.

Jessica Hullman, Paul Resnick and Eytan Adar introduced HOPs in 2015. In their experiments, people judged how reliably one variable was larger than another better from HOPs than from error bars or violin plots. HOPs suit screens, presentations and questions about orderings (“will A beat B?”). They do not suit paper, and a reader who looks away misses frames, so they work best beside a static summary.

\[Deskripsi visual: Where these displays come from\]

## Where these displays come from

Every method in this lecture has a date and an author, and each came with a study or a warning. The order below is the order of the references of the two readings.

2.  2008
    
    #### t-SNE
    
    van der Maaten and Hinton publish a non-linear projection that tries to keep each case’s nearest neighbours near it in the picture.
    
3.  2012
    
    #### Leakage named as a common mistake
    
    Kaufman, Rosset, Perlich and Stitelman describe leakage as one of the most common mistakes in data mining.
    
4.  2015
    
    #### The HOP, and error analysis by slice
    
    Hullman, Resnick and Adar introduce hypothetical outcome plots. In their experiments, people judged how reliably one variable was larger than another better from HOPs than from error bars or violin plots. The same year, Amershi and colleagues publish ModelTracker, an error-analysis tool.
    
5.  2016
    
    #### The quantile dotplot, and a warning about t-SNE
    
    Kay, Kola, Hullman and Munson introduce the quantile dotplot in a study of bus arrival predictions on phones, When (ish) is my bus? Wattenberg, Viégas and Johnson publish How to Use t-SNE Effectively, which shows that cluster sizes mean nothing.
    
6.  2017
    
    #### SHAP, and the overconfident networks
    
    Lundberg and Lee publish SHAP, built on the Shapley value from game theory. Guo and colleagues show that many modern neural networks are overconfident: their scores cluster near 0 and 1 even when they are often wrong.
    
7.  2018
    
    #### UMAP, and a decision study with real money
    
    McInnes, Healy and Melville publish UMAP. Fernandes and colleagues ask people to decide when to leave for a bus, with real money at stake: quantile dotplots and cumulative distribution plots led to better decisions than a single predicted time or a text description.
    
8.  2019
    
    #### Errudite
    
    Wu, Ribeiro, Heer and Weld argue that error analysis should look at all the cases in a slice rather than a few hand-picked examples, and should state how many cases a claim rests on.
    

Sources, as cited in the readings: van der Maaten and Hinton (2008); Kaufman et al. (2012); Hullman, Resnick and Adar (2015); Amershi et al. (2015); Kay et al. (2016); Wattenberg, Viégas and Johnson (2016); Lundberg and Lee (2017); Guo et al. (2017); McInnes, Healy and Melville (2018); Fernandes et al. (2018); Wu et al. (2019). The one-line summaries restate what the readings say about each. The order and the grouping by year are made for this page.

\[Deskripsi visual: Counting a decision\]

## Counting a decision

A probability like 0.25 is hard to feel. A frequency like “1 day in 4” is easy. People reason about counts of things better than about fractions, and a quantile dotplot turns the forecast into counts without the reader doing any arithmetic: 20 dots, 5 of them above the line, so about 1 day in 4.

Decisions are usually not about the middle of the forecast at all. A stall owner who must decide how many portions to cook does not want the average day. They want a number that balances two costs: food left over on quiet days, and customers turned away on busy days. If running out is the worse of the two, they cook more than the average. A rule like “cook enough that I run out on only 1 day in 4” picks a point high in the forecast, the 75th percentile, which on a 20-dot plot is simply the 15th dot from the left. On an interval, that point is not drawn anywhere; the reader has to guess it from the shape they imagine.

That is the core of Round 1 this morning. Half of the teams draw their stall’s forecast as an interval and half as 20 dots, and another team decides from the picture alone. The keys are computed from the same forecast, so the class can see which picture let the deciders get the numbers right.

In class the lecturer draws a forecast for a case that matches none of the ten Round 1 forecasts: _Bakso Pak Man_, a stall whose model gives 20 equally likely values for tomorrow’s portions. The data are invented for teaching. The 20 values are: 29, 36, 40, 43, 46, 49, 52, 54, 57, 59, 62, 65, 67, 70, 74, 78, 82, 87, 95, 110. Their mean is 63.

Bakso Pak Man, tomorrow’s portions

\[Grafik/SVG: Twenty dots in bins of ten portions from 20 to 120. Most days sit between 40 and 80, and a few busy days stretch out to 110. — label: 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90 · 100 · 110 · 120\]

Each dot is one equally likely tomorrow. Mean 63 portions.

Twenty dots in bins of ten portions from 20 to 120. Most days sit between 40 and 80, and a few busy days stretch out to 110.

1 · Draw

Bakso Pak Man, tomorrow’s portions

\[Grafik/SVG: Six dots lie to the right of 70: 74, 78, 82, 87, 95 and 110. — label: 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90 · 100 · 110 · 120 · 70\]

6 of 20 dots above 70: about 3 days in 10

Six dots lie to the right of 70: 74, 78, 82, 87, 95 and 110.

2 · Count

Bakso Pak Man, tomorrow’s portions

\[Grafik/SVG: The mean line at 63 leaves nine of the twenty dots above it. — label: 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90 · 100 · 110 · 120 · 63\]

9 of 20 dots above 63: almost half the days

The mean line at 63 leaves nine of the twenty dots above it.

3 · Wrong try

Bakso Pak Man, tomorrow’s portions

\[Grafik/SVG: Five dots lie above 74: 78, 82, 87, 95 and 110. The ringed dot is 74, the 15th from the left. — label: 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90 · 100 · 110 · 120 · 74\]

5 of 20 dots above 74: 1 day in 4

Five dots lie above 74: 78, 82, 87, 95 and 110. The ringed dot is 74, the 15th from the left.

4 · Right count

Think aloud

### Drawing the dots

“One dot per value. 29 goes in the 20 to 30 bin. 36 in the 30 to 40 bin. 40, 43 and 46 all go in the 40 to 50 bin, so I stack them.” The finished plot leans to the right: most days sit between 40 and 80, and a few busy days stretch out to 110.

### First decision: count the dots

“Chance of selling more than 70 portions? I count the dots to the right of 70: 74, 78, 82, 87, 95, 110. Six dots of twenty, so about 3 days in 10.” No formula, only counting.

### A wrong first try

“How many portions should I cook so I run out on only 1 day in 4? My first idea: the mean is 63, so I cook 63. No. Nine of the twenty dots are above 63, so I would run out on almost half the days.”

### The right count

“I need only 5 dots above my number. Counting from the right, the five highest are 78, 82, 87, 95 and 110. The next dot is 74, the 15th from the left. I cook 74.”

Figures drawn for this page from the 20 Bakso Pak Man values of Mini-lecture A, section 4, invented for teaching. The counts above each line are computed on the page and match the reading: 6 above 70, 9 above 63, 5 above 74.

The habit being modelled is the one Round 1 asks for: **turn the question into a count of dots, then count.** The model deliberately shows only the dotplot. How to read an interval for the same decision is left for the deciders to work out, because that difficulty is what the round measures.

Try it · Bakso Pak Man

Move the line. How many portions should he cook to run out on only 1 day in 4?

\[Grafik/SVG: A line at 120 portions leaves 0 of the 20 dots above it. — label: 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90 · 100 · 110 · 120 · 120\]

Portions to cook: **120**

> **\[Interaktif — klik "slider = 70"\]**
> 
> Portions to cook: 70
> 
> 6 of 20 dots above 70. He runs out on 6 days in 20.

> **\[Interaktif — klik "slider = 20"\]**
> 
> Portions to cook: 20
> 
> 20 of 20 dots above 20. He runs out on 20 days in 20.

Cook 63Cook 74Cook 95

> **\[Interaktif — klik "Cook 95"\]**
> 
> Portions to cook: 95
> 
> 1 of 20 dots above 95. He runs out on 1 days in 20.

> **\[Interaktif — klik "Cook 74"\]**
> 
> Portions to cook: 74
> 
> 5 of 20 dots above 74. He runs out on 1 day in 4. That is the 15th dot, 74.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Portions to cook: 63
> 
> 9 of 20 dots above 63. He runs out on 9 days in 20.

**0 of 20 dots above 120.** He runs out on never.

\[Deskripsi visual: Judging a forecaster\]

## Judging a forecaster

After Round 1 the class sees what each stall actually sold the next day. A forecaster can only be judged over many forecasts. The question is: **of all the times it said “1 in 4”, did it happen about 1 time in 4?** A forecaster for which the answer is yes at every level is called calibrated _\[Glosarium — Calibration (kalibrasi): Agreement between what a model says and what happens, over many cases. Bahasa Indonesia: kalibrasi.\]_ . Weather services check their rain forecasts this way: of all the days they said 70%, it should have rained on about 70%.

> **\[Interaktif — klik "calibrated"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> After Round 1 the class sees what each stall actually sold the next day. A forecaster can only be judged over many forecasts. The question is: of all the times it said “1 in 4”, did it happen about 1 time in 4? A forecaster for which the answer is yes at every level is called calibrated. Weather services check their rain forecasts this way: of all the days they said 70%, it should have rained on about 70%.

The standard picture for this is the reliability diagram _\[Glosarium — Reliability diagram (diagram reliabilitas): A chart of predicted probability against observed frequency. Bahasa Indonesia: diagram reliabilitas.\]_ . Group the forecasts by what they said: all the times the model said between 0.8 and 0.9, all the times it said between 0.9 and 1.0, and so on.

> **\[Interaktif — klik "reliability diagram"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The standard picture for this is the reliability diagram. Group the forecasts by what they said: all the times the model said between 0.8 and 0.9, all the times it said between 0.9 and 1.0, and so on.

Soto Lamongan, one day

\[Grafik/SVG: Soto Lamongan’s 20 dots, from 42 to 185 portions. A line at 151, the portions actually sold, has 18 dots below it and 2 above. — label: 40 · 60 · 80 · 100 · 120 · 140 · 160 · 180 · 200 · sold 151\]

Soto Lamongan’s 20 dots, from 42 to 185 portions. A line at 151, the portions actually sold, has 18 dots below it and 2 above.

1 · Soto

Reliability diagram, no data yet

\[Grafik/SVG: An empty reliability diagram: what it said on the x axis, what happened on the y axis, and a dashed diagonal where a calibrated model would lie. — label: 0 · 0 · 0.25 · 0.25 · 0.5 · 0.5 · 0.75 · 0.75 · 1 · 1 · what it said (average forecast in the group) · what happened (share that came true) · calibrated: on the diagonal\]

An empty reliability diagram: what it said on the x axis, what happened on the y axis, and a dashed diagonal where a calibrated model would lie.

2 · Diagonal

Kiosk Helper v0, five groups

\[Grafik/SVG: Five points with their group sizes: n = 12 at 0.035, n = 7 at 0.242, n = 6 at 0.777, n = 12 at 0.853 and n = 295 at 0.995. The points built from 12 cases or fewer sit well off the diagonal in both directions. — label: 0 · 0 · 0.25 · 0.25 · 0.5 · 0.5 · 0.75 · 0.75 · 1 · 1 · what it said (average forecast in the group) · what happened (share that came true) · calibrated: on the diagonal · n = 12 · n = 7 · n = 6 · n = 12 · n = 295\]

Five points with their group sizes: n = 12 at 0.035, n = 7 at 0.242, n = 6 at 0.777, n = 12 at 0.853 and n = 295 at 0.995. The points built from 12 cases or fewer sit well off the diagonal in both directions.

3 · Points

Kiosk Helper v0, below the line

\[Grafik/SVG: The two points below the diagonal are marked: the model said 0.853 and 0.583 happened (n = 12), and it said 0.995 and 0.885 happened (n = 295). — label: 0 · 0 · 0.25 · 0.25 · 0.5 · 0.5 · 0.75 · 0.75 · 1 · 1 · what it said (average forecast in the group) · what happened (share that came true) · calibrated: on the diagonal · above the line: underconfident · below the line: overconfident · n = 12 · n = 7 · n = 6 · n = 12 · n = 295 · said 0.995, happened 0.885\]

The two points below the diagonal are marked: the model said 0.853 and 0.583 happened (n = 12), and it said 0.995 and 0.885 happened (n = 295).

4 · Overconfident

Over many days

### One day cannot tell

Soto Lamongan sold 151 portions, more than 18 of its 20 dots. It is tempting to say the forecast was wrong. It was not, or at least one day cannot show that it was. A forecast that says “about 1 day in 10 sells more than this” is supposed to be exceeded about 1 day in 10. If it never were, the forecast would be too wide.

### The reliability diagram

Group the forecasts by what they said. For each group, plot what it said (the average forecast in the group) on the x axis against what happened (the share of those cases that came true) on the y axis. A perfectly calibrated model lies on the diagonal.

### Read the n beside each point

Look at how many cases sit in each group. A point built from 6 cases can land far from the diagonal by chance; a point built from 300 cannot. Good reliability diagrams print the count beside each point.

### Below the line is overconfident

Points below the diagonal mean the model was more confident than it should have been: it said 0.95 and the thing happened only 80% of the time. Points above mean it was underconfident.

Step 1 draws the 20 values of Soto Lamongan Cak Har from source/forecasts.json in the Week 14 folder (mean 95, sold 151); the reading says 151 is more than 18 of the 20 dots, and the page counts 18. Steps 2 to 4 draw the five calibration points of Kiosk Helper v0 from source/truth\_data.json and kiosk\_facts.json: (said 0.035, happened 0.417, n = 12), (0.242, 0.571, 7), (0.777, 0.833, 6), (0.853, 0.583, 12), (0.995, 0.885, 295). The kiosk data are invented for teaching.

Two cautions apply when you read one. First, look at how many cases sit in each group. A point built from 6 cases can land far from the diagonal by chance; a point built from 300 cannot. Second, calibration is not the same as being useful. A model that always predicts the overall rate, for example “83 in 100 visitors complete their task” for every visitor, is perfectly calibrated and tells you nothing about any one visitor.

Calibration matters for modern machine learning models in particular. Chuan Guo and colleagues showed in 2017 that many modern neural networks are overconfident _\[Glosarium — Overconfident (terlalu yakin): Saying higher certainty than the outcomes justify. Bahasa Indonesia: terlalu yakin.\]_ : their scores cluster near 0 and 1 even when they are often wrong. A confidence score that has not been checked against outcomes is a number that looks like a probability without behaving like one.

> **\[Interaktif — klik "overconfident"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Calibration matters for modern machine learning models in particular. Chuan Guo and colleagues showed in 2017 that many modern neural networks are overconfident: their scores cluster near 0 and 1 even when they are often wrong. A confidence score that has not been checked against outcomes is a number that looks like a probability without behaving like one.

In class · core 2

Calibration

You judge a forecaster over **many** days, never one. Of all the times it said “1 in 4”, it should happen about **1 in 4**. That is **calibration**.

A **reliability diagram** plots _what it said_ (x) against _what happened_ (y). On the diagonal: calibrated. **Below**: overconfident. **Above**: underconfident.

Read the **n** beside each point: a point from a handful of cases is noise.

Soto sold 151, above 18 of its 20 dots. Wrong forecast? **Cannot tell from one day.**

\[Deskripsi visual: Projections\]

## Projections: maps of data with too many dimensions

A model usually sees each case as a long list of numbers: the inputs of a kiosk session, or the internal representation, called an embedding _\[Glosarium — Embedding (representasi vektor): The list of numbers a model uses to represent one case. Bahasa Indonesia: embedding (representasi vektor).\]_ , that a neural network builds for a sentence or an image. You cannot draw a point with six or six hundred coordinates. A projection _\[Glosarium — Projection (proyeksi): A drawing of many-dimensional data in two dimensions. Bahasa Indonesia: proyeksi.\]_ squeezes those coordinates into two so the cases can be drawn as dots on a screen. Week 4 discussed what is lost when three dimensions are drawn in two. A projection from hundreds of dimensions loses far more, and the different methods lose different things.

> **\[Interaktif — klik "embedding"\]**
> 
> , that a neural network builds for a sentence or an image. You cannot draw a point with six or six hundred coordinates. A projection squeezes those coordinates into two so the cases can be drawn as dots on a screen. Week 4 discussed what is lost when three dimensions are drawn in two. A projection from hundreds of dimensions loses far more, and the different methods lose different things.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A model usually sees each case as a long list of numbers: the inputs of a kiosk session, or the internal representation, called an embedding, that a neural network builds for a sentence or an image. You cannot draw a point with six or six hundred coordinates. A projection squeezes those coordinates into two so the cases can be drawn as dots on a screen. Week 4 discussed what is lost when three dimensions are drawn in two. A projection from hundreds of dimensions loses far more, and the different methods lose different things.

The kiosk model of Round 2 predicts whether a visitor will complete their task. Here are two of its displays, as the teams saw them: a PCA _\[Glosarium — Principal component analysis, PCA (analisis komponen utama): A linear projection along the directions of greatest variance. Bahasa Indonesia: analisis komponen utama.\]_ plot and a t-SNE map.

> **\[Interaktif — klik "PCA"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The kiosk model of Round 2 predicts whether a visitor will complete their task. Here are two of its displays, as the teams saw them: a PCA plot and a t-SNE map.

PCA of 400 kiosk sessions

\[Grafik/SVG: A scatter of 400 kiosk sessions on the first two principal components. Completed and not completed sessions overlap almost completely. — label: PC1 (18% of variance) · PC2 (17% of variance) · completed · not completed\]

The two classes overlap almost completely in the first two components.

1 · PCA

Variance kept by each component

\[Grafik/SVG: Six bars of explained variance, 17.8, 17.4, 17.2, 16.7, 15.6 and 15.3 percent. The first two are marked: together they keep 35 percent, and 65 percent is not shown. — label: 0% · 5% · 10% · 15% · 20% · 17.8 · PC1 · 17.4 · PC2 · 17.2 · PC3 · 16.7 · PC4 · 15.6 · PC5 · 15.3 · PC6 · PC1 + PC2 keep 35% · 65% of the variance is not shown in the 2D picture\]

The picture keeps 35% of the variance. Two groups that overlap here may still separate along the other components.

2 · Variance kept

t-SNE map, perplexity 80, 300 sessions

\[Grafik/SVG: Three separate islands of sessions at perplexity 80: two large and one small, detached. Completed and not completed sessions are mixed unevenly.\]

\[Grafik/SVG: Legend: filled circle is completed, open diamond is not completed. — label: completed · not completed\]

Three separate islands of sessions at perplexity 80: two large and one small, detached. Completed and not completed sessions are mixed unevenly.

3 · Perplexity 80

t-SNE map, perplexity 5, the same 300 sessions

\[Grafik/SVG: The same 300 sessions redrawn at perplexity 5: the three islands break into many small fragments.\]

\[Grafik/SVG: Legend: filled circle is completed, open diamond is not completed. — label: completed · not completed\]

Replay the change

The same 300 sessions redrawn at perplexity 5: the three islands break into many small fragments.

4 · Perplexity 5

Two projections

### PCA: two straight-line directions

Principal component analysis (PCA) finds the straight-line directions along which the data vary most, and draws the cases along the first two. It is linear, it gives the same picture every time it is run, and it tells you how much it kept.

### Read the label first

Each axis is labelled with the share of the total variance it holds, for example “PC1 (18% of variance)”. If the first two components hold 80%, the picture is a fair summary. If they hold 35%, most of the differences between cases are in directions the picture does not show.

### t-SNE at perplexity 80

t-SNE and UMAP are non-linear. They try to keep each case’s nearest neighbours near it in the picture. They are very good at showing that some cases form tight local groups, which is why they are popular for embeddings.

### The same cases at perplexity 5

The picture depends on settings: t-SNE has a parameter called perplexity, roughly the number of neighbours each point pays attention to, and the same data can look like three islands at one perplexity and dozens of fragments at another.

Figures drawn natively on this page from the point coordinates exported by kiosk\_model.py (source/display\_data.json for the PCA plot and the perplexity 80 map; source/truth\_data.json for the perplexity 5 map). The data are invented for teaching. The t-SNE panels show a sample of 300 of the 600 sessions that were embedded, and point k is the same session in both maps, so the second panel moves each point from its first position to its second. Axis labels of the PCA plot are the ones the source gives, 18% and 17%; the variance bars are the six values 17.8, 17.4, 17.2, 16.7, 15.6 and 15.3 of the reading.

### PCA: read the label first

Read that label first. If the first two components hold 80%, the picture is a fair summary. If they hold 35%, as in one of this morning’s displays, most of the differences between cases are in directions the picture does not show. Two groups that overlap on PC1 and PC2 may be perfectly separable along the third or fourth component, or by a curved boundary that no straight-line view can show.

PC117.8%

PC217.4%

PC317.2%

PC416.7%

PC515.6%

PC615.3%

Share of the variance held by each of the six components of the kiosk features. The first two (accent) keep 35.2% together, which the reading rounds to 35%. Values from the reading and source/kiosk\_facts.json.

### t-SNE and UMAP: neighbours, not distances

Martin Wattenberg, Fernanda Viégas and Ian Johnson’s interactive article _How to Use t-SNE Effectively_ (2016) shows the problems with simple examples. **Cluster sizes in a t-SNE plot mean nothing**: the method expands dense groups and shrinks sparse ones, so a large island is not a large or varied group. **Distances between clusters might not mean anything**: two islands far apart on the map are not necessarily far apart in the data. **The picture depends on settings**, and **random noise can look like structure.** UMAP is often said to keep more of the global layout than t-SNE, but the same cautions apply to the size of its islands and the gaps between them.

The safe reading of a t-SNE or UMAP map is therefore modest: these cases are neighbours of those cases. To say anything about how big, how far or how important a group is, you need another display: the count and outcome rate per group, a second run with other settings, or a look at the original features that define the group.

What the three islands of the perplexity 80 map hold (the 600-session sample in kiosk\_model.py)

Island, by size

Sessions

Not completed

On the Map screen

Largest

336

11%

0%

Middle

201

13%

0%

Smallest, detached

63

46%

100%

From the tsne80\_clusters entry of source/kiosk\_facts.json. The map shows that the small island exists. It does not show that it holds 63 sessions, or that almost half of them are lost visitors: those facts needed a count and an outcome rate per group.

In class · core 3

Projections

A projection draws many dimensions in two. It always **loses** something.

**PCA**: straight-line directions; the axis label says **how much variance it kept**. Read that first. **t-SNE and UMAP**: keep **neighbours**, not distances. **Island size and the gap between islands are not measurements.** Change the perplexity _\[Glosarium — Perplexity: The t-SNE setting for roughly how many neighbours each point considers. Bahasa Indonesia: perplexity.\]_ and the picture changes.

> **\[Interaktif — klik "perplexity"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> PCA: straight-line directions; the axis label says how much variance it kept. Read that first. t-SNE and UMAP: keep neighbours, not distances. Island size and the gap between islands are not measurements. Change the perplexity and the picture changes.

Safe claim: _“These cases are neighbours.”_ Not safe: _“This group is small”_ or _“These groups are very different.”_

Poll: _“Two t-SNE islands are far apart. Are those sessions very different? 1 yes, 2 not from this map.”_ The answer is 2.

\[Deskripsi visual: Attribution and leakage\]

## Attribution: which inputs moved the prediction

The second family of displays explains individual predictions. The most widely used method is SHAP _\[Glosarium — SHAP value (nilai SHAP): How much one input pushed one case’s prediction up or down. Bahasa Indonesia: nilai SHAP.\]_ , from Scott Lundberg and Su-In Lee (2017), built on the Shapley value from game theory. For one case, SHAP splits the difference between the model’s prediction for that case and its average prediction into one share per input. The shares add up exactly: average prediction plus all the SHAP values equals this case’s prediction. A positive SHAP value means that input pushed this case’s prediction up; a negative one pushed it down.

> **\[Interaktif — klik "SHAP"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The second family of displays explains individual predictions. The most widely used method is SHAP, from Scott Lundberg and Su-In Lee (2017), built on the Shapley value from game theory. For one case, SHAP splits the difference between the model’s prediction for that case and its average prediction into one share per input. The shares add up exactly: average prediction plus all the SHAP values equals this case’s prediction. A positive SHAP value means that input pushed this case’s prediction up; a negative one pushed it down.

A **SHAP summary plot**, often drawn as a beeswarm, puts one row per input and one dot per case in each row. The dot’s position along x is that input’s SHAP value for that case; its colour shows whether the input’s value was low or high. Inputs are sorted by how much they moved predictions on average. Reading one well takes three steps: which inputs sit at the top, which direction high values push (high values on the right mean “pushes up”), and how spread out each row is.

\[Grafik/SVG: A SHAP summary. One row per input, one dot per session. The top row is duration\_s, session length, followed by screen\_Map and back\_presses. Dots to the right pushed the prediction up, dots to the left pushed it down. — label: duration\_s · screen\_Map · back\_presses · idle\_s · lang\_ID · hour · taps · 0 · pushes the prediction down · pushes it up · low value of the input · high value of the input\]

A SHAP summary of Kiosk Helper v0, drawn on this page from source/display\_data.json (45 sessions per row, sorted by mean absolute SHAP value, as the source orders them). Position carries the SHAP value; the hollow and filled dots, with the legend, carry low and high values of the input. The kiosk data are invented for teaching.

duration\_s1.478

screen\_Map1.427

back\_presses0.917

idle\_s0.677

lang\_ID0.539

hour0.302

taps0.015

Mean absolute SHAP value of each input of Kiosk Helper v0, the number the summary plot sorts by. Source: mean\_abs\_shap in source/kiosk\_facts.json. Session length, duration\_s, is on top.

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

Session length is the top row, and long sessions push the score down. So shorter sessions make visitors succeed. Let’s hurry them.

\[Deskripsi visual: ga, thinking\]

Ga

When does the kiosk learn how long the session was?

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

When they leave.

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

So at the moment the kiosk would offer help, the input does not exist yet. Both of us can name it now: leakage. SHAP reported it faithfully, and said nothing about whether it should be there.

### It explains the model, not the world

SHAP describes how this model uses its inputs. If the model learned a shortcut, SHAP faithfully reports the shortcut. A top input is the one the model leans on, not necessarily the one that causes the outcome, and changing it in the world will not necessarily change the outcome.

### It splits credit among correlated inputs

If two inputs carry the same information, the model may use either, and SHAP may give the credit to one, the other, or both. A low bar does not prove an input is irrelevant.

### It cannot tell you whether an input should be there

The classic failure is leakage _\[Glosarium — Leakage (kebocoran data): An input the model would not have at the moment of use, or that follows from the outcome. Bahasa Indonesia: kebocoran data.\]_ : an input that would not be known at the moment the model is used, or that is itself a consequence of the outcome. Shachar Kaufman and colleagues (2012) describe leakage as one of the most common mistakes in data mining. A model that predicts whether a kiosk visitor will finish their task, using how long the session lasted, has leaked: the session length is only known when the visitor leaves, and lost visitors stay longer precisely because they are lost. SHAP will put that input at the top. The display is correct about the model and silent about the leak.

> **\[Interaktif — klik "leakage"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The classic failure is leakage: an input that would not be known at the moment the model is used, or that is itself a consequence of the outcome. Shachar Kaufman and colleagues (2012) describe leakage as one of the most common mistakes in data mining. A model that predicts whether a kiosk visitor will finish their task, using how long the session lasted, has leaked: the session length is only known when the visitor leaves, and lost visitors stay longer precisely because they are lost. SHAP will put that input at the top. The display is correct about the model and silent about the leak.

> The question to bring to any attribution display is therefore not only “which input matters most?” but “would the model have this input at the moment it is used, and does a high value plausibly cause the outcome or follow from it?”

\[Deskripsi visual: Error analysis\]

## Error analysis: where the model is wrong

The third family counts right and wrong answers. The most familiar summary is **accuracy**, the share of cases the model got right, often shown with a confusion matrix _\[Glosarium — Confusion matrix (matriks konfusi): A table of actual against predicted classes. Bahasa Indonesia: matriks konfusi.\]_ : a 2 by 2 table of actual against predicted class.

> **\[Interaktif — klik "confusion matrix"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The third family counts right and wrong answers. The most familiar summary is accuracy, the share of cases the model got right, often shown with a confusion matrix: a 2 by 2 table of actual against predicted class.

### Compare every accuracy with the base rate

If 83.5% of kiosk visitors complete their task, a “model” that always answers _completed_ is right 83.5% of the time and never helps anyone. An accuracy of 83% is then not a sign of a working model; it is a sign of a model that has learned almost nothing beyond the majority answer. The confusion matrix shows this if you read the right row: of the visitors who did **not** complete their task, how many did the model catch? That share is the recall _\[Glosarium — Recall (daya tangkap): Of the cases of one class, the share the model found. Bahasa Indonesia: recall (daya tangkap).\]_ for that class, and for a model whose purpose is to spot lost visitors it is the number that matters.

> **\[Interaktif — klik "recall"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> If 83.5% of kiosk visitors complete their task, a “model” that always answers completed is right 83.5% of the time and never helps anyone. An accuracy of 83% is then not a sign of a working model; it is a sign of a model that has learned almost nothing beyond the majority answer. The confusion matrix shows this if you read the right row: of the visitors who did not complete their task, how many did the model catch? That share is the recall for that class, and for a model whose purpose is to spot lost visitors it is the number that matters.

Confusion matrix on 346 test sessions

Predicted not completed

Predicted completed

Actually not completed (57)

**12** caught

45

Actually completed (289)

13

276

Kiosk Helper v083.2%

Always answer “completed”83.5%

Accuracy of the model against the base rate: the share of the 346 test sessions that completed. 288 right of 346 is 83.2%, and 289 completed of 346 is 83.5% (both computed on this page from the confusion matrix, as the reading gives them). Invented for teaching.

### Break the errors down by group

An overall number averages over groups of very different sizes, and the small groups vanish in it. A model can do well on the common screens and fail badly on a rare screen used by visitors who need help most. **Error-analysis displays** exist for this: they split the errors by group, by feature range or by data slice _\[Glosarium — Slice (irisan, subkelompok): A group of cases defined by a feature, such as one screen. Bahasa Indonesia: irisan (subkelompok).\]_ , and show how many cases sit in each slice. Research tools such as ModelTracker (Amershi and colleagues, 2015) and Errudite (Wu and colleagues, 2019) argue that error analysis should look at all the cases in a slice rather than a few hand-picked examples, and should state how many cases a claim rests on. A group with 12 cases can show a dramatic error rate by chance; a group with 300 cannot.

> **\[Interaktif — klik "slice"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> An overall number averages over groups of very different sizes, and the small groups vanish in it. A model can do well on the common screens and fail badly on a rare screen used by visitors who need help most. Error-analysis displays exist for this: they split the errors by group, by feature range or by data slice, and show how many cases sit in each slice. Research tools such as ModelTracker (Amershi and colleagues, 2015) and Errudite (Wu and colleagues, 2019) argue that error analysis should look at all the cases in a slice rather than a few hand-picked examples, and should state how many cases a claim rests on. A group with 12 cases can show a dramatic error rate by chance; a group with 300 cannot.

Other screens, 0 of 410%

Map, 10 of 1662.5%

Map + ID, 10 of 1376.9%

Recall of the class not completed, by group, with the count beside each bar (bars from source/truth\_data.json). These are the figures of the model without the session-length input, so overall it catches 10 of 57 (17.5%), not 12. Map and ID is a subset of Map, so the groups overlap. Invented for teaching.

### Confidence is not correctness

A histogram of the model’s scores shows how sure it is. Scroll to see whether being sure is justified.

Histogram of scores

\[Grafik/SVG: A histogram of the model's scores in 20 bins from 0 to 1. The top bin, 0.95 to 1.0, holds 289 of the 346 test sessions. — label: 289 · 0 · 0.5 · 1 · score the model gave a session · the top two bins hold 295 of 346 sessions (85%)\]

Most scores sit in the top bins, above 0.9: the model looks very sure.

1 · How sure

Reliability diagram

\[Grafik/SVG: The same model on a reliability diagram: where it said 0.995, the thing happened 0.885 of the time (n = 295). — label: 0 · 0 · 0.25 · 0.25 · 0.5 · 0.5 · 0.75 · 0.75 · 1 · 1 · what it said (average forecast in the group) · what happened (share that came true) · calibrated: on the diagonal · above the line: underconfident · below the line: overconfident · n = 12 · n = 7 · n = 6 · n = 12 · n = 295 · said 0.995, happened 0.885\]

The same model on a reliability diagram: where it said 0.995, the thing happened 0.885 of the time (n = 295).

2 · Is it justified

Sure, and right?

### A histogram of scores

A histogram of the model’s scores shows how sure it is: if most scores sit above 0.9, the model is very sure.

### Only a reliability diagram says if it is right

It does not show whether being sure is justified. Only a check against what happened, the reliability diagram from Mini-lecture A, can show that.

Left: the 20-bin histogram of scores on the 346 test sessions, 289 of them in the top bin (source/display\_data.json). The reliability diagram groups the last two bins together, 6 and 289 sessions, which is the n = 295 of the group at 0.995 (6 plus 289, added on this page). Right: said 0.995, happened 0.885, as in the previous reliability diagram. Invented for teaching.

In class · core 4

Attribution and error analysis

**SHAP** explains the **model**, not the world. A top input can be **leakage**: something the model will not know when it is used.

**Accuracy** means little without the base rate _\[Glosarium — Base rate (laju dasar): How often the outcome happens in the data overall. Bahasa Indonesia: laju dasar.\]_ . Read the row that matters: of the cases you care about, how many did it catch?

> **\[Interaktif — klik "base rate"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Accuracy means little without the base rate. Read the row that matters: of the cases you care about, how many did it catch?

**Error analysis** breaks errors down **by group, with n**. A weak slice disappears in an average.

An **intelligent system** is the model plus the decision it feeds. The display must serve that decision.

Poll: _“Accuracy 83%. Good model? 1 yes, 2 depends on the base rate.”_ The answer is 2.

\[Deskripsi visual: A display serves a decision\]

## Intelligent systems: the display serves a decision

A model on its own decides nothing. It becomes part of an **intelligent system** when its output feeds a decision: the kiosk offers help or does not, the stall cooks 74 portions or 95, a doctor orders a second test or sends the patient home. The question for every model display is therefore not “is this model good?” in general, but “is this model good enough **for this decision**, for **these people**?”

That question changes which display you need. A kiosk that offers help to lost visitors needs to know how many lost visitors the model catches, on every screen, at the moment help can still be offered. It needs scores that mean what they say, so that “offer help below 0.5” picks out visitors who really are at risk. None of the five displays in Round 2 answers that alone. Together, read carefully, they say: not yet.

This is also why the course has spent fourteen weeks on perception. The people who decide whether to switch a model on usually see its displays for a few minutes in a meeting. They read the biggest island, the tallest bar and the largest number. A visualisation designer who knows what those displays hide is the person in the room who can say, precisely, what would have to be shown before anyone should trust the model.

### A reading checklist for model displays

Each row is one display. Read across: what it supports, what it does not, and what to ask for.

Display

Supports claims about

Does not support claims about

Ask for

PCA plot

spread along the two strongest straight-line directions

separation in other directions; how much is hidden, unless you read the %

variance kept per axis; the model’s own scores

t-SNE or UMAP map

which cases are neighbours

group size, distance between groups, importance

a second setting; count and outcome rate per group

SHAP summary

which inputs this model leans on, and in which direction

causes in the world; whether an input should be used

when each input is known; a model without the suspect input

Accuracy or confusion matrix

overall share right; errors per class

performance on small groups; whether it beats the majority answer

the base rate; recall per class and per group, with n

Histogram of scores

how sure the model is

whether being sure is justified

a reliability diagram

Mini-lecture B, section 6, verbatim.

\[Deskripsi visual: Your call\]

Your call

Suppose Kiosk Helper v0 is proposed for switch-on. You have seen its five displays: the t-SNE map, the PCA plot, the SHAP summary, the confusion matrix with its accuracy, and the histogram of scores.

\[Deskripsi visual: gi, thinking\]

The accuracy is 83.2% and most scores are above 0.9. What do you do?

Switch it on. The accuracy is 83.2%.Switch it on for the Map screen only.Not yet. Ask what each display cannot show.Retrain without session length, then switch it on.

> **\[Interaktif — klik "Retrain without session length, then switch it on."\]**
> 
> Right about the leak, wrong about the finish. Without session length the model catches 10 of the 57 lost visitors (17.5%), not 12, and Other screens still shows 0 of 41. Removing the leak makes the number honest; it does not make the model useful for this decision. You would still need the groups with n and a reliability diagram.

> **\[Interaktif — klik "Not yet. Ask what each display cannot show."\]**
> 
> THIS PATH HOLDS
> 
> This path holds. Ask for recall per group with n, a model without session length, and a reliability diagram. Accuracy needs the base rate, and recall for the class you care about (12 of 57). The groups need n beside each bar: Other screens catches 0 of 41 lost visitors. The SHAP summary puts session length on top, an input that does not exist when help can still be offered. The score histogram needs a reliability diagram. Each display supports one narrow claim; together, read carefully, they say: not yet.

> **\[Interaktif — klik "Switch it on for the Map screen only."\]**
> 
> It catches more there, but the slice is small. In the by-group display, Map holds 16 lost visitors and Map and ID holds 13. A group of 12 cases can show a dramatic rate by chance; a group of 300 cannot. The group figures also come from a model with the same leak: it leans on session length, which the kiosk does not know until the visitor leaves.

> **\[Interaktif — klik "Switch it on. The accuracy is 83.2%."\]**
> 
> WHERE THIS PATH BREAKS
> 
> It breaks at the base rate, and at the scores. 83.5% of the 346 test visitors completed their task, so a model that always answered completed would score 83.5%, a little higher than this one. Of the 57 visitors who did not complete, the model caught 12. And a score near 1 is not evidence: where it said 0.995, the thing happened 0.885 of the time (n = 295).
> 
> Try another path

The decision and the four paths are written for this page from sections 4 and 5 of Mini-lecture B. Every number in the feedback is from source/kiosk\_facts.json and source/truth\_data.json. The kiosk is invented for teaching.

\[Deskripsi visual: Resolution\]

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So the question was never “is the number right”. It is “what will the reader do with this picture, and does the picture let them read that off?”

\[Deskripsi visual: ga, cheer\]

Ga

Yes. Turn the question into a count of dots. Judge a forecaster over many days, never one. And for every other display, write the pair of sentences: the display shows that \_\_\_; it does not show \_\_\_, so we would need \_\_\_.

\[Deskripsi visual: Self-check\]

## Self-check

Six questions from the two readings, three from each. Answer in your head first, then reveal the answer.

1.  Question 1
    
    On a 20-dot quantile dotplot, 6 dots lie above 120. What is the chance of more than 120?
    
    Hide the answer
    
    About 6 in 20, so about 3 in 10.
    
2.  Question 2
    
    A stall wants to run out on only 1 day in 4. Which dot of a 20-dot plot gives the number to cook?
    
    Hide the answer
    
    The 15th from the left, so that 5 of the 20 outcomes, 1 in 4, lie above it.
    
3.  Question 3
    
    A forecast was exceeded on the day it was made for. Was it wrong?
    
    Hide the answer
    
    One day cannot tell; a forecast can only be judged over many days.
    
4.  Question 4
    
    Name two things island size on a t-SNE map does not tell you.
    
    Hide the answer
    
    How many cases the group holds; how varied or important it is.
    
5.  Question 5
    
    An input sits at the top of a SHAP summary. Why does that not show it causes the outcome?
    
    Hide the answer
    
    SHAP explains how the model uses inputs, not how the world works; the input may follow from the outcome or be leakage.
    
6.  Question 6
    
    83.5% of visitors complete their task and the model’s accuracy is 83.2%. What do you conclude?
    
    Hide the answer
    
    It does no better than always answering “completed”; look at how many non-completers it catches.
    

> **\[Interaktif — klik "Show the answer"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Show the answer

\[Deskripsi visual: Reflection\]

Take the model output you will visualise for Individual Assignment 4 (b). Say how you would draw its uncertainty, and what the reader will do with the picture. Then write the pair of sentences for one display you will use: The display shows that \_\_\_. It does not show \_\_\_, so we would need \_\_\_.

Nobody marks this. It stays in your browser, and it is a first draft of your reading for Individual Assignment 4 (b).

0 words of 30Saved on this device

\[Deskripsi visual: Three things to carry forward\]

## Three things to carry forward

1.  01
    
    A forecast is a distribution: a spread of possible tomorrows, each with a likelihood. Draw the spread. Twenty dots turn a probability into a count, and the number a decision needs, such as the 15th dot, can be read straight off the picture.
    
2.  02
    
    Judge a forecaster over many days, never one. Calibration asks whether, of all the times it said “1 in 4”, it happened about 1 in 4. Read the n beside each point, and check every confidence against a reliability diagram.
    
3.  03
    
    Each model display shows some things and hides others. Write the pair: the display shows that \_\_\_; it does not show \_\_\_, so we would need \_\_\_. Projections, attributions and accuracies each support one narrow claim, and a decision needs more than one display.
    

\[Deskripsi visual: ga, cheer\]

Carries forward

Into Individual Assignment 4 (b), where you visualise a model’s behaviour and uncertainty, and into the evaluation part of the final project. Bring the pair of sentences with you: the display shows that \_\_\_; it does not show \_\_\_, so we would need \_\_\_.

![](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Information Visualization (EA234506), Week 14 of 16. Prepared for classroom use. Lecturer’s prose is kept verbatim from Mini-lecture A and Mini-lecture B, including the four in-class core blocks. The three Gi and Ga dialogues, the four decision paths, the timeline summaries and every figure caption are written for this page. Every chart was drawn for it in SVG from invented teaching data (the forecast values of Mini-lecture A, and the kiosk files exported by kiosk\_model.py in the Week 14 source folder), and none is traced from a paper or from Ware. Sources, as cited in the readings: Fernandes, Walls, Munson, Hullman and Kay (2018), CHI 2018; Guo, Pleiss, Sun and Weinberger (2017), ICML 2017; Hullman, Resnick and Adar (2015), PLOS ONE 10(11); Kay, Kola, Hullman and Munson (2016), CHI 2016; Amershi et al. (2015), CHI 2015; Kaufman, Rosset, Perlich and Stitelman (2012), ACM TKDD 6(4); Lundberg and Lee (2017), NeurIPS 30; McInnes, Healy and Melville (2018), arXiv:1802.03426; van der Maaten and Hinton (2008), JMLR 9; Wattenberg, Viégas and Johnson (2016), Distill; Wu, Ribeiro, Heer and Weld (2019), ACL 2019; Ware (2020), Information Visualization: Perception for Design, 4th ed.