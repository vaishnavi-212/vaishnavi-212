<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/banner-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/banner-light.svg"><img src="profile-kit/contour/banner-light.svg" width="100%" alt="Hello, I’m Vaishnavi"></picture></p>

<table>
<tr>
<td width="69%" valign="middle">
<h3>About me</h3>
<p>I’m <strong>Vaishnavi K</strong>, a Computer Science and Artificial Intelligence undergraduate at <strong>KLE Technological University</strong> in Hubballi, India (Class of 2028).</p>
<p><strong>Research interests</strong> · Efficient AI systems, GPU computing, compiler optimization and reliable machine learning.</p>
<p>I’m looking for research internships in trustworthy AI. I’m particularly interested in how data leakage and weak evidence can lead to misleading conclusions. Away from the keyboard, I sketch, paint and <a href="https://createlikevk.wordpress.com/">write</a>.</p>
<p><a href="https://vaishnavi-k-portfolio.vercel.app/">Portfolio</a> · <a href="https://www.linkedin.com/in/vaishnavi-k-212-/">LinkedIn</a> · <a href="mailto:vaishnavi.k.connect@gmail.com">Email</a> · <a href="https://leetcode.com/u/vaishnavi212/">LeetCode</a> · <a href="https://github.com/vaishnavi-212?tab=repositories">All repositories</a></p>
</td>
<td width="31%" align="center" valign="middle"><img src="assets/typing-cat.gif" width="220" alt="A cat typing away at a keyboard" /></td>
</tr>
</table>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/section1-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/section1-light.svg"><img src="profile-kit/contour/section1-light.svg" width="100%" alt="Selected work"></picture></p>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Checksum"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/checksum-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/checksum-light.svg"><img src="profile-kit/contour/checksum-light.svg" width="100%" alt="Checksum"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/Checksum">Checksum</a></h3>
<sub>XGBoost · SHAP · FastAPI</sub>
<p>I traced an apparent hiring disparity to a reused random seed. In the synthetic training data, college tier leaked information about the outcome label.</p>
<p>I withdrew the original fairness claim, separated the random generators and added a correlation check for leakage.</p>
<p><a href="https://github.com/vaishnavi-212/Checksum/blob/main/README.md?plain=1#L114-L139">Correction report</a> · <a href="https://github.com/vaishnavi-212/Checksum/blob/main/notebooks/kaggle-checksum.ipynb">Training notebook</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Scientific-paper-understander"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/papertrace-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/papertrace-light.svg"><img src="profile-kit/contour/papertrace-light.svg" width="100%" alt="PaperTrace"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/Scientific-paper-understander">PaperTrace</a></h3>
<sub>Python · NLP · FastAPI</sub>
<p>I developed the explanation module and integrated the pipeline with the API. The module turns retrieved passages into claims with paragraph citations.</p>
<p>Readers can trace each claim to the paper. A separate verification stage can flag or withhold claims that the cited text does not support.</p>
<p><a href="https://github.com/vaishnavi-212/Scientific-paper-understander/blob/main/src/papertrace/generation/prompts.py">Generation prompts</a> · <a href="https://github.com/Bhoomified/Scientific-paper-understander/pull/2">My pull request</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/search-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/search-light.svg"><img src="profile-kit/contour/search-light.svg" width="100%" alt="GPU Vector Search for RAG"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG">GPU Vector Search for RAG</a></h3>
<sub>CUDA C++ · Python</sub>
<p>I built a visual comparison of four retrieval paths showing where scores are computed, where Top-K runs and which data crosses from GPU to CPU.</p>
<p>On 100,000 synthetic vectors, warm-index retrieval on an RTX 4500 Ada peaked at <strong>41.78×</strong> the speed of a sequential CPU baseline. This measures search alone. The separate recall study is below.</p>
<p><a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG/blob/main/frontend/src/ExecutionPaths.jsx">Execution paths</a> · <a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG/blob/main/README.md?plain=1#L739-L803">Benchmark table</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/compiler-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/compiler-light.svg"><img src="profile-kit/contour/compiler-light.svg" width="100%" alt="Compiler Studio"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator">Compiler Studio</a></h3>
<sub>C++ · Flex · Bison</sub>
<p>I implemented the RISC-V assembler, linker and loader for a Mini C compiler with two interchangeable parsers.</p>
<p>For <strong>30 programs across five configurations</strong>, the harness compares standard output and exit status with host GCC and cross-checks the result against the internal interpreter.</p>
<p><a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator/blob/main/compiler/src/assembler.cpp">Assembler</a> · <a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator/blob/main/tests/run_tests.py#L7-L44">Test harness</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/PRISM"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/prism-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/prism-light.svg"><img src="profile-kit/contour/prism-light.svg" width="100%" alt="PRISM"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/PRISM">PRISM</a></h3>
<sub>Python · Kubernetes</sub>
<p>I implemented workload scoring for our Kubernetes scheduler and a paired experiment that replays each arrival sequence under both schedulers.</p>
<p>Over <strong>30 simulated sequences</strong>, mean p99 slowdown fell from 1.74× to 1.59×. The share of workloads missing the service target stayed at 75.6%.</p>
<p><a href="https://github.com/vaishnavi-212/PRISM/blob/main/src/predictor/main.py">Predictor</a> · <a href="https://github.com/vaishnavi-212/PRISM/blob/main/src/evaluation/online_ab.py">Paired experiment</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Ayojna"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/ayojna-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/ayojna-light.svg"><img src="profile-kit/contour/ayojna-light.svg" width="100%" alt="Ayojna"></picture></a>
<h3><a href="https://github.com/vaishnavi-212/Ayojna">Ayojna</a></h3>
<sub>LightGBM · OR-Tools</sub>
<p>I implemented the storage placement solver in OR-Tools CP-SAT. It assigns data to tiers while accounting for capacity, latency and migration limits.</p>
<p>In our simulations using MSR Cambridge traces, median storage cost was <strong>14.5% lower</strong> than the best policy-compliant rule.</p>
<p><a href="https://github.com/vaishnavi-212/Ayojna/blob/main/ayojna/planner/exact.py">Placement solver</a> · <a href="https://github.com/vaishnavi-212/Ayojna/blob/main/README.md?plain=1#L414-L433">Results</a></p>
</td>
</tr>
</table>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/section2-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/section2-light.svg"><img src="profile-kit/contour/section2-light.svg" width="100%" alt="Research notebook"></picture></p>

### How did a fairness audit pick up a data bug?

In [Checksum’s training notebook](https://github.com/vaishnavi-212/Checksum/blob/main/notebooks/kaggle-checksum.ipynb), two supposedly independent steps produced the same random sequence. The audit detected a real association in the synthetic data, but the experiment could no longer tell us whether a model had learned to rely on college prestige. [Read the correction](https://github.com/vaishnavi-212/Checksum/blob/main/README.md?plain=1#L114-L139).

**What I’d test next** — Run the audit on synthetic data with zero planted bias, then increase the known effect in small steps. Measure how often the audit raises a false alarm and how often it detects the effect.

### When does more context help?

In a [separate evaluation with 12 annotated questions across two PDFs](https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG/blob/main/frontend/src/retrieval_evaluation.json), the first five passages already hit at least one relevant page for every question. Doubling the number of passages found more supporting pages, but also brought in more irrelevant ones.

| Passages retrieved | Page recall | Page precision |
| --- | ---: | ---: |
| 5 | 84.72% | 36.11% |
| 10 | 95.83% | 24.65% |

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/section3-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/section3-light.svg"><img src="profile-kit/contour/section3-light.svg" width="100%" alt="More projects"></picture></p>

- [AlgoMetis](https://github.com/vaishnavi-212/Algometis) compares algorithm choices and shows how each approach executes.
- [RakshaNet](https://github.com/vaishnavi-212/RakshaNet) links scam reports by recurring details extracted from text and screenshots.
- [Wildfire Forecast](https://github.com/vaishnavi-212/wids-datathon-2026-wildfire-survival) estimates wildfire risk to evacuation zones over four time horizons.
- [Dhruva](https://github.com/vaishnavi-212/Dhruva) estimates vehicle motion during GPS outages. I built the Android app and navigation interface.

### Open source & recognition

- **GirlScript Summer of Code 2026** · Top 2% of contributors. My merged work in EaseMotion CSS includes a [search component](https://github.com/SAPTARSHI-coder/EaseMotion-css/pull/89398) and [responsive viewport utilities](https://github.com/SAPTARSHI-coder/EaseMotion-css/pull/85321).
- **Hackfest 2026** · Second place with Team CodeBlooded for Ayojna.
- **Yugantar** · Top 10 in our track and top 40 overall.
- **DoraDAO Fellow** · Top 100 at Dora Hack 2.0 with [GameVerse](https://github.com/vaishnavi-212/GameVerse).

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/section4-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/section4-light.svg"><img src="profile-kit/contour/section4-light.svg" width="100%" alt="My tech stack"></picture></p>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/stack-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/stack-light.svg"><img src="profile-kit/contour/stack-light.svg" width="100%" alt="Technology stack grouped by area. Expand the text list below for all 30 tools."></picture></p>

<details>
<summary>View tech stack as text</summary>

- **Languages** · Python, C++, C, Java, TypeScript, JavaScript
- **Machine learning** · PyTorch, TensorFlow, scikit-learn, LightGBM, XGBoost, SHAP
- **Computing** · NumPy, pandas, Anaconda, MATLAB, OR-Tools, CUDA
- **Web & data** · React, Node.js, FastAPI, PostgreSQL, SQL, Redis
- **Systems & tools** · Flex, Bison, Docker, Kubernetes, Git, GitHub

</details>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/section5-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/section5-light.svg"><img src="profile-kit/contour/section5-light.svg" width="100%" alt="GitHub activity"></picture></p>

<p><a href="https://github.com/vaishnavi-212?tab=overview"><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/activity-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/activity-light.svg"><img src="profile-kit/contour/activity-light.svg" width="100%" alt="GitHub contributions over the last 84 days"></picture></a></p>
<p align="center"><sub>Each bar represents one day. Gold marks the highest daily count.</sub></p>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="profile-kit/contour/footer-dark.svg"><source media="(prefers-color-scheme: light)" srcset="profile-kit/contour/footer-light.svg"><img src="profile-kit/contour/footer-light.svg" width="100%" alt="May the pursuit of knowledge never cost us the ability to wonder."></picture></p>
