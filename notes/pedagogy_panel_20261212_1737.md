# Pedagogy Panel — 20261212_1737

---

## Claude Opus 5.5

# Turning the ML Advent Calendar into a Skill-Building Curriculum

## The core diagnosis

At 10-15 minutes per notebook, learners are reading and pressing Shift+Enter. Your distill.pub style does produce comprehension, but comprehension is not skill.

- **Fitts & Posner terms:** learners never leave the *cognitive* stage. They understand what Brier score or autograd is, but they never execute the procedure themselves, so they never reach the *associative* stage, where errors get detected and corrected.
- **ACT-R terms:** declarative knowledge only becomes procedural through *knowledge compilation*, and compilation only happens when the learner actually retrieves and applies the facts to produce an output. Running someone else's correct code doesn't trigger it.

The polish of the current style makes this worse. Smooth narrative, clean diagrams, and code that always works produce a strong **fluency illusion** (Bjork, Dunlosky & Kornell, 2013). Learners feel they've learned because processing was easy, and they rate their mastery higher than learners who struggled more and learned more.

So the fix is not more content. It is **converting passive cells into decision points where the learner must produce something and find out whether it's right.** That conversion also accounts for most of the extra time, because generating is slow and reading is fast.

---

## 1. Length and Depth

### Structural changes that reliably produce 30-60 minutes

**A. "Your turn" implementation cells with automated checks (the backbone).**
Replace 2-3 of the existing demo cells per notebook with:

1. A function stub
2. A test cell that checks the learner's output
3. A ladder of collapsed hints
4. A collapsed reference solution

Each takes an intermediate learner roughly 8-15 minutes. Three of them supply most of your target time. Evidence:

- **Generation effect:** Slamecka & Graf, 1978; robust across hundreds of replications.
- **Testing effect:** Roediger & Karpicke, 2006.

**B. Make generation load-bearing.**
Downstream cells should call the learner's function, not the author's. If Section 3 plots a reliability diagram using *their* `calibration_bins()`, they can't skip Section 2 without consequence. Self-directed learners skip optional exercises at very high rates, so dependency is the strongest lever you have for compliance in a no-instructor format.

Provide an explicit escape hatch so a stuck learner doesn't dead-end:

```python
# from solutions.day07 import calibration_bins  # uncomment if stuck
```

**C. Predict before run (PRIMM).**
PRIMM stands for Predict-Run-Investigate-Modify-Make (Sentance et al., 2019), a programming-pedagogy framework with evidence from CS education. Before key demo cells, ask for a written prediction:

- "What shape is `attn_weights`?"
- "Will the Brier score of always-predict-0.5 be higher or lower than your Elo model?"
- "How much memory does the KV cache need for a 7B model at 4k context in fp16?"

This draws on pretesting and prequestion effects (Richland, Kornell & Kao, 2009; Carpenter & Toftness, 2017). Add a 1-5 confidence rating to each prediction. The **hypercorrection effect** (Butterfield & Metcalfe, 2001) shows that high-confidence errors, once corrected, are remembered unusually well. Each prediction costs about 1-2 minutes, and 4-6 per notebook add about 10 minutes of high-value time.

**D. Break-it / bug-hunt cells.**
Give learners code containing one realistic production bug and have them find and fix it. This is the most transferable format for your audience, because finding and fixing bugs is what production ML work actually involves. Each example below targets a real failure mode in its topic:

| Day topic | Planted bug |
|---|---|
| Feature engineering | Rolling feature computed without `shift(1)`, leaking the current game's result |
| Calibration | Calibrator fit on the same fold as the model |
| Elo | K-factor applied with the wrong sign for the away team |
| PyTorch MLP | Missing `optimizer.zero_grad()`, so gradients accumulate |
| Feature store | Point-in-time join uses `<=` instead of `<` |
| Attention | Softmax over the wrong dimension, so rows don't sum to 1 |
| A/B testing | Peeking: stopping when p < 0.05 on day 3 |
| Drift detection | Bins for PSI computed on the current window instead of the reference window |

**E. Modify-and-extend on the running dataset.**
End each notebook with a 10-15 minute open task that has no single right answer. For example:

- "Add a recency-weighted feature and report whether Brier improves on 2019-2023 tournaments."
- "Quantize the model to int8 and measure the latency/perplexity trade-off. Was it worth it?"

This is the "Make" stage of PRIMM. It is where near transfer starts.

### A target notebook timeline (about 45 minutes)

| Min | Block | Mode |
|---|---|---|
| 0-4 | Spaced retrieval warm-up (3 items from prior days) | Generate |
| 4-10 | Narrative and concept, with 1-2 prediction prompts | Explain + predict |
| 10-22 | Worked example, then **Your Turn #1** (faded version) | Demo, then generate |
| 22-30 | **Your Turn #2** (new function, tests, used downstream) | Generate |
| 30-36 | Bug hunt | Generate/diagnose |
| 36-45 | Modify/extend open task on NCAA data | Create |
| 45-48 | Closed-book exit summary, then reveal author's | Retrieve |

### The right balance

**By time:** roughly 20% explanation, 20-25% demonstration, 55-60% generation. Measure by minutes, not cell count. You can keep lots of narrative cells, since they are fast. What changes is that most of the clock goes to producing.

**Calibrate for expertise reversal.** The **expertise reversal effect** (Kalyuga et al., 2003) says full worked examples help novices but become redundant, and even harmful, as expertise grows. Your learners are intermediate *in sklearn*, but they are novices in autograd, K
[TRUNCATED — hit token limit]

---

## GPT-6.1 Sol

## Bottom line

The current notebooks appear optimized for **understanding an explanation**, not for **performing a task without the explanation**. Running a well-explained cell can produce familiarity without revealing whether the learner can choose an approach, implement it, or diagnose a failure.

To reach 30–60 minutes of genuine practice, change the recurring unit from:

> Explain → demonstrate → summarize

to:

> Retrieve → study one example → complete a partially supported task → solve a changed problem → check and explain

Do not aim to triple the reading time. Aim to make the learner produce something that the notebook has not already supplied.

No structure guarantees a particular engagement time. Pilot with representative learners and measure **active task time and independent completion**, not notebook-open time.

# 1. Appropriate length and depth

## Use a repeatable 45–55-minute architecture

| Phase | Time | What happens in the notebook |
|---|---:|---|
| **Retrieve** | 3–5 min | Two brief questions or coding tasks from previous days, before reviewing notes. |
| **Orient** | 2–3 min | State a concrete engineering problem, its constraints, and the artifact the learner will produce. |
| **Explain and demonstrate** | 8–10 min | One worked example, including why this approach fits and one important failure mode. |
| **Complete with support** | 7–10 min | Learner fills a consequential gap, repairs a bug, or chooses between approaches. |
| **Solve a changed problem** | 12–18 min | Learner works from a specification, with optional hints rather than a complete recipe. |
| **Verify and interpret** | 5–7 min | Run checks, explain a result, and identify a limitation or next action. |

For a 30-minute route, shorten the independent task’s scope. For a 60-minute route, add a meaningful constraint—not more exposition.

### Example: calibration notebook

Instead of demonstrating a reliability diagram, fitting a calibrator, and summarizing:

1. **Retrieve:** Why can a model have strong discrimination but poor probability estimates?
2. **Study:** Examine one calibration workflow with separate training, calibration, and evaluation data.
3. **Complete:** Repair a workflow that fits its calibrator on evaluation data.
4. **Transfer:** Given predictions from a different model and a shifted evaluation period, decide whether recalibration helps.
5. **Deliver:** Produce a reliability plot, Brier scores, and a three-sentence recommendation that acknowledges the evaluation’s limitations.

That final artifact requires implementation, evaluation, and judgment. More markdown does not.

## Balance explanation and generation by instructional stage

A useful **design starting point**, not an empirically established optimum, is:

- **20–25% explanation**
- **15–20% worked demonstration**
- **55–65% learner generation, checking, and interpretation**

Adjust by topic. Someone experienced with sklearn may need little support for comparing estimators, but substantial support for autograd or KV-cache mechanics.

Use **worked-example fading**:

1. A complete example with reasoning.
2. A completion problem with selected steps removed.
3. An independent task with changed conditions.

Worked examples and fading have substantial support in learning complex procedures, particularly before learners have reliable schemas. They are preferable to either endless demonstrations or immediate unguided problem solving. See Atkinson et al. (2000) and Renkl & Atkinson (2003).

“Generation” should not mean guessing unfamiliar API names. Give learners imports, environment setup, small reference tables, and permission to consult documentation. Withhold the **decision or procedure being learned**.

## Define one bounded capability per day

A single notebook cannot produce broad proficiency in “transformers” or “MLOps.” It can produce a narrower capability:

- **Polars/DuckDB:** implement equivalent aggregations and justify where execution should occur.
- **Testing:** write a regression test that fails on a deliberately broken feature transformation.
- **Drift:** distinguish evidence of input drift from evidence of degraded predictive performance.
- **LoRA:** configure a small adaptation experiment and verify which parameters receive gradients.
- **KV cache:** estimate cache memory and identify which serving configurations fit a budget.

This makes both exercises and assessment much sharper.

## What to cut or demote

Keep the narrative-first style, but remove material that does not help learners act:

- **Repeated motivation.** One concrete production problem usually beats several paragraphs about why the topic matters.
- **Prose that merely narrates visible code.** Explain non-obvious choices, assumptions, and failure modes instead.
- **Decorative diagrams.** Keep diagrams that support tracing, prediction, or diagnosis. Move others to optional reference material.
- **Repeated “key insight” boxes.** Reserve them for genuinely discriminating ideas, not restated headings.
- **Long recap summaries.** Replace most with a closed-notes reconstruction prompt, followed by a short reference answer.
- **Artificially fragmented code.** Fifteen lines is a useful readability preference, not a learning principle. A coherent function may be easier to reason about than five cells whose behavior depends on notebook state.

Do not remove scaffolding indiscriminately. The target is redundant exposition, not helpful guidance.

# 2. Assessment and retrieval mechanisms

## Yes to quizzes—but use them for retrieval and diagnosis

Include short, low-stakes checks. Most should require a response **before** revealing the explanation.

Useful formats include:

| Format | ML notebook example |
|---|---|
| **Predict, then run** | “Which tensors will have non-`None` gradients? Explain before executing.” |
| **Short constructed response** | “Why does an unchanged AUC not establish that production probabilities remain reliable?” |
| **Diagnose and repair** | “This temporal feature pipeline passes its shape checks but leaks future information. Find and fix it.” |
| **Write from a specification** | “Implement a validation check that rejects duplicate entity–timestamp keys.” |
| **Choose and justify** | “Given these latency, memory, and quality constraints, choose a quantization configuration.” |
| **Interpret evidence** | “Does this A/B result justify rollout? Name one unresolved risk.” |

Multiple-choice questions are useful for distinguishing common misconceptions, especially when learners must justify their choice and receive explanatory feedback. But recognizing the correct pipeline is not evidence that someone can build or repair it.

Avoid quizzes dominated by terminology, exact API signatures, or facts that practitioners would normally look up.

## What has the strongest evidence for practical transfer?

There is no defensible universal ranking showing that one notebook assessment format is best for self-directed adult coding learners. Much of the strongest retrieval research uses prose, facts, or classroom material—not production ML work.

The more defensible recommendation combines:

1. **Retrieval practice with corrective feedback.**
2. **Supported procedural practice followed by reduced support.**
3. **Tasks resembling the intended work.**
4. **Variation that requires choosing and adapting an approach.**
5. **Delayed assessment on a new instance.**

Retrieval practice has strong evidence for retention; transfer benefits are also documented, but depend on the relationship between practice and the later task. They should not be assumed to extend automatically from vocabulary quizzes to engineering competence. See Roediger & Karpicke (2006), Butler (2010), and Pan & Rickard (2018).

For this series, the most convincing evidence of learning is:

> A learner can complete a small, unfamiliar engineering task several days later, without the original solution, and explain why the result is acceptable.

### Make feedback useful in a self-directed environment

Each substantive task should include:

- **Observable acceptance criteria:** schema, behavior, numerical tolerance, resource constraint, or required explanation.
- **Fast checks:** ideally CPU-friendly and seconds long.
- **A hint ladder:** conceptual hint → procedural hint → partial code.
- **A collapsed reference solution:** including reasoning and common wrong approaches.
- **A clean-state check:** restart-and-run-all, with explicit inputs and no accidental dependence on demonstration variables.

Tests should cover meaningful behavior, not merely reward matching the author’s implementation. For judgment tasks, provide a short rubric and an example defensible answer; do not pretend an assertion can assess reasoning.

## Build retrieval across the calendar, not just within each day

Use a lightweight schedule such as:

- **Next notebook:** retrieve the central decision or mechanism.
- **About three days later:** apply it in a different context.
- **About one week later:** incorporate it into a cumulative task.
- **About two weeks later:** revisit a difficult or consequential distinction.

These intervals are practical scheduling choices, not a uniquely optimal spacing formula. Accommodate learners who do not study daily.

Keep daily retrieval to roughly 3–5 minutes. Prioritize concepts that recur or cause costly mistakes:

- train/validation/test boundaries;
- temporal leakage;
- discrimination versus calibration;
- tensor shapes and gradient flow;
- unit tests versus model-quality checks;
- drift versus performance deterioration;
- throughput versus latency and memory trade-offs.

For example:

- **Calibration day:** explain why calibration data must be separate.
- **Three days later:** diagnose that boundary violation in a registry promotion workflow.
- **Weekly wrap-up:** reject a seemingly improved model because the comparison is contaminated.

That is retrieval of an engineering principle across contexts, not repetition of a definition.

# 3. Week wrap-up notebooks

## Make them integration labs, not recap chapters

A daily notebook asks:

> “Can you execute today’s method with support?”

A wrap-up should ask:

> “Can you recognize which methods are needed, combine them, and defend the result?”

Removing the topic label is important. “Use isotonic calibration here” tests execution. “Determine whether these probabilities are suitable for downstream decisions” also tests method selection.

## Recommended 50–60-minute structure

| Phase | Time | Purpose |
|---|---:|---|
| **Closed-notes retrieval** | 5 min | Four brief prompts, including material from an earlier week. |
| **Reconstruct a system diagram** | 5 min | Complete missing components, boundaries, or failure paths. |
| **Integrated case** | 25–30 min | Solve one bounded problem combining two or three capabilities. |
| **Verification and decision memo** | 8–10 min | Run checks and justify a recommendation using results. |
| **Feedback and repair** | 5–7 min | Compare against criteria and correct the most consequential mistake. |
| **Forward preview** | 2 min | Identify a remaining limitation that next week will address. |

### Example integrated case

Using NCAA data:

> A candidate model appears better than the current model. Decide whether it should be promoted.

Supply a small repository-like bundle containing:

- historical features and predictions;
- an evaluation script;
- a feature transformation with one consequential defect;
- a short deployment requirement.

Require the learner to:

1. verify the evaluation boundary;
2. repair the defect and add a regression test;
3. compare the appropriate metrics;
4. write a promotion or rejection recommendation.

Keep the case bounded. One integrated problem is better than a checklist requiring every topic from the week.

## Roles of diagrams, retrieval, and preview

**Consolidation diagrams:** Use them as tasks before references. Ask learners to place the calibrator, registry, monitoring process, or data boundary, then annotate where leakage or failure could occur. Afterwards, show a reference diagram. Viewing a polished map is not equivalent to reconstructing one.

**Spaced retrieval:** Include material from previous weeks, not just the immediately preceding five notebooks. Otherwise the wrap-up remains mostly massed review.

**Forward-looking preview:** Present one unresolved problem:

> “The offline evaluation is now trustworthy. How will we know whether production performance deteriorates when labels arrive weeks late?”

That creates a reason for the next topic without adding another miniature lecture.

Use a recurring project where the connection is authentic. NCAA predictions can support data, evaluation, testing, and monitoring well. Do not force speculative decoding or LoRA into that project if a separate, small language-model case is more coherent.

# 4. If you can implement only one change

## Add one independently attempted transfer task before every notebook’s summary

Make it a consistent **15–20-minute “Your turn: changed conditions” block**.

Each block needs only:

1. **A changed situation:** new data, a broken implementation, or a different constraint.
2. **A concrete deliverable:** code, test, estimate, plot, or engineering recommendation.
3. **Acceptance criteria.**
4. **Optional hints and a collapsed solution.**

For example:

> **Your turn: protect this feature pipeline**  
> The demonstration assumed one record per team per date. The supplied fixture violates that assumption. Modify the transformation so it either handles the case correctly or rejects it explicitly. Add a test that fails against the original implementation. Explain your chosen behavior.

Why prioritize this over adding quizzes, diagrams, or longer explanations?

- It changes the notebook from an exposition into a practice environment.
- It exposes the gap between “I followed that” and “I can do that.”
- It exercises the target capability more directly than recall alone.
- It creates inspectable evidence of learning.
- It can be added without rewriting the existing narrative.

**Crucial constraint:** do not make it “repeat the preceding code with a different column name.” Change a condition that requires a decision.

After adding these tasks, pilot a few notebooks. Check time to completion, hint use, common failures, and performance on a delayed variant. If learners finish immediately, the task may be too imitative; if most cannot begin without the solution, add a completion problem or better scaffolding—not more undirected struggle.

### Research anchors

- **Atkinson et al. (2000):** worked examples and instructional design.
- **Renkl & Atkinson (2003):** fading support when transitioning from examples to problem solving.
- **Roediger & Karpicke (2006):** retrieval practice and delayed retention.
- **Butler (2010):** retrieval practice and transfer to new inferential questions.
- **Dunlosky et al. (2013):** review supporting practice testing and distributed practice.
- **Pan & Rickard (2018):** meta-analysis of transfer from retrieval practice and its moderators.

---

## Muse Spark 1.3

This is not a length problem. It's a passive time-on-task problem. 10-15 min of reading + Shift-Enter is recognition, not skill. To get to 30-60 min of *proceduralization* you need to force generation under uncertainty with fast feedback.

Here's how, specific to your stack:

### 1. Appropriate Length and Depth

**Target structure for 30-60 min: Prime -> Faded Worked Example -> One Real Bug/Build**

Stop writing narrative-first notebooks. Replace with this fixed template for all 33 days:

**0. Observable Contract (top of notebook, 3 lines, no prose):**
`By end you will: [verb] + [object] + [test].`
Bad: "Understand calibration." Good: "Recalibrate a LightGBM March Madness model so ECE < 0.04 on 2023 holdout."

Intermediate practitioners who've shipped sklearn don't need more motivation. They need a clear performance criterion. This activates goal-setting and lets ACT-R compilation happen — declarative "I read about isotonic regression" becomes procedural "I can apply it."

**1. Cold Open - 5 min: Predict, Don't Explain**
Start with runnable broken/naive code, not markdown.
Example Day - Brier/Elo: Show 5 lines that compute accuracy 71% but Brier 0.28. Markdown: `> PREDICT: Will betting top-seed always win improve Brier? Run to check.`

This is Predict-Run-Explain. Evidence: Chi's self-explanation effect + Bjork's desirable difficulties. Prediction creates error signal, which triples retention vs. read-then-run.

**2. Together Build - 10 min: Faded Worked Example**
Keep your short ~15 line cells, but fade them. Never show 2 perfect cells in a row.

Current: You show full `polars.scan_parquet().filter().groupby()` pipeline.
Change to Use-Modify-Create:
- Cell 1 COMPLETE: full DuckDB query on `kenpom.parquet`
- Cell 2 FADED: same pattern on `tourney_results.parquet` with 2 blanks: `___ .filter(pl.col("___") > 0 )`
- Cell 3 LEARNER: new table, no scaffold.

Worked Example Effect (Sweller, Renkl): novices need examples, intermediates need fading, otherwise you get cognitive overload *or* underload. Your learner is intermediate — full demos cause illusion of fluency.

Ratio to aim for in time, not cells: **20% explanation / 25% demonstration / 55% generation.** Right now you're ~70/25/5. If learner isn't typing ~15-25 lines of novel code per day that can fail, it's not skill-building.

**3. The Stretch - 20-30 min: One Break/Fix/Extend Task with Asserts**
One task, not three. Must have automated check so no instructor needed.

Pattern for production ML topics:
- Polars/DuckDB: "This feature pipeline leaks: it uses post-tournament stats. Fix it. `assert max(feature_date) < tournament_start` must pass."
- PyTorch Autograd/Attention: "This KV-cache loop is O(n^2). Implement cache. `assert latency_new < latency_old*0.6`"
- Testing/CI/Type safety: "This `predict()` silently accepts string odds. Add `pandera`/`beartype` check. `pytest test_predict_schema -q` must go green."
- Drift/A-B: "This KS-test fires every Monday due to weekend shift. Implement PSI with Bonferroni. False positive rate must drop."

This is deliberate practice (Ericsson): well-defined task just beyond ability + immediate feedback + repeatable.

**What to drop because it adds reading time without transfer:**

1. **Narrative-first distill.pub markdown.** Dunlosky et al. 2013: rereading/highlighting = low utility. Your key-insight blockquotes and long ASCII/Mermaid diagrams are beautiful and inert. Cut exposition by 50%. Move diagram to *end* as learner-completed task, see #3.
2.  **Pre-executed outputs and perfect starter code.** If they can finish by hitting Shift-Enter 12 times, they learned nothing. Clear all outputs before commit. Force Run.
3.  **"What you learned" summaries.** Passive summaries encourage recognition. Replace with 3-line "Write it from memory" prompt: close notebook, write the 3 steps for LoRA rank selection, then check. That's free recall, Roediger & Karpicke 2006.

Time budget: 5 min retrieval warmup + 10 min faded demo + 25 min challenge + 5 min reflection = 45 min. That's the target.

### 2. Assessment and Retrieval Mechanisms

**Should you include quizzes? Yes, but no standalone MCQs.**

Transfer-appropriate processing: testing must look like doing. A quiz about "What is quantization?" does not transfer to "quantize this transformer to int8 without blowing up perplexity." Code prediction and repair do.

Replace quizzes with in-notebook, in-flow checks:

**A. Predict cells (every notebook, 2-3x):**
```markdown
STOP: What shape will `q @ k.T / sqrt(d)` be for batch=8, heads=4, seq=128?
a) [8,4,128,128] b) [8,128,128] c) [32,128,128]
Run next cell to check.
```
Why: 30 seconds, creates testing effect without context-switch.

**B. Assert-based self-checks, not autograders:**
End every generation task with a hidden test cell they run:
```python
# CHECK - run me, don't edit me
assert 0.03 < brier_calibrated < 0.18, f"got {brier_calibrated}"
assert brier_calibrated < brier_raw, "calibration should help"
print("✓ ECE check passed")
```
Self-directed adults won't do external LMS quizzes. They *will* run an assert loop 4-5 times to get green. That's retrieval + feedback in one.

Strongest evidence formats for coding skill:
1. **Fix broken code** > write from scratch for intermediates (buggy worked examples produce deeper processing than generation alone).
2. **Parsons problems** for complex syntax (reorder shuffled lines for vLLM paged-attention inference loop).
3. **Explain-your-prediction for SHAP/fairness:** "Before running SHAP, write which 2 features you think drive upset predictions and why. Then compare." Self-explanation doubles transfer for conceptual topics.

**How to build retrieval into 33-day format specifically:**

Every Day N starts with identical 5-min `00_warmup.py` pattern pulled from spaced schedule:
- Q1 from Day N-1 (e.g., Day 12 Transformers: "Write einsum for attention from memory")
- Q2 from Day N-3 (e.g., Day 9 Calibration: "Is Brier 0.2 good? Why?")
- Q3 from Day N-7 (e.g., Day 5 DuckDB: "When to use `scan_parquet` vs `read_parquet`?")

Use expanding intervals: 1, 3, 7, 14, 30. Week wrap-ups handle 7/14/30. Keep warmups ungraded, answers upside-down (Markdown `<details>` toggle). Goal is effortful recall, not score. Roediger & Butler: retrieval without feedback still helps, retrieval with immediate assert feedback helps 2x.

Add interleaving: don't block all Polars then all DuckDB. Make Day 7 task require both: query Parquet with DuckDB, finish transform in Polars. Spacing + interleaving beats massed practice for discrimination — critical for production choices like "feature store vs. parquet + registry?"

### 3. Week Wrap-up Notebooks

Day notebooks = acquisition (Fitts cognitive -> associative stage). Wrap-ups = consolidation and integration (associative -> autonomous). They must feel different: no new APIs, no tutorials.

**Structure for 45-60 min wrap-up (example: Week 2: Boosting + Calibration + Brier + Elo + Features):**

**1. Retrieval Sprint - 10 min, timed**
8 blank-code prompts, no notes. E.g.:
`1. Write Brier score in numpy from memory. 2. Sketch reliability diagram axes. 3. Elo update equation...`
Then `Run checks`. This is pure testing effect. Grade is `% green on first try`.

**2. Integration Build - 25 min**
One task that *forces* combining the 5 days. No scaffolding from day notebooks allowed.
Example: "Build March Madness upset predictor end-to-end: DuckDB load -> Polars leakage-free features -> LightGBM -> isotonic calibration -> Brier + Elo baseline comparison. Your calibrated Brier must beat Elo."
This is where transfer happens. Isolated days don't produce production skill; integration does.

**3. Code Review / Incident - 10 min**
Give them a plausible PR / on-call scenario:
> "Teammate PR adds drift detector that pages every Friday. Review: identify 2 bugs (no stratification by seed, p-value without correction). Suggest fix and approve/request changes."

This teaches MLOps judgment, fairness review, testing mindset — which can't be taught by demo.

**4. Consolidation Diagram as ACTIVE Task - 5 min**
Don't *show* a pretty Mermaid diagram summarizing the week. Show a *broken/incomplete* one and make them fix it.
E.g., Mermaid graph with `Feature Store --> ??? --> Model Registry --> ???` or decision tree: `Need low-latency? Need historical replay? -> Choose: Parquet vs. Feast`. They fill `???`.
Advance organizer (Ausubel) works only when learner constructs it.

**5. Preview Primer - 5 min**
End with 2 prediction questions for *next* week to create curiosity gap, not summary.
E.g., before Deep Learning week: "Your calibrated GBM is 12MB and 2ms. A transformer is 400MB. When would you pay that cost? Guess before Monday."
Forward preview improves priming and attendance for self-directed calendars.

### 4. One Concrete Priority

**If you can do one thing: Add ONE `TODO + ASSERT` generation block to every day notebook. Delete equivalent markdown to keep length constant.**

Template to paste:
```python
# TODO: Your code here (~10 lines)
# e.g., implement isotonic calibration on val_preds
calibrated_preds = ...
```

```python
# RUN TO CHECK - do not edit
assert calibrated_preds.shape == y_val.shape
assert brier_score(y_val, calibrated_preds) < brier_score(y_val, raw_preds)
print("✓ Day complete")
```

Why this one: It flips the notebook from recognition to recall, from Fitts cognitive stage to associative stage. Testing effect is the single most replicated finding in learning science (Dunlosky: practice testing = high utility; rereading = low). Asserts give the immediate feedback self-directed learners otherwise lack.

Everything else — warmups, wrap-ups, diagrams — fails if day notebooks remain runnable without thinking. Make it un-runnable without thinking first. That alone will move you from 12 min skimming to 35+ min struggling, which is where production skill — debugging Parquet schemas, fixing calibration, reasoning about KV-cache memory — actually forms.

---

## Grok 4.7

The gap is not missing topics. Ten to fifteen minutes of reading and Shift+Enter is active at best, and often passive. Skill shows up when the learner produces a procedure under uncertainty and gets checked. Dunlosky et al. (2013) rate practice testing and distributed practice as high-utility, and rereading plus summary restatement as low-utility. Chi and Wylie’s ICAP framework puts running a finished cell at Active and writing or repairing code at Constructive. That is the conversion you need.

## 1. Length and depth

Target about 40 minutes of work, with a hard band of 30–60. Do not fill the extra time with more narrative. Rebuild the notebook so most of the minutes are production.

A repeatable spine for an intermediate who already ships sklearn models:

| Block | Minutes | What the learner does |
|---|---|---|
| Retrieval opener | 3–5 | Produces one procedure from a prior day, from memory, then checks |
| Goal and one decision model | 5 | Reads only the rule they must apply later |
| Worked example | 8 | Reads one short, complete path on the NCAA (or same) schema |
| Faded completion | 8–10 | Fills blanks in the same pattern |
| Transfer task | 12–20 | Produces code or a decision on a new slice, constraint, or failure mode |
| Self-explanation | 3 | States what would break this in production, then checks against a reveal |

That is the structural change: one procedure, three levels of support, then a check. Extra topics, a second diagram, or a longer intro will push you past an hour without more skill.

Balance for this audience, not for novices: about 20% explanation, 25% demonstration, 55% generation. The expertise-reversal effect (Kalyuga) is the reason. Worked examples help novices; extended guidance wastes intermediates and can impede them. They already have the declarative scaffolding. What they lack is the production rule — ACT-R’s declarative-to-procedural shift, and the associative stage in Fitts and Posner, which is built by doing the skill with feedback, not by rereading the description.

Keep the dataset schema stable across a week. Extraneous load should not be “what is this column.” Vary the task demand: different split, subgroup, leakage trap, metric, or production constraint. Same data, new decision.

Drop these. They add reading time and do not transfer:

- Line-by-line narration of code the learner can read. Intermediates parse `groupby` and `backward` hooks. Narrate only the non-obvious invariant: why this split leaks, why Brier moved and accuracy did not, why this LoRA target module.
- Passive “What you learned” bullets. That is rereading. Low utility. Turn the same points into the next day’s retrieval opener or delete them.
- Diagrams that restate the code. Keep one diagram only if the learner must use it to choose — Polars vs DuckDB, full fine-tune vs LoRA, calibrate vs threshold. Otherwise it is decoration.
- Cells whose only action is Shift+Enter to print a number the markdown already stated. If they do not predict, modify, or decide, the cell is a demo reel.
- Motivating essays before the first code. Cap setup at about 150 words. Distill.pub narrative works for essays people read once. It fights a practice notebook.

Keep short cells. The problem is not cell length. It is that the cells are finished.

## 2. Assessment and retrieval

Do not add multiple-choice quizzes as the assessment system. Recognition is the wrong test for a production skill. Transfer-appropriate processing: the test should look like the performance. Writing, completing, or repairing code transfers to coding. Picking option C transfers to picking option C.

What has evidence, in this format:

- **Assert-checked production.** Learner implements a function or a query; the next cell asserts on a held-out slice, a known Brier value, a shape, an invariant. Immediate feedback stops them practicing the wrong procedure. Hide the implementation. Do not leave the answer in the following cell where scroll-ahead kills the attempt. Use a collapsed solution, `%load`, or asserts only.
- **Faded worked examples** (Renkl; Sweller). Full example, then the same pattern with the load-bearing lines blank, then a near-transfer problem. This is the right default for Polars, calibration plots, a tiny autograd step, a pytest for a feature function.
- **Parsons problems** where syntax is not the point. Scrambled lines to reorder: a correct time-based split, a KV-cache update, a drift-check pipeline. Lower load than writing from scratch, still generative. Use these on days where the lesson is order and invariants, not API recall.
- **Predict-then-run.** Before the cell: “This subgroup’s reliability curve will be ___ because ___.” Then run. Prediction failure is the feedback. Strong for calibration, Elo, quantization error, speculative-decoding acceptance rates.
- **Bug hunts with a failing assert.** A feature pipeline that leaks the label, a registry load that skips the signature, a fairness slice computed on the wrong population. Fix until the assert passes. Closer to production work than a quiz item.
- **Self-explanation prompts** (Chi). One forced sentence: “Why did log loss move and accuracy stay flat?” Moderate utility, cheap, and it catches metric theater.

Skip standalone quiz notebooks. A quiz widget is a context switch and mostly tests the prose.

Calendar-specific retrieval, not a separate system:

- **Start of day N, always.** One production item from day N−1, cold. Three to five minutes. If they cannot do it, they may look back, then they must redo it from memory. That is the spacing most likely to happen, because it is inside the notebook they already opened.
- **Lagged item twice a week.** One item from 3–6 days ago, same opener. Expanding interval, not a new notebook. Cepeda and colleagues: spacing beats massing; you do not need a fancy algorithm. Lag-1 plus a mid-week lag is enough for 33 days.
- **Discrimination, not restatement.** Retrieval items should force a choice they will actually face: “write the split that does not leak tournament games into training,” not “define Parquet.” Wrong-procedure errors are the ones that matter.
- **Wrap-up is the third spacing slot** (below). Do not also quiz at the end of the same day they learned it. Same-day recall is still massed practice.
- **Interleave the stack on purpose.** A day-12 opener can require a day-3 Polars aggregation inside a day-9 calibration check. Blocked “this week we only do transformers” feels smoother and discriminates worse (Rohrer’s interleaving results).

Feedback timing: for procedures, check immediately. Delayed feedback can help fact retention; it is a bad trade if they rehearse a leaking split for twenty minutes.

## 3. Week wrap-up notebooks

A day notebook installs one procedure. A wrap-up should install the choice among them. New content does not belong here. If a concept did not fit in the five days, cut it. Do not park it in the wrap-up.

Different pedagogy on purpose:

- Days are blocked acquisition with fading.
- Wrap-ups are interleaved retrieval, discrimination, and one multi-skill transfer problem. Bjork’s desirable difficulties: mixing similar procedures (accuracy vs Brier vs ECE; Polars vs DuckDB; LoRA vs full fine-tune; shadow deploy vs A/B) is what builds the “which one, here?” schema. That schema is the production skill.

Structure, about 45 minutes:

1. **Spaced retrieval first, before any restudy** (8–10 min). Five items, produced cold: three from this week, two from earlier weeks once they exist. Mix one code completion, one “which tool and why,” one bug identify. Karpicke’s work is clear that retrieval before restudy beats rereading the week. Do not open with a summary.
2. **Discrimination scaffold** (5 min). A blank decision table, not a filled one. Rows are situations from the week (“need a portable columnar cache,” “probabilities are mis-scaled,” “GPU memory bounds the context”). Learner fills the tool and the failure mode. Then reveal.
3. **One integrated transfer task** (20–25 min). Same NCAA (or same) schema, a constraint that forces two or three of the week’s skills. Example after a fundamentals week: build a leakage-safe feature table, fit the booster, report Brier not accuracy, and say whether you would ship given a slice gap. Assert the metric and the split invariant. This is the only long task of the week. Days stay single-procedure so this has something to combine.
4. **Learner-completed consolidation diagram** (5 min). A half-blank map: nodes given, edges or labels empty. Viewing your Mermaid is passive. Completing it is generative (Fiorella and Mayer). One diagram per week, here, not five decorative ones across the days.
5. **Forward preview** (3 min, last, short). Only the performance goal and the prerequisite procedure: “Next week you will ship a versioned feature and a registry entry. You must already be able to write the point-in-time join from Day 2.” Not a topic list, not a lecture. Advance organizers help only when they name the performance, not the syllabus.

Role of the three elements you asked about:

- **Spaced retrieval** is the primary job. It goes first. It pulls prior weeks, not only the last five days.
- **Consolidation diagrams** are a learner production, once a week, after retrieval and after the transfer task so the diagram summarizes what they just did. Author-drawn diagrams in the wrap-up are optional answer keys, not the activity.
- **Forward preview** is a constraint statement, not motivation. Keep it last and under a few sentences so it cannot displace retrieval. Its only job is to make next week’s opener feel like a continuation rather than a new course.

Wrap-ups should feel harder and slower than day notebooks, with less typing of new APIs and more choosing. If a wrap-up reads like a sixth lesson, it is the wrong genre.

## 4. The one change

If you only do one thing: **end every day notebook with a faded or from-scratch Produce cell, checked by asserts on a held-out case, and delete the passive closing summary to pay for the minutes.**

Specify it so it is copyable across all 33:

- After the single worked example, one cell with the load-bearing lines blank (the join keys, the split boundary, the loss, the LoRA target, the drift threshold — not the imports).
- The following cell is asserts only: shape, no-leakage invariant, metric within a tolerance, or a property test. No solution text above the fold.
- The task uses the same schema and a different slice or constraint, so they cannot paste the demo.
- Budget 12–20 minutes. Cut narrative until the notebook still fits in an hour with this included.
- The old “What you learned” bullets become the next notebook’s retrieval opener, or they go away.

Why this and not wrap-ups, quizzes, or more diagrams: it is the only change that turns every day from a reading session into practice, it matches how coding skill actually transfers, and it is uniform enough to apply in one editing pass. Wrap-ups and spacing only work if each day left a procedure worth retrieving. A quiz layer would measure the wrong thing. More distill-style prose would spend the hour you are trying to reallocate.

Do not add a second Produce task, a new framework, or a longer intro in that same pass. One checked production per notebook is the intervention. Everything else is optional once that is in place.

---

## MiMo-V2.6-Pro

# ML Advent Calendar: Structural Recommendations

## 1. Length & Depth: Shift from Exposure to Generation

**The core diagnosis:** 10–15 min of reading + running cells is *study by exposure*, which produces fluency illusions but poor transfer (Bjork, 1994; Roediger & Karpicke, 2006). Adding content won't fix it. Adding *tasks under uncertainty* will.

**Target ratio for a 30–60 min notebook:**

| Phase | Time | Activity |
|---|---|---|
| Cold-open retrieval | 3–5 min | Recall prompts from Day N-1, N-3, N-7 (see §2) |
| Narrative + demo | 8–12 min | Current distill-style prose + code cells |
| Predict-then-run checkpoints | 5–8 min | 3–4 "what does this return?" commitments |
| Generation block | 20–35 min | 3 graded tasks: faded → debugging → open spec |
| Self-retrieval summary | 3–5 min | Learner writes summary *before* seeing one |

That's ~65–70% generation, ~30% explanation. Currently you're near 0% generation. That gap is the whole answer.

**Three task archetypes that reliably produce skill transfer:**

1. **Faded worked example → completion** (Renkl & Atkinson, 2003). Show a full Polars join pipeline on Day 3, then ask the learner to complete a *similar but incomplete* pipeline on a different NCAA dataset. Scaffold removal across the series (heavy hints Week 1, none by Week 5) is what builds independent skill.

2. **Debugging / repair tasks.** Hand them a drift detector with a silent bug (e.g., `rolling_mean` over an unsorted Polars frame, or a `pd.merge` that drops rows on `team_id` NaN). Error identification builds more robust mental models than writing greenfield code (McCauley et al., 2008 review; Alqadi & Sison on debugging practice). For production ML specifically, this is *more* transfer-relevant than building from scratch — most of the job is repair.

3. **Open mini-spec with hidden tests.** "Write a `calibrate_brier(y_prob, y_true)` function that passes these 5 pytest cases." Tests scaffold the uncertainty without giving the answer. This is deliberate practice (Ericsson) — task is at the edge of ability, feedback is immediate and objective.

**Predict-then-run checkpoints** are the cheapest high-leverage addition. Before a cell showing `model.predict_proba` calibration output, ask: *"Will the raw gradient-boosted probabilities be over- or under-confident on the validation set? Commit to an answer."* Then run. The prediction error *is* the feedback. It costs 30 seconds per checkpoint and converts passive demos into retrieval events (Slamecka & Graf, 1978 generation effect).

**What to drop (reading time without skill transfer):**

- **The "What you learned" summary at the end.** This is the single worst offender. It hands the learner the answers at the exact moment retrieval should happen. Convert it into a *retrieval prompt*: "Write 3 bullets on what changed about your mental model today. Then scroll to check." Reveal after commitment, or omit entirely and let the summary live only in weekly wrap-ups.
- **Decorative ASCII/Mermaid diagrams that restate code flow.** Keep diagrams only where they encode *architecture or relationships* (KV-cache eviction policy, feature store ↔ model registry dataflow, calibration curve interpretation). Drop anything a reader would say "yeah, that's just what the code does."
- **Key-insight blockquotes that aren't preceded by a question.** A blockquote that says *"The key insight is X"* produces agreement, not encoding. Either precede it with "What's the key insight here? Write it before scrolling" or delete it.
- **Restated sklearn basics** for an intermediate learner. Assume `Pipeline`, `fit/predict`, and train/test split. Anything in that territory is pure reading cost.
- **Long "context" narrative** before the first code cell. Move to ≤4 sentences. The reader will learn more from a wrong prediction about the data than from a paragraph describing the data.

---

## 2. Assessment & Retrieval

**Quizzes: yes, but not multiple-choice.** MC questions measure factual recognition, which is the weakest transfer surface for production coding. Use these formats instead, ranked by transfer evidence:

1. **Prediction prompts** ("what will `df.group_by('team').agg(pl.col('score').mean())` return if `team` has nulls?"). Cheap, high-yield, forces mental simulation.
2. **Debugging tasks** (find & fix one bug). Strong evidence for building error models.
3. **Faded code completion** (fill in the marked lines). Bridges from comprehension to generation; the strongest effect in the worked-example fading literature.
4. **Test-writing tasks** ("write a test that would catch this regression"). Production-flavored and generates durable artifacts.
5. **Explain-in-your-own-words with a constraint** ("explain LoRA to a colleague in 4 sentences, and say what it does *not* change"). Self-explanation prompts (Chi, 1989) outperform re-reading.

Avoid: fill-in-the-blank vocabulary, true/false, and "select all that apply." They inflate confidence without transfer.

**Specific mechanisms for the 33-day calendar format:**

- **Cold-open retrieval block** at the top of every notebook. Four prompts: one from Day N-1, one from Day N-3, one from Day N-7, one from Day N-14 (rolling window). Answers hidden in a collapsed cell or revealed after a written attempt. This is *built-in spaced retrieval* — the calendar structure is an asset here, not a constraint.
- **Interleaved tasks.** Every generation block should pull in at least one earlier topic. Day 22 (drift detection) asks the learner to write the Day 3 Polars aggregation that feeds the drift metric. Interleaving (Rohrer & Taylor, 2007) improves discrimination between similar techniques — critical for "should I use DuckDB or Polars here?"-type decisions.
- **Cumulative weekly assessments** in wrap-ups (Days 1–5, then 1–10, etc.), not just that week's content.
- **Learner-authored retrieval artifacts.** End each notebook with: "Write 2 questions future-you should be able to answer from memory about today." These become the retrieval material for weeks 2–5. This is generation effect applied to retrieval itself.

---

## 3. Weekly Wrap-Up Notebooks

**Wrap-ups should introduce near-zero new content.** Their job is consolidation, integration, and calibration. If a wrap-up teaches a new technique, it's misnamed.

**Proposed structure (30–45 min):**

1. **Free-recall dump (5 min).** "Without opening any notebook, write everything you remember about this week's topics." No prompts, no structure. This is the highest-value retrieval format (Roediger & Karpicke, 2006).
2. **Concept discrimination set (8–10 min).** 4–5 short prompts that force *contrast*: "When would you use DuckDB over Polars?" "Brier score vs. accuracy for a 60/40 imbalance?" "When is LoRA preferable to full fine-tuning?" Discrimination is where transfer lives; isolated recall of facts does not transfer to choice-making.
3. **Integration task (20–25 min).** One artifact that uses ≥3 of the week's techniques together. Example for MLOps week: *"Given this raw NCAA dataset, build a pipeline that (a) writes a Parquet feature table, (b) computes a drift metric on it, and (c) exposes it via a small pytest suite."* This is the only place in the week where the learner produces something they can point to as a portfolio artifact.
4. **Error retrospective (5 min).** "List 2 bugs or wrong predictions from this week. What was your mental model, and what is it now?" Metacognitive calibration — directly addresses the fluency illusion.
5. **Forward preview (≤1 paragraph).** Not content summary. Priming + motivation: *"Next week you'll build a KV cache from scratch. Here's a problem you can't solve yet: why does batch inference get slower at higher batch sizes despite more parallelism?"* One paragraph, one unsolved problem. That's it.

**Roles of the three wrap-up devices:**

- **Consolidation diagrams: yes, but relational only.** A single "stack diagram" that shows where feature store, drift detector, model registry, and A/B tests sit relative to each other is valuable. A diagram restating each week's content is not.
- **Spaced retrieval: the primary function.** The wrap-up is where the cumulative retrieval ladder (Days 1–5, 1–10, 1–15) lives.
- **Forward preview: motivation + priming only.** Cap it at ~150 words and end on an unsolved problem, not a topic list.

---

## 4. The One Concrete Priority

**Add a generation block to every notebook: 3 graded tasks (faded completion → debugging → open mini-spec with hidden tests), and convert the "What you learned" summary into a retrieval self-check where the learner writes before revealing.**

Why this is the highest-leverage single move:

1. **It's the biggest structural gap.** The current design is ~0% generation. Even at 30% generation, engagement jumps from 10–15 min to 30–45 min *without adding content* — because generation is slower and more effortful than reading.
2. **It compounds.** 33 notebooks × 3 tasks ≈ 100 deliberate-practice reps on production ML artifacts. By Week 5, the learner has a portfolio and a real mental-model library.
3. **It creates the retrieval material** the spaced-retrieval system in §2 needs. Without generated artifacts, there's nothing to space.
4. **It's mechanically cheap to implement.** The author already writes 15-line code cells; converting one demo cell into a "your turn" cell with a hidden-test scaffold is a small edit per notebook.
5. **The evidence is direct.** Faded worked examples (Renkl & Atkinson), generation effect (Slamecka & Graf), testing effect (Roediger & Karpicke), and deliberate practice (Ericsson) all point at the same intervention: *learner-produced output under uncertainty with immediate feedback.*

If you have budget for a second change in the same session, delete the summary cell outright and replace it with the retrieval self-check. That removes the fluency illusion at exactly the wrong moment and forces commitment-then-verification.

---

## Synthesis

# Panel Synthesis: ML Notebook Pedagogy

*Note: Claude's response was truncated mid-section 1. Its positions on wrap-ups and the single priority are inferred only where its partial text makes them clear.*

---

## 1. CONSENSUS (act on these)

**Diagnosis (5/5).** The notebooks produce comprehension and a fluency illusion, not procedural skill. The fix is converting passive cells into production with feedback, not adding content. Extra time comes from generation being slower than reading.

**Time ratio (4/5).** Roughly 20% explanation, 20–25% demonstration, 55–60% generation, measured in minutes rather than cells.
- Claude, GPT, Muse, and Grok all land here.
- MiMo is slightly higher on generation (65–70%).

**Assert-checked generation tasks (5/5).**
- Every notebook gets learner-written code verified by an automated check.
- Claude, GPT, and MiMo add a hint ladder plus a collapsed solution.

**Faded worked examples (5/5).** Full example, then completion with load-bearing lines blank, then a changed-condition task.

**Predict-then-run prompts (5/5).** Cheap and high-yield. Claude adds confidence ratings (hypercorrection effect).

**Bug-hunt / repair tasks (5/5).**
- These are the most production-like format.
- Leakage and calibration-on-wrong-fold bugs recur across responses.

**Cold-open spaced retrieval at the top of each day (5/5).** About 3–5 minutes, drawn from prior days, with answers hidden until the learner attempts them.

**Interleaving across topics (4/5).** Muse, Grok, MiMo, and GPT (via cross-context retrieval).

**Wrap-ups (4/4 that answered).**
- No new content.
- Retrieval comes first.
- One integrated transfer task.
- A learner-completed diagram, not an author-drawn one.
- A short forward preview built around an unsolved problem.

**Quizzes.** Not as standalone multiple-choice. See §4.

---

## 2. DIVERGENCE

| Issue | Positions | Better supported |
|---|---|---|
| **Generation tasks per notebook** | Claude: 2–3 "Your Turn" tasks + bug hunt + open extend. MiMo: 3-task ladder (faded → debug → open spec). Muse: "one task, not three." Grok: one Produce cell, explicitly "don't add a second" in the first pass. GPT: one completion + one 12–18 min transfer task. | **Phase it.** Grok/GPT's single anchor task is the reliable minimum and is editable in one pass. Claude/MiMo's ladder is the target once piloted. One 15–20 min task plus predictions plus a faded completion already reaches 30–45 min. |
| **Narrative style** | Muse: "Stop writing narrative-first," cut exposition 50%. GPT and Claude: keep it, cut only redundancy. Grok: cap setup at ~150 words. MiMo: ≤4 sentences before the first code. | **GPT/Claude.** Narrative cells are fast. The problem is the clock allocation, not the prose. Trim intros (Grok/MiMo) but keep the explanatory voice. |
| **Making generation load-bearing** | Claude only: downstream cells call the learner's function, with an escape-hatch import. | **Adopt it.** It is the strongest compliance lever for self-directed learners, and no panelist argued against it. |
| **Spacing schedule** | Muse: 1/3/7/14/30. MiMo: N-1/3/7/14. GPT: next/~3/~7/~14, flagged as "practical, not optimal." Grok: lag-1 plus one mid-week lag. | **Grok/GPT.** No evidence favors a specific formula. Simpler schedules are more likely to be maintained across 33 notebooks. |
| **Integration task scope** | Muse: full end-to-end, all 5 days. MiMo: ≥3 techniques. GPT and Grok: bounded, 2–3 capabilities. GPT: "one integrated problem beats a checklist." | **GPT/Grok.** A full pipeline in 25 min invites failure or copy-paste. |
| **Wrap-up diagram placement** | GPT: reconstruct early, before the case. Grok: after the transfer task, so it summarizes what was just done. Muse: late, before the preview. MiMo: relational stack diagram only. | **Grok.** A diagram completed after doing the work is consolidation. Before the work, it is a pre-test the case already covers. |
| **Multiple-choice items** | GPT: acceptable for misconception discrimination if learners must justify. Muse: "no standalone MCQ," yet its predict cell is MCQ. Grok and MiMo: avoid. | **GPT's narrow allowance.** See §4. |
| **Evidence claims** | Muse cites effect sizes ("triples retention," "2x," "doubles transfer"). GPT explicitly warns that retrieval research mostly uses prose/facts and that transfer to engineering is not automatic. | **GPT.** Treat Muse's multipliers as unsupported. Pilot and measure active time plus delayed performance on a new instance. |
| **Cell length** | Grok: keep short cells. GPT: the 15-line rule is a preference, and coherent functions can beat fragmented state. | Minor. Follow GPT where fragmentation creates hidden-state bugs. |

**Unique ideas worth keeping:**
- **GPT:** a clean-state restart-and-run-all check, tests that check behavior rather than matching the author's implementation, and not forcing LoRA or speculative decoding into the NCAA project.
- **Grok:** prevent scroll-ahead; no solution visible directly below the task.
- **Muse:** clear pre-executed outputs before committing; open each notebook with an observable contract.
- **MiMo:** learner-authored retrieval questions; fade scaffolding across weeks (heavy in Week 1, none by Week 5).
- **Muse and Grok:** Parsons problems for order-and-invariant topics.

---

## 3. ONE STRUCTURAL CHANGE

All five panelists converge on this:

**Replace the closing "What you learned" summary with a 15–20 min checked transfer task.**

Spec, merged from GPT, Grok, Muse, and MiMo:
1. **Changed condition.** Use a new slice, a constraint, or a broken fixture. It must not be "rerun the demo with a different column."
2. **Load-bearing blanks.** Blank the split boundary, join keys, loss, or threshold. Do not blank imports or API trivia.
3. **Assert cell.** Check shape, no-leakage invariant, metric within tolerance, or a property test. Do not show the solution above the fold.
4. **Support.** Provide a hint ladder plus a collapsed reference solution.
5. **Pay for the minutes.** Delete the summary to fund the time. Its bullets become the next day's retrieval opener.

The rationale is that every other mechanism (spacing, wrap-ups, retrieval) presupposes that each day left a procedure worth retrieving. Muse puts it as: "Make it un-runnable without thinking first."

---

## 4. ON QUIZZES

**Verdict:** No standalone quiz notebooks. No multiple-choice items as the assessment system. No terminology, API-signature, true/false, or select-all items.

**The basis is transfer-appropriate processing.** The test should resemble the performance (Muse, Grok, MiMo). Recognizing a correct pipeline is not evidence of building one (GPT).

**What counts as "quiz" instead:**
- Embedded predict-then-run prompts
- Assert-checked code production
- Bug repair
- Test-writing
- Choose-and-justify under constraints
- Short constructed explanations

**When multiple-choice is warranted (GPT, partly Muse):**
- Inline, inside the flow of the notebook.
- Low-stakes.
- Answered before the reveal.
- Each distractor is a known misconception (for example, a tensor-shape option set).
- The learner must justify the choice.
- Explanatory feedback follows.

**Timing:**
- Do not quiz on the same day the material is learned (Grok: that is still massed practice).
- For procedures, give feedback immediately, so learners don't rehearse a leaking split for 20 minutes (Grok).

---

## 5. WEEK WRAP-UP DESIGN (~55 min)

**Principle:** Days install procedures; wrap-ups install the choice among them (Grok). Strip topic labels so method selection is tested, not just execution (GPT). It should feel harder and slower than a day notebook.

| # | Section | Min | Purpose | Source |
|---|---|---|---|---|
| 1 | **Closed-notes retrieval** | 8–10 | Testing effect. Mix code completion, "which tool and why," and bug ID. Include 1–2 items from prior weeks. | All |
| 2 | **Blank discrimination table** | 5 | Situations as rows; learner fills tool and failure mode, then reveal. Builds the "which one, here?" schema. | Grok, MiMo |
| 3 | **Bounded integrated case** | 25 | Combine 2–3 capabilities on the NCAA bundle with one planted defect. Example: "Should this candidate model be promoted?" Learner verifies the evaluation boundary, fixes the bug, adds a regression test, and compares the right metrics. Asserts check the metric and the invariant. | GPT, Grok, Muse |
| 4 | **Decision memo / PR review** | 5–8 | Defend ship/reject, or review a teammate's flawed PR. Builds MLOps judgment. Grade with a rubric plus an exemplar, not asserts. | GPT, Muse |
| 5 | **Error retrospective and repair** | 5 | Name two wrong predictions or bugs from the week, the old mental model, and the new one. Fix the most consequential error. | MiMo, GPT |
| 6 | **Learner-completed diagram** | 5 | Half-blank architecture map; fill edges and failure points; reveal the author version as an answer key. One per week, replacing the daily decorative diagrams. | Grok, Muse, MiMo |
| 7 | **Forward preview** | 2 | One unsolved problem plus the prerequisite procedure for next week. Not a topic list; ≤150 words. | All |

If time is tight, merge sections 4 and 5.

---

## 6. WHAT TO DROP

| Feature | Flagged by | Action |
|---|---|---|
| **"What you learned" summaries** | All 5 (MiMo: "single worst offender") | Replace with write-before-reveal recall, or move the points into the next day's opener. |
| **Decorative ASCII/Mermaid diagrams that restate code** | GPT, Muse, Grok, MiMo | Keep only diagrams the learner must use to decide or diagnose. Move consolidation diagrams into wrap-ups as learner tasks. |
| **Long motivating intros** | GPT, Muse, Grok, MiMo | Limit to one concrete production problem in ≤150 words. |
| **Prose narrating visible code** | GPT, Grok, MiMo | Narrate only non-obvious invariants and failure modes. |
| **Unprompted "key insight" blockquotes** | GPT, Muse, MiMo | Precede each with a question, or cut. |
| **Shift+Enter-only cells and pre-executed outputs** | Grok, Muse (Claude implied) | Every cell should require a prediction, modification, or decision. Clear outputs before committing. |
| **Restated sklearn basics** | MiMo, Grok | Assume `Pipeline`, `fit`/`predict`, and train/test splits. |
| **Solutions visible directly below tasks** | Grok | Use collapsed cells or asserts only. |

**Do not drop:**
- Short cells (Grok).
- Helpful scaffolding for genuinely new territory such as autograd and KV-cache (GPT, Claude citing expertise reversal).

The target is redundant exposition, not guidance.
