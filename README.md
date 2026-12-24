<img width="100%" src="assets/hello.svg" alt="&gt; Hello, I’m Vaishnavi" />

<table>
<tr>
<td width="69%" valign="middle">
<h3>About me</h3>
<p>I’m <strong>Vaishnavi K</strong>, a Computer Science Engineering student specialising in AI at KLE Technological University (Class of 2028).</p>
<p>I build retrieval systems and compilers. I like following a question all the way down to the code. Which passages did the model see? How many bytes crossed from the GPU to the CPU?</p>
<p>I’m looking for research opportunities in <strong>information retrieval and GPU computing</strong>. Away from the keyboard, I sketch, paint and write.</p>
<a href="https://www.linkedin.com/in/vaishnavi-k-212-/">LinkedIn</a>　·　<a href="mailto:vaishnavipk212@gmail.com">Email</a>　·　<a href="https://github.com/vaishnavi-212?tab=repositories">All repositories</a>
</td>
<td width="31%" align="center" valign="middle"><img src="assets/typing-cat.gif" width="220" alt="A cat typing away at a keyboard" /></td>
</tr>
</table>


<img width="100%" src="assets/section1.svg" alt="Selected work" />

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG"><img width="100%" src="assets/work0.svg" alt="GPU vector search for RAG" /></a>
<h3><a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG">GPU vector search for RAG</a></h3>
<sub>CUDA · C++ · Python</sub>
<p>A CUDA retrieval engine ranks document passages by similarity to a query and selects the closest matches directly on the GPU.</p><p>On one million synthetic vectors, Top-5 retrieval took <strong>3.94 ms</strong>, <a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG/blob/main/benchmarks/v2_benchmark_1M.txt">32.7× faster than a single CPU thread</a>.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Scientific-paper-understander"><img width="100%" src="assets/work1.svg" alt="PaperTrace" /></a>
<h3><a href="https://github.com/vaishnavi-212/Scientific-paper-understander">PaperTrace</a></h3>
<sub>Python · Qwen · FastAPI</sub>
<p>PaperTrace explains scientific papers using evidence from the original text. Each explanation links to supporting paragraphs so readers can check the claims in context.</p><p>A verification step flags claims that the cited passages do not support.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/RakshaNet"><img width="100%" src="assets/work2.svg" alt="RakshaNet" /></a>
<h3><a href="https://github.com/vaishnavi-212/RakshaNet">RakshaNet</a></h3>
<sub>TypeScript · RAG</sub>
<p>RakshaNet identifies recurring scam patterns across incident reports. It combines keyword signals, blacklist matches and comparisons with previous cases to explain why a report may warrant investigation.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator"><img width="100%" src="assets/work3.svg" alt="Compiler Studio" /></a>
<h3><a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator">Compiler Studio</a></h3>
<sub>C · Flex · Bison · RISC-V</sub>
<p>Compiler Studio visualises how a subset of C becomes RISC-V assembly. Two interchangeable parsers feed a shared back end, exposing each stage from syntax analysis to optimisation and <a href="https://github.com/vaishnavi-212/C-compiler-and-code-generator/blob/main/examples/05_register_pressure.c">register allocation</a>.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Ayojna"><img width="100%" src="assets/work4.svg" alt="Ayojna" /></a>
<h3><a href="https://github.com/vaishnavi-212/Ayojna">Ayojna</a></h3>
<sub>Machine learning · Storage</sub>
<p>Ayojna forecasts how often data will be accessed and recommends where to store it across hot, warm and cold tiers. Each proposed move includes estimated savings and a payback period, subject to capacity and migration limits.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/vaishnavi-212/Checksum"><img width="100%" src="assets/work5.svg" alt="Checksum" /></a>
<h3><a href="https://github.com/vaishnavi-212/Checksum">Checksum</a></h3>
<sub>XGBoost · SHAP · FastAPI</sub>
<p>Checksum audits hiring models for disparities in selection rates across groups. It supports three levels of access, from historical decisions alone to a scoring API or the full model, and identifies which factors influence individual predictions when model access permits.</p>
</td>
</tr>
</table>

<img width="100%" src="assets/section2.svg" alt="Research notebook" />

<p><strong>When does retrieving more context help?</strong></p><p>In a <a href="https://github.com/vaishnavi-212/GPU-Accelerated-Vector-Search-for-RAG/blob/main/frontend/src/retrieval_evaluation.json">pilot with 12 questions across two PDFs</a>, the first five chunks already contained at least one relevant page for every question. Retrieving ten helped find additional evidence.</p><p>Page recall rose from <strong>84.7% to 95.8%</strong>, but page precision fell from <strong>36.1% to 24.7%</strong>. For one question about false sharing, page 2 appeared three times but the search missed page 10, one of the two reference pages.</p>
<p><strong>Next experiment</strong>　Compare standard Top-5 retrieval with a method that favours distinct pages. Keep the five-passage limit fixed and measure recall and precision on unseen documents.</p>


<img width="100%" src="assets/section3.svg" alt="More projects" />

<p><a href="https://github.com/vaishnavi-212/PRISM"><strong>PRISM</strong></a>　Estimates how workloads interfere with one another so a Kubernetes scheduler can choose a node with less contention.</p>
<p><a href="https://github.com/vaishnavi-212/Algometis"><strong>AlgoMetis</strong></a>　Turns problem descriptions into algorithm recommendations and visualises each approach step by step.</p>
<p><a href="https://github.com/vaishnavi-212/GameVerse"><strong>GameVerse</strong></a>　An offline-first gaming platform that runs in the browser without accounts or ads.</p>


<img width="100%" src="assets/section4.svg" alt="My tech stack" />

<table>
<tr><td width="30%"><strong>Languages</strong></td><td><img height="38" src="assets/ic0.svg" alt="Python, Java, JavaScript, TypeScript, C, C++" /></td></tr>
<tr><td width="30%"><strong>AI &amp; data</strong></td><td><img height="38" src="assets/ai.svg" alt="PyTorch, TensorFlow, scikit-learn, MATLAB, Anaconda" /> <img height="38" src="assets/jupyter.svg" alt="Jupyter" /> <img height="38" src="assets/kaggle.svg" alt="Kaggle" /></td></tr>
<tr><td width="30%"><strong>Frontend</strong></td><td><img height="38" src="assets/ic10.svg" alt="React, Next.js, Tailwind, HTML, CSS" /></td></tr>
<tr><td width="30%"><strong>Backend</strong></td><td><img height="38" src="assets/ic9.svg" alt="FastAPI, Node.js, Express, Firebase" /></td></tr>
<tr><td width="30%"><strong>Databases</strong></td><td><img height="38" src="assets/ic11.svg" alt="PostgreSQL, MongoDB, MySQL, SQLite" /> <img height="38" src="assets/supabase.svg" alt="Supabase" /></td></tr>
<tr><td width="30%"><strong>Tools &amp; cloud</strong></td><td><img height="38" src="assets/ic17.svg" alt="Git, GitHub, VS Code, IntelliJ, Docker" /> <img height="38" src="assets/ic14.svg" alt="Vercel" /> <img height="38" src="assets/railway.svg" alt="Railway" /></td></tr>
<tr><td width="30%"><strong>Platforms</strong></td><td><img height="38" src="assets/ic19.svg" alt="Windows, Linux, macOS" /></td></tr>
</table>
<p><sub>Also working with CUDA · NumPy · Pandas · SciPy · Matplotlib · SHAP · XGBoost · LangChain · Neon · Render · Code::Blocks</sub></p>

<img width="100%" src="assets/section5.svg" alt="GitHub activity" />

<p align="center"><a href="https://github.com/vaishnavi-212/"><img width="65%" src="https://streak-stats.demolab.com?user=vaishnavi-212&hide_border=true&background=191735&ring=FFA887&fire=FFCF85&currStreakLabel=FFA887&sideLabels=EEEAE4&currStreakNum=EEEAE4&sideNums=EEEAE4&dates=C1B8EC&cache_seconds=1800" alt="GitHub contributions and streaks" /></a></p>
<img width="100%" src="assets/activity.svg" alt="Last 84 days of GitHub contributions, one column per week" />
<p align="center"><sub>Each column is one week. Taller blocks mean more contributions that day.</sub></p>
<hr>
<img src="assets/footer.svg" width="100%" alt="May the pursuit of knowledge never cost us the ability to wonder." />
