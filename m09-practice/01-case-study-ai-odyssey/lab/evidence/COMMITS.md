# Evidence: commits from the public AI Odyssey repository

Copied on 2026-12-24 from the git history of https://github.com/NirajTarway/ai-odyssey (the commit messages are quoted exactly; the repository's own files are the source of truth). Nothing here comes from outside the public repository.

## Lesson commits

### f699bb6 (2026-12-23): Add lesson M05-01: an EDA checklist and workflow

Files changed: 7 files changed, 2129 insertions(+), 5 deletions(-)

```text
Lesson: a nine-step EDA checklist (context, shape and types, duplicates
and redundancy, missing values, distributions, target, relationships,
anomalies, questions) applied to the Titanic passenger list: 107
duplicate rows that are really different passengers, a column (alive)
that restates the target, port vs class confounding, zero fares and a
shared 512-pound ticket, and a written questions table. Ends with a
small profile() helper, an optional guarded ydata-profiling cell, and
what automated profiling can and can't do.

Playground: a kernel-free column overview, a column explorer
(widgets), a kernel-free survival heatmap for any pair of variables, a
kernel-free draggable parallel-categories chart, and adjustable profile
thresholds (widgets).

Exercises: the checklist's first steps on the penguins, redundant
columns, the zero-fare passengers, port vs class; challenge: find
correlations that reverse within species (Simpson's paradox).

Testing: all four notebooks executed with no errors in the local venv
and the Colab-pinned venv, with and without network (simulated
stand-ins offline); widget callbacks tested in both; Colab-environment
kernel run with no errors or stderr; quoted numbers checked against the
outputs; links checked.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

### 21fe6dd (2026-12-23): Add lesson M05-09: full EDA case study

Files changed: 7 files changed, 2536 insertions(+), 4 deletions(-)

```text
Lesson: the whole workflow end to end on Beijing's hourly air-quality
data (12 stations, 2013-2017): a brief; checking the download (3 stray
files, metadata that wrongly says "no missing values"); cleaning with a
log (gap lengths, filling only gaps of up to 3 hours and the
interpolate(limit=...) trap, an ozone glitch, CO at its ceiling,
impossible PM2.5 > PM10 hours kept and flagged); exploring time, place,
wind and correlations; checking the finding against measurements,
weather, place and cleaning, which shows the flagged hours cluster in
2013-14 and moves the comparison to 2014-15; a computed report and a
one-page figure (summer PM2.5 -17% at all 12 stations; winters didn't
improve).

Playground: kernel-free pollutant clock, seasonal wind rose and station
timeline; widgets for cleaning decisions and for asking your own
question.

Exercises: a full EDA of the learner's own, on a data set of their
choice (taxis, diamonds, mpg, penguins, gapminder or their own CSV),
with generic checks of the brief, cleaning log, titled charts, checked
finding and report; worked example on NYC taxis (cash tips recorded as
0; half of card tips are exactly 20% of the bill).

Data: UCI Beijing Multi-Site Air Quality (Chen 2017, CC BY 4.0, cited);
seaborn taxis; simulated stand-ins offline.

Testing: local and Colab-pinned venvs, online and offline (16 runs, no
tracebacks or warnings), playground callback tests, negative tests of
every check, all five data set choices, Colab-environment execution with
0 errors.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

### 568860a (2026-12-23): Add lesson M06-01: encoding categorical variables

Files changed: 7 files changed, 2270 insertions(+), 4 deletions(-)

```text
Lesson: nominal vs ordinal and cardinality; ordinal encoding and the
alphabetical-order trap (kitchen quality Spearman -0.58 vs +0.67);
one-hot (neighbourhood labels R² 0.527 vs one-hot 0.758); unseen
categories with handle_unknown; frequency encoding; target encoding and
its leakage (pure-noise codes: train R² 0.41, test -0.53 naive, 0.00
cross-fitted), smoothing; rare categories with min_frequency; a full
ColumnTransformer pipeline (R² 0.856 vs 0.523 for area alone).

Playground: kernel-free encoder explorer, order box plots and
min_frequency slider; leakage lab and encoding scoreboard widgets.

Exercises: ordinal codes for exterior quality, one-hot with an unseen
style, grouping rare materials then frequency encoding, smoothed target
encoding by hand; challenge: own encoding pipeline reaching R² 0.80.

Data: Ames Housing via OpenML (De Cock, 2011), simulated stand-in
offline.

Testing: local and Colab-pinned venvs (scikit-learn 1.10 and 1.6),
online and offline; playground callbacks and negative tests for every
check; Colab-pinned kernel run 0 errors / 0 stderr; links checked.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

## Later fix commits

### 220d348 (2026-12-18): M01-18: check the next_day loop against NumPy's matrix_power

Files changed: 1 file changed, 42 insertions(+), 21 deletions(-)

```text
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

### 5d10aac (2026-12-17): Fix missing graphs in Colab: draw widget charts with Matplotlib

Files changed: 4 files changed, 141 insertions(+), 117 deletions(-)

```text
Plotly figures shown inside ipywidgets callbacks (interact, Output, buttons)
do not render in Google Colab. The explorer, chart builder, small-samples,
transform, outlier-lab, tail-dial, black-swan and game charts now use
Matplotlib/seaborn; top-level Plotly charts (sliders, 3D, linked brushing)
are unchanged. Tested with Colab-pinned package versions.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

### 2a5ccea (2026-12-23): Add lxml to base requirements (HTML parser used in M04-02)

Files changed: 1 file changed, 1 insertion(+)

```text
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```

### a668fa5 (2026-12-22): Fix M00-03 link to the M01-03 spread lesson

Files changed: 1 file changed, 1 insertion(+), 1 deletion(-)

```text
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>

```
