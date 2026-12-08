# What a Chart Gives to a Reader Who Cannot See It · EA234506 Week 11

Sumber: https://giga-iv.github.io/course/lectures/w11-what-a-chart-gives/index.html

[Skip to the lecture](https://giga-iv.github.io/course/lectures/w11-what-a-chart-gives/index.html#hook)

\[Deskripsi visual: Back to the EA234506 course index\]

[![GIGA](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)

\[Gambar: GIGA\]

EA234506  
Information Visualization · GIGA](https://giga-iv.github.io/course/index.html "Back to the course index")Your call

Lab theme

\[Deskripsi visual: Sections\]

\[Deskripsi visual: Cover\]

Information Visualization · EA234506Week 11 of 16 · four 2-minute blocks

# What a chart gives to a reader who cannot see it

Accessible and inclusive visualisation: describing charts in words, structuring them for screen readers, hearing data, and writing labels people can use. For ten weeks this course has treated a visualisation as something a person looks at. That was deliberate: perception is the standard we use to judge a chart. But it leaves a question we have not asked.

Begin the lectureScroll at your own pace, the page holds your place. Sound plays only when you press a play button.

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
3.  03Four things a description can carry
4.  04Hear the data
5.  05A chart you can move through
6.  06Labels are controls
7.  07Your call
8.  08Resolution
9.  09Reflection
10.  10Three things to carry forward

Outcome (CPMK 3, Sub-CPMK 2 and 5): _Evaluate and improve the accessibility of an information visualisation design._ Session: Wednesday 11 November 2026, online, on Zoom. Reading: Lundgard and Satyanarayan (2022), _Accessible visualization via natural language descriptions: a four-level model of semantic content_, sections 1 to 4. Optional: Zong, Lee, Lundgard, Jang, Hajas and Satyanarayan (2022), _Rich screen reader experiences for accessible data visualization_.

\[Deskripsi visual: Why it matters\]

## A chart without words fails the minimum

Readers who use a screen reader _\[Glosarium — Screen reader (pembaca layar): Software that reads the screen aloud or in braille. Bahasa Indonesia: pembaca layar.\]_ get from a chart only the words someone wrote for it. Three numbers from the reading frame the week: one rule, and two studies of the readers it protects. None is a measurement from this course. The words a chart needs are its text alternative _\[Glosarium — Text alternative (teks alternatif): Words that stand in for a non-text element such as a chart. Bahasa Indonesia: teks alternatif.\]_ .

> **\[Interaktif — klik "screen reader"\]**
> 
> get from a chart only the words someone wrote for it. Three numbers from the reading frame the week: one rule, and two studies of the readers it protects. None is a measurement from this course. The words a chart needs are its text alternative.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Readers who use a screen reader get from a chart only the words someone wrote for it. Three numbers from the reading frame the week: one rule, and two studies of the readers it protects. None is a measurement from this course. The words a chart needs are its text alternative.
> 
> 26 blind

1.1.1

WCAG 2.2 Success Criterion 1.1.1, Non-text Content

Level A, the minimum level. A chart without a text alternative fails the minimum. Source: W3C (2023).

30 blind

Blind readers, compared with 90 sighted readers

Lundgard and Satyanarayan asked 30 blind readers and 90 sighted readers to rank descriptions containing different levels. The two groups disagreed sharply. Source: Lundgard and Satyanarayan (2022).

13

Blind and low-vision readers evaluated the prototypes

Zong and colleagues tested their designs for structure, navigation and description with 13 blind and low-vision readers. Source: Zong et al. (2022).

\[Deskripsi visual: Gi's question\]

\[Deskripsi visual: gi, confused\]

\[Grafik/SVG — label: ?\]

Gi

For ten weeks this course has treated a visualisation as something a person looks at. What does a chart give to a person who cannot see it?

\[Deskripsi visual: ga, thinking\]

Ga

The honest answer, for most charts on the web, is nothing at all. A chart published as an image with no text alternative reaches a screen reader as the word "image", or as its file name.

\[Deskripsi visual: gi, thinking\]

Gi

And the 3D building on the IF E-Kiosk? It is a chart too.

\[Deskripsi visual: ga, aha\]

\[Grafik/SVG — label: !\]

Ga

A chart drawn in a canvas element is by default not in the page’s accessibility tree, so a screen reader may announce nothing. The information is there, on the screen, and a whole group of readers is outside it. This session is about what it takes to let them in.

In class · core 1

What a chart gives to a reader who cannot see it

A chart as an image with no text alternative: a screen reader says **“image”**, or the file name.

A chart drawn in a **canvas** (like the kiosk’s 3D building): by default, **nothing**.

Who is left out: blind and low-vision readers, readers with colour-vision deficiency, and anyone who has lost the visual channel for a moment.

**WCAG SC 1.1.1, Level A:** every non-text element has a text alternative that serves the **equivalent purpose**.

Equivalent purpose means the reader can **do** with your words what a sighted reader does with your chart.

\[Deskripsi visual: Four things a description can carry\]

## Four things a description can carry

The W3C asks for two parts: a short text alternative that identifies the image and its main point, and a long description _\[Glosarium — Long description (deskripsi panjang): A fuller text or table that carries a complex image's information. Bahasa Indonesia: deskripsi panjang.\]_ that gives the information the chart carries. What goes in it? Lundgard and Satyanarayan (2022) sorted every sentence of a large corpus of descriptions by the kind of content it carries, and found four levels. The levels are not a ranking of quality. They are four separate things a description can contain, and four separate things it can forget.

> **\[Interaktif — klik "long description"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The W3C asks for two parts: a short text alternative that identifies the image and its main point, and a long description that gives the information the chart carries. What goes in it? Lundgard and Satyanarayan (2022) sorted every sentence of a large corpus of descriptions by the kind of content it carries, and found four levels. The levels are not a ranking of quality. They are four separate things a description can contain, and four separate things it can forget.

\[Grafik/SVG — label: Weekly library loans, level 1: what the chart is made of (illustrative data) · Level 1, construction: A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis. Level 2, statistics: Loans are highest in week 7, about 900, and lowest in week 1, about 150. Level 3, patterns: Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week. Level 4, context: So the library needs more staff in the middle of the semester. This figure highlights the title, the axes and their ranges. The figure is labelled illustrative data. · Weekly library loans · over one semester · ILLUSTRATIVE DATA · 0 · 500 · 1,000 · 1 · 7 · 14 · Week · Loans · Type: line chart · x-axis: week, 1 to 14 · y-axis: loans, 0 to 1,000\]

1 · Construction

\[Grafik/SVG — label: Weekly library loans, level 2: highest and lowest (illustrative data) · Level 1, construction: A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis. Level 2, statistics: Loans are highest in week 7, about 900, and lowest in week 1, about 150. Level 3, patterns: Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week. Level 4, context: So the library needs more staff in the middle of the semester. This figure marks the highest value in week 7 and the lowest in week 1. The figure is labelled illustrative data. · Weekly library loans · over one semester · ILLUSTRATIVE DATA · 0 · 500 · 1,000 · 1 · 7 · 14 · Week · Loans · Highest: about 900, week 7 · Lowest: about 150, week 1\]

2 · Statistics

\[Grafik/SVG — label: Weekly library loans, level 3: the pattern and the exception (illustrative data) · Level 1, construction: A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis. Level 2, statistics: Loans are highest in week 7, about 900, and lowest in week 1, about 150. Level 3, patterns: Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week. Level 4, context: So the library needs more staff in the middle of the semester. This figure marks the rise, the fall and the drop in exam week. The figure is labelled illustrative data. · Weekly library loans · over one semester · ILLUSTRATIVE DATA · 0 · 500 · 1,000 · 1 · 7 · 14 · Week · Loans · Exam week: one drop · Rises steadily · then falls\]

3 · Patterns

\[Grafik/SVG — label: Weekly library loans, level 4: context from outside the chart (illustrative data) · Level 1, construction: A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis. Level 2, statistics: Loans are highest in week 7, about 900, and lowest in week 1, about 150. Level 3, patterns: Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week. Level 4, context: So the library needs more staff in the middle of the semester. This figure sets the writer’s conclusion in a box outside the chart. The figure is labelled illustrative data. · Weekly library loans · ILLUSTRATIVE DATA · NOT IN THE CHART: THE WRITER’S CONCLUSION · So the library needs more staff in the middle · of the semester.\]

4 · Context

Level by level

### Level 1 · Construction properties

What the chart is made of: the chart type, the title, the axes and their ranges, the encodings, the legend. “A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis.”

### Level 2 · Statistical concepts and relations

Descriptive statistics and comparisons: extremes, ranges, averages, differences, correlations. “Loans are highest in week 7, about 900, and lowest in week 1, about 150.”

### Level 3 · Perceptual and cognitive phenomena

What a sighted reader perceives at a glance: trends, patterns, clusters, exceptions, the overall shape. “Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week.”

### Level 4 · Contextual and domain-specific insights

Explanation and meaning that come from outside the chart: causes, consequences, what the reader should conclude. “So the library needs more staff in the middle of the semester.”

Figures drawn for this page. They are labelled illustrative data: only the shape and the two values in the reading’s example sentences (about 900 in week 7, about 150 in week 1) come from the reading. The other twelve weekly values and the axis ranges are invented to fit them. The four quoted sentences are the reading’s own.

Levels 1 and 2 come from the chart’s specification and data, so a computer can generate them. Level 3 comes from perception, which is exactly what a blind reader cannot do for themselves. Level 4 comes from knowledge of the world, and is where the writer’s opinion enters.

In class · core 2

Four things a description can carry

**Level 1 · Construction:** chart type, axes, encodings. _“A line chart of \_\_\_ by \_\_\_.”_

**Level 2 · Statistics:** extremes, ranges, comparisons. _“Highest \_\_\_, lowest \_\_\_.”_

**Level 3 · Patterns:** the trend and the exception a sighted reader sees at a glance.

**Level 4 · Context:** causes, meaning, what to conclude.

Each level can be forgotten separately. Level 1 alone helps almost nobody.

Lundgard and Satyanarayan asked 30 blind and 90 sighted readers which levels they found useful. The answer is in the decision further down this page.

\[Deskripsi visual: Hear the data\]

## Hear the data

Sonification _\[Glosarium — Sonification (sonifikasi): Conveying data with non-speech sound. Bahasa Indonesia: sonifikasi.\]_ is the use of non-speech sound to convey information. Its most common form, parameter mapping _\[Glosarium — Parameter mapping (pemetaan parameter): Assigning a data dimension to a property of sound. Bahasa Indonesia: pemetaan parameter.\]_ , assigns a data dimension to a property of sound. For a line chart, the usual mapping is: **time on the x-axis** becomes time in the sound, so the first value plays first and the last value plays last; **the value on the y-axis** becomes pitch _\[Glosarium — Pitch (tinggi nada): How high or low a sound is heard. Bahasa Indonesia: tinggi nada.\]_ : a higher value plays a higher note.

> **\[Interaktif — klik "parameter mapping"\]**
> 
> , assigns a data dimension to a property of sound. For a line chart, the usual mapping is: time on the x-axis becomes time in the sound, so the first value plays first and the last value plays last; the value on the y-axis becomes pitch: a higher value plays a higher note.

> **\[Interaktif — klik "Sonification"\]**
> 
> is the use of non-speech sound to convey information. Its most common form, parameter mapping, assigns a data dimension to a property of sound. For a line chart, the usual mapping is: time on the x-axis becomes time in the sound, so the first value plays first and the last value plays last; the value on the y-axis becomes pitch: a higher value plays a higher note.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Sonification is the use of non-speech sound to convey information. Its most common form, parameter mapping, assigns a data dimension to a property of sound. For a line chart, the usual mapping is: time on the x-axis becomes time in the sound, so the first value plays first and the last value plays last; the value on the y-axis becomes pitch: a higher value plays a higher note.

Three charts, three clips

Press play. Clips 1 and 3 each match one of the charts. Choose the chart you think it plays, and the matching line then lights up note by note as the sound plays. Clip 2 has no picture: write what you heard, then reveal the line. Nothing plays until you press a play button, and every control works from the keyboard.

\[Grafik/SVG — label: Chart A, a line chart of twelve values (illustrative data) · Level 1, construction: A line chart of twelve values, one per note: time runs left to right on the x-axis and the value, from 0 to 100, runs up the y-axis. Level 2, statistics: The first value is 10 and the last is 92, and each value is higher than the one before. Level 3, patterns: The line rises steadily from low to high. Level 4, context: A rising line becomes a rising melody. This is an illustrative series made for teaching, not real data, and it has no clip of its own. · 0 · 100 · 12 values, in order\]

**Chart A**, no clip of its own

\[Grafik/SVG — label: Chart B, a line chart of twelve values (illustrative data) · Level 1, construction: A line chart of twelve values, one per note: time runs left to right on the x-axis and the value, from 0 to 100, runs up the y-axis. Level 2, statistics: The first value is 15, the highest is 92 at the seventh value, and the last is 18. Level 3, patterns: The line rises to a peak in the middle, then falls back. Level 4, context: A peak becomes a note that rises and falls back. This is an illustrative series made for teaching, not real data. · 0 · 100 · 12 values, in order\]

**Chart B**

\[Grafik/SVG — label: Chart C, a line chart of twelve values (illustrative data) · Level 1, construction: A line chart of twelve values, one per note: time runs left to right on the x-axis and the value, from 0 to 100, runs up the y-axis. Level 2, statistics: The first value is 85, the lowest is 18 at the sixth value, and the last is 90. Level 3, patterns: The line falls to a low in the middle, then recovers. Level 4, context: A dip becomes a dip in pitch. This is an illustrative series made for teaching, not real data. · 0 · 100 · 12 values, in order\]

**Chart C**

Illustrative series made for teaching, not real data (series file for the three clips). The y-axis runs from 0 to 100: value 0 plays 220 Hz, value 100 plays 880 Hz. The two reference tones at the start of every clip are the bottom and the top of that axis.

-   Clip 1
    
    **What it plays.** Two reference tones, the lowest pitch (220 Hz) and then the highest (880 Hz), then twelve notes of 0.6 seconds, one per value, in order. About 8 seconds. It matches one of charts A, B and C.
    
    Play clip 1Stopped
    
    Which chart does clip 1 play?
    
    Chart AChart BChart C
    
    Show the answer without guessing
    
    Clip 1 plays chart B. It rises to a peak in the middle, then falls back.
    

> **\[Interaktif — klik "C"\]**
> 
> Not chart C. Clip 1 plays chart B. It rises to a peak in the middle, then falls back.

> **\[Interaktif — klik "B"\]**
> 
> Chart B. It rises to a peak in the middle, then falls back.

> **\[Interaktif — klik "A"\]**
> 
> Not chart A. Clip 1 plays chart B. It rises to a peak in the middle, then falls back.

-   Clip 2, the mystery clip
    
    **What it plays.** Two reference tones, the lowest pitch (220 Hz) and then the highest (880 Hz), then twelve notes of 0.6 seconds, one per value, in order. About 8 seconds. There is no picture for this clip until you reveal it.
    
    Play clip 2Stopped
    
    Before you reveal it, write one sentence about what you heard.
    
    Line revealed
    
    Clip 2 plays the line below. It is flat for most of the time, then rises sharply in the last three values.
    
    \[Grafik/SVG — label: Chart M, a line chart of twelve values (illustrative data) · Level 1, construction: A line chart of twelve values, one per note: time runs left to right on the x-axis and the value, from 0 to 100, runs up the y-axis. Level 2, statistics: The first nine values stay between 20 and 22, then the last three are 40, 70 and 95. Level 3, patterns: The line is flat for most of the time, then rises sharply at the end. Level 4, context: An outlier is a note that jumps out. This is an illustrative series made for teaching, not real data. · 0 · 100 · 12 values, in order\]
    
    The line behind clip 2. Illustrative series made for teaching, not real data.
    

> **\[Interaktif — klik "Reveal the line"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Reveal the line

-   Clip 3
    
    **What it plays.** Two reference tones, the lowest pitch (220 Hz) and then the highest (880 Hz), then twelve notes of 0.6 seconds, one per value, in order. About 8 seconds. It matches one of charts A, B and C.
    
    Play clip 3Stopped
    
    Which chart does clip 3 play?
    
    Chart AChart BChart C
    
    Show the answer without guessing
    
    Clip 3 plays chart C. It falls to a low in the middle, then recovers.
    

> **\[Interaktif — klik "C"\]**
> 
> Chart C. It falls to a low in the middle, then recovers.

> **\[Interaktif — klik "B"\]**
> 
> Not chart B. Clip 3 plays chart C. It falls to a low in the middle, then recovers.

> **\[Interaktif — klik "A"\]**
> 
> Not chart A. Clip 3 plays chart C. It falls to a low in the middle, then recovers.

### Three design decisions

**Pitch is perceived as ratios, not differences.** The step from 220 Hz to 440 Hz sounds the same size as the step from 440 Hz to 880 Hz (each is one octave). So data is usually mapped to pitch on a logarithmic scale, and the range is kept to two or three octaves so that every note is comfortable to hear. The clips in class map 0 to 100 onto two octaves, from 220 Hz to 880 Hz.

**Polarity _\[Glosarium — Polarity (polaritas): Whether "more" maps to higher or lower pitch. Bahasa Indonesia: polaritas.\]_ is not always obvious.** For most quantities listeners expect “more” to sound “higher”, but Walker (2002) found that listeners do not agree on polarity for every kind of data dimension. Test it, or say it: “higher pitch means more rain”.

> **\[Interaktif — klik "Polarity"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Polarity is not always obvious. For most quantities listeners expect “more” to sound “higher”, but Walker (2002) found that listeners do not agree on polarity for every kind of data dimension. Test it, or say it: “higher pitch means more rain”.

**A sound needs context, as a chart needs axes.** Without a reference, a listener cannot tell whether a note is high or low. The clips in class begin with two short reference tones, the lowest and the highest pitch of the scale, which act like the bottom and top of the y-axis. Other forms of auditory context are ticks for each time step and a different sound for a second data series.

Value 0220 Hz

Value 50440 Hz

Value 100880 Hz

Frequency played for three values on the 0 to 100 scale, from the series file: frequency = 220 × 4^(value/100). Each step of 50 doubles the frequency, so the ear hears two equal steps although the second is twice as far in hertz (+220, then +440). Source: the series file for the three clips, and the reading, section 4.1.

Sonification is good at exactly what a table is bad at: **trends, shapes and exceptions**, perceived in seconds. It is poor at exact values. Nobody can hear that a note means 17.3. Apple’s VoiceOver offers Audio Graphs for charts in apps that support it (since iOS 15), and charting libraries such as Highcharts include sonification modules. It is a supplement to a description, not a replacement: the description says what the chart is, and the sound lets the reader feel its shape.

Sound is not the only alternative channel. Tactile graphics _\[Glosarium — Tactile graphic (grafik taktil): A chart made to be read by touch. Bahasa Indonesia: grafik taktil.\]_ , printed on swell paper, embossed, or 3D-printed, let a reader trace a line or feel the height of bars with their fingers. Haptic feedback on a phone or a controller can vibrate when a finger crosses a data point. Physicalisations turn data into objects you can hold. The general principle is the same as in sonification: choose the channel that carries the **task**. A trend wants sound or touch; a single value wants words.

> **\[Interaktif — klik "Tactile graphics"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Sound is not the only alternative channel. Tactile graphics, printed on swell paper, embossed, or 3D-printed, let a reader trace a line or feel the height of bars with their fingers. Haptic feedback on a phone or a controller can vibrate when a finger crosses a data point. Physicalisations turn data into objects you can hold. The general principle is the same as in sonification: choose the channel that carries the task. A trend wants sound or touch; a single value wants words.

\[Deskripsi visual: A chart you can move through\]

## A chart you can move through

A description, however good, is still a single block of text read once from start to end. A sighted reader does not read a chart that way. They glance at the whole, then look closer at one region, then compare two points, then go back to the whole. Can a screen-reader user do the same? Zong and colleagues (2022) designed and tested chart experiences for screen readers that try to make this possible. They identified three **design dimensions**: structure, navigation and description. The structure they used is what a screen reader finds in the page’s accessibility tree _\[Glosarium — Accessibility tree (pohon aksesibilitas): The structure of a page that assistive technology reads. Bahasa Indonesia: pohon aksesibilitas.\]_ .

> **\[Interaktif — klik "accessibility tree"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> A description, however good, is still a single block of text read once from start to end. A sighted reader does not read a chart that way. They glance at the whole, then look closer at one region, then compare two points, then go back to the whole. Can a screen-reader user do the same? Zong and colleagues (2022) designed and tested chart experiences for screen readers that try to make this possible. They identified three design dimensions: structure, navigation and description. The structure they used is what a screen reader finds in the page’s accessibility tree.

\[Deskripsi visual: Diagram of a chart as a tree, scrollable\]

\[Grafik/SVG — label: One chart drawn as a tree for a screen reader (illustrative) · Level 1, construction: A tree diagram of one chart, drawn in four rows: the chart summary at the top, then the axes and the legend, then intervals, then individual data points. Level 2, statistics: The tree has one root, three boxes in the second row (an x-axis for weeks, a y-axis for loans, and a legend that this chart does not have), two intervals under the x-axis, and one data point under each: week 1, about 150, and week 7, about 900. Level 3, patterns: The tree widens from one summary at the top to single points at the bottom. Three kinds of arrow run through it: down and up between rows, left and right between neighbouring intervals, and a jump straight to the maximum. A speech bubble shows what the screen reader says at a place. Level 4, context: The structure is the same overview-first principle that guides visual design; only the channel changes. · Illustrative tree for one chart · ROOT · AXES, LEGEND · INTERVALS · POINTS · Chart summary · x-axis · weeks · y-axis · loans · Legend · none in this chart · Weeks 1 to 5 · Weeks 6 to 10 · Week 1: about 150 · Week 7: about 900 · Jump to maximum · WHAT THE SCREEN READER SAYS · Root: a summary. · Interval: its range and an average. · Point: its values. Week 7, about 900. · THREE KINDS OF MOVE · Structural · Spatial · Targeted\]

123

> **\[Interaktif — klik "2"\]**
> 
> 2\. Navigation
> 
> Navigation is how the reader moves through that structure. A reader can move structurally (down into more detail, up to the overview), spatially (left and right along an axis, to the neighbouring interval), or by a targeted jump (straight to a named point or to the maximum).

> **\[Interaktif — klik "1"\]**
> 
> 1\. Structure
> 
> Structure is how the chart’s information is organised for a screen reader. Their prototypes organised a chart as a tree: the root is the chart as a whole, with a summary; below it are the axes and the legend; below each axis are intervals, such as months or ranges of values; and below each interval are the individual data points.
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> Select a numbered point to read its annotation.

**3\. Description**

Description is what the screen reader says at each place in the structure: what content, in what order, and how much detail. At the root, a summary; at an interval, its range and a statistic such as its average; at a point, its values.

Original diagram drawn for this page, after the structure, navigation and description model in the reading (Zong et al., 2022, section 3). It is not traced from the paper, and the chart it describes is the illustrative library chart above. Select a numbered point to read the three design dimensions.

They evaluated prototypes with 13 blind and low-vision readers. The designs helped readers form a spatial understanding of the data, focus on the data of interest at different levels of detail, and feel more in control of their analysis, rather than receiving a fixed paragraph. The open-source library **Olli**, from the same research group, applies these ideas to charts made with common web visualisation libraries.

Two lessons follow for any interactive visualisation, including the kiosk. First, **a single alt text is the minimum, not the goal**: a display people explore deserves a structure people can explore. Second, **the same overview-first principle** that guides visual design (Shneiderman’s mantra: overview first, zoom and filter, then details on demand) works for a listener too. The structure is the same; only the channel changes.

In class · core 3

A chart you can move through, a chart you can hear

**Structure, navigation, description** (Zong et al., 2022): organise the chart as a tree (overview, axes, intervals, points); let the reader move **down** for detail, **sideways** along an axis, or **jump** to a target; say the right thing at each place.

**Sonification:** time on x becomes time in sound; the value becomes **pitch**. Good for trends and exceptions, poor for exact values.

Pitch is heard as **ratios**, so map values on a log scale over two or three octaves. A sound needs **context**, like a chart needs axes: reference tones at the start.

\[Deskripsi visual: Labels are controls\]

## Labels are controls

In Week 9 you read Ware’s Chapter 9: words and images do different jobs, and a visualisation that needs a label to be understood should get one. In an interactive display, words have a second job. They are the **controls**. A floor button labelled “Lantai 2”, a panel heading “Sedang berlangsung”, a course code “SBD C” on a room: each is a promise about what the reader will find or what will happen when they touch it. When the promise is unclear, the visual design underneath cannot save it.

Four checks for any label

The international standard ISO 24495-1:2023, Plain language, defines plain language _\[Glosarium — Plain language (bahasa lugas): Wording readers can find, understand and use. Bahasa Indonesia: bahasa lugas.\]_ by its effect: readers can find what they need, understand it, and use it. For interface text, that gives four checks.

> **\[Interaktif — klik "plain language"\]**
> 
> _Teks yang tampil sebelum klik ini (tampilan alternatif):_
> 
> The international standard ISO 24495-1:2023, Plain language, defines plain language by its effect: readers can find what they need, understand it, and use it. For interface text, that gives four checks.

1.  Check 1
    
    It says what happens, or what is there.
    
    “Show my room on the map”, not “Go”.
    
2.  Check 2
    
    It uses the reader’s words, not the system’s.
    
    A visitor looks for “Ruang dosen”, not for the room type code in the database.
    
3.  Check 3
    
    It uses the same word for the same thing, everywhere.
    
    Synonyms that a writer adds for variety cost a reader a second search.
    
4.  Check 4
    
    It puts the most important word first.
    
    Readers and screen-reader users both scan the beginning of a label and skip the rest.
    

\[Deskripsi visual: Table of labels and the WCAG criteria they meet or fail, scrollable\]

Interface text is also the part of a visualisation that a screen reader reads aloud. Each row is an example from the reading, with the WCAG 2.2 criterion that applies.

Label or control

What the reader gets

Verdict

“Info” as a panel heading

The topic or purpose is not stated.

Fails the spirit of SC 2.4.6 Headings and Labels (AA). “Classes now in this room” passes.

A QR code with no words beside it

An input with no instruction.

SC 3.3.2 Labels or Instructions (A) asks for labels or instructions when content requires user input.

Visible text “Lantai 2”, accessible name “floor-btn-2”

A voice-control user who says “tap Lantai 2” cannot reach it.

Fails SC 2.5.3 Label in Name (A).

“Kembali” in one place and “Home” in another

Two words for one thing.

Fails SC 3.2.4 Consistent Identification (AA).

An English label on an Indonesian page, language not declared

A screen reader set to Indonesian reads it with Indonesian pronunciation.

SC 3.1.1 Language of Page (A) and SC 3.1.2 Language of Parts (AA) ask for the language to be determined by software.

A button with an icon and no text

It has no accessible name, so a screen reader announces “button”.

Words are part of the control. A label that is clear because of its position on screen (“More”) is meaningless when heard on its own.

“HF” or “SBD C” on a room

A first-time visitor cannot expand it.

SC 3.1.4 Abbreviations (AAA) asks for a mechanism for the expanded form.

### Two languages

A public display in Indonesia serves readers who read Bahasa Indonesia comfortably and readers who do not: international students, guests, visiting examiners. A second language is an accessibility feature, and the way to add it follows from the criteria above: put the second language **beside** the first rather than instead of it, keep the same word order in both so that the eye can match them, and declare the language of each so that a screen reader pronounces each correctly. Translating every label also exposes labels that were unclear in the first language: if you cannot decide how to translate a label, the label was not clear.

### Whatever needs learning is taught in place

Every alternative channel asks something of the reader: they have to **learn** it. A listener hearing a sonification for the first time does not yet know that the two opening tones are the bottom and top of the scale. A public display such as the kiosk is used mostly by people who will see it once, so it cannot rely on anything they have to learn beforehand. Whatever needs learning must be taught **in place**: a one-line hint, a spoken instruction at the start, a legend for the sound. The accessible version of a visualisation is only accessible if a new reader can learn it in the time they have.

In class · core 4

Labels are controls

In an interactive display, words are **promises** about what you will find or what will happen.

Four checks for any label: it says **what happens**; it uses the **reader’s words**; the **same word** for the same thing everywhere; the **important word first**.

WCAG: labels describe their purpose (SC 2.4.6); the visible label is inside the accessible name (SC 2.5.3); same function, same name (SC 3.2.4); declare each language (SC 3.1.1, 3.1.2).

A second language goes **beside** the first, not instead of it.

\[Deskripsi visual: Your call\]

Your call

The library chart from earlier in the page is going on a website with no description. You have 50 words to describe it for a blind reader, and you cannot say everything.

\[Grafik/SVG — label: Weekly library loans over one semester (illustrative data) · Level 1, construction: A line chart of weekly library loans over one semester, with weeks on the x-axis and the number of loans on the y-axis. Level 2, statistics: Loans are highest in week 7, about 900, and lowest in week 1, about 150. Level 3, patterns: Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week. Level 4, context: So the library needs more staff in the middle of the semester. The figure is labelled illustrative data. · Weekly library loans · over one semester · ILLUSTRATIVE DATA · 0 · 500 · 1,000 · 1 · 7 · 14 · Week · Loans\]

\[Deskripsi visual: gi, thinking\]

Which level do you spend your 50 words on?

All on Level 1: type, title, axes, legendOne clause of Level 1, then numbers, then shapeMostly the conclusion: what the library should doRead the values out, week by week

> **\[Interaktif — klik "Read the values out, week by week"\]**
> 
> This is a data table spoken aloud. A table is useful for retrieving a single value. It is a poor way to find a trend: the listener must hold the numbers in memory and work out the shape, and fifty words will not reach the end of a long series.

> **\[Interaktif — klik "Mostly the conclusion: what the library should do"\]**
> 
> A sighted writer tends to write what they themselves find most useful, which is the story. Blind readers rated Level 4 among the least useful and asked for facts. This description also leaves no numbers or shape to check the conclusion against, so the reader must take the author’s word.

> **\[Interaktif — klik "One clause of Level 1, then numbers, then shape"\]**
> 
> THIS PATH HOLDS
> 
> This path holds. Level 1 in one clause places everything that follows. Level 2 gives the extremes with numbers. Level 3 gives the pattern and its one exception, which a sighted reader sees at once and a blind reader cannot. Level 4 is left to the surrounding text.

> **\[Interaktif — klik "All on Level 1: type, title, axes, legend"\]**
> 
> WHERE THIS PATH BREAKS
> 
> This is a longer version of “Bar chart showing data”. Level 1 on its own is of little use: knowing that a chart is a line chart with weeks on the x-axis tells you almost nothing about the data. The reader cannot find the extreme or see the trend, so the words are not an equivalent alternative.
> 
> Try another path

What the correct path looks like

> A line chart of weekly library loans over one semester, weeks on the x-axis, loans on the y-axis. Highest in week 7, about 900; lowest in week 1, about 150. Loans rise steadily to the middle of the semester, then fall, with one drop in the exam week.

Built from the reading’s four example sentences, with Level 4 left out because the article around the chart can make the argument. 48 words.

Writing a description that works

1.  1
    
    **Start with Level 1, briefly.** One clause for the chart type and what is on each axis. Without it the reader cannot place anything that follows. “A \_\_\_ chart of \_\_\_ by \_\_\_.”
    
2.  2
    
    **Give the extremes and the range with numbers (Level 2).** Rounded numbers are fine. “Highest \_\_\_ at \_\_\_; lowest \_\_\_ at \_\_\_.”
    
3.  3
    
    **Say the overall pattern and the one exception (Level 3).** The exception is what a sighted reader notices first and a writer most often forgets. “\_\_\_ rises from \_\_\_ to \_\_\_, except \_\_\_.”
    
4.  4
    
    **Keep Level 4 short or leave it to the surrounding text.** If the article around the chart already makes the argument, the description does not need to repeat it.
    
5.  5
    
    **Order matters.** A screen reader reads from beginning to end and cannot skip to the interesting part. Put the overview first, the detail after.
    
6.  6
    
    **Write for the ear.** Spell out units (“kilometres”, not “km” if the screen reader would read it as “k m”), avoid symbols a speech engine reads strangely, and keep sentences short.
    

\[Deskripsi visual: Resolution\]

\[Deskripsi visual: gi, aha\]

\[Grafik/SVG — label: !\]

Gi

So my question has an answer, but it is not one thing. A chart gives a reader who cannot see it exactly what we write, structure and sound into it, and no more.

\[Deskripsi visual: ga, cheer\]

Ga

Yes. Equivalent purpose: the reader can do with your words what a sighted reader does with your chart. A visualisation is a way of getting information into a mind. Vision is the widest channel into most minds. It is not the only one, and a good designer checks what happens to the information when that channel is missing.

\[Deskripsi visual: Reflection\]

Pick one chart you have made or will publish, such as one from your kiosk study. Write its description in 50 words or fewer: Level 1 in one clause, then the extremes with numbers, then the pattern and its one exception. Then name one thing a sighted reader gets from the chart that your words do not.

Nobody marks this. It stays in your browser, and you will want it for every chart you publish after this course.

0 words of 30Saved on this device

\[Deskripsi visual: Three things to carry forward\]

## Three things to carry forward

1.  01
    
    A chart as an image with no text alternative is “image” to a screen reader, and a chart in a canvas may be nothing at all. WCAG SC 1.1.1 (Level A) asks for equivalent purpose: the reader can do with your words what a sighted reader does with your chart.
    
2.  02
    
    A description carries four separate things: construction, statistics, patterns and context. Start with Level 1 briefly, give extremes with numbers, give the pattern and its exception, and keep Level 4 short. Blind readers valued statistics and trends, and rated the author’s conclusions among the least useful.
    
3.  03
    
    A single alt text is the minimum, not the goal. Structure, navigation and description let a reader move through a chart, and sonification lets them hear trends and exceptions but not exact values. Labels are controls: say what happens, use the reader’s words, and teach anything new in place.
    

\[Deskripsi visual: ga, cheer\]

Carries forward

Into Quiz 7 (Week 12, on weeks 11 and 12), the evaluation section of your final project in Week 16, and every chart you publish after this course. Sections 1 to 6 of the reading are examinable.

![](https://giga-iv.github.io/course/_ds/assets/logos/giga-mark.svg)Graphics, Interaction, Games & Analytics · Institut Teknologi Sepuluh Nopember

Information Visualization (EA234506), Week 11 of 16. Prepared for classroom use. Lecturer’s prose is kept verbatim from the Week 11 reading, Accessible and Inclusive Visualisation, including its four in-class core blocks. Every figure on this page was drawn for it and is labelled illustrative: the library chart is invented apart from the two values and the shape in the reading’s examples, the charts A, B, C and the clip 2 line use the series file made for the three clips, and the tree is an original diagram of the model in Zong et al. (2022). None is traced from a paper or from Ware. The three clips are the course’s own sonification demos. Every number quoted comes from the reading and its cited sources. References: Apple (2021); ISO 24495-1:2023; Lundgard and Satyanarayan (2022); Shneiderman (1996); W3C Web Accessibility Initiative, Images Tutorial: Complex Images; W3C (2023), WCAG 2.2; Walker (2002); Ware (2020), Chapter 9; Zong, Lee, Lundgard, Jang, Hajas and Satyanarayan (2022).