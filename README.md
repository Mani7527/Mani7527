<p align="center">
  <img src="./assets/header.svg" width="100%" alt="Manikesh — Open source, Python & AI tooling, full-stack web" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/manikesh-kumar-a9556537a/"><img src="https://img.shields.io/badge/LinkedIn-0d1117?style=for-the-badge&logo=linkedin&logoColor=0A66C2" alt="LinkedIn" /></a>
  <a href="https://leetcode.com/u/Mani16575/"><img src="https://img.shields.io/badge/LeetCode-0d1117?style=for-the-badge&logo=leetcode&logoColor=FFA116" alt="LeetCode" /></a>
  <a href="https://codeforces.com/profile/Mani16575"><img src="https://img.shields.io/badge/Codeforces-0d1117?style=for-the-badge&logo=codeforces&logoColor=1F8ACB" alt="Codeforces" /></a>
  <a href="https://github.com/Mani7527"><img src="https://img.shields.io/badge/GitHub-0d1117?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
</p>

---

## 👋 About me

I'm a student at **Mirai School of Technology** who likes digging into real codebases and fixing the bugs other people trip over.

Most of my time goes into open source: I've had fixes merged into **MLflow**, **Haystack**, **ONNX IR** and the **RISC-V ISA Explorer**, and I have PRs in review across pandas, Docling, WasmEdge, Headlamp, Parse Server and Google's LangExtract. Outside of that I build AI tools that run locally and full-stack web apps.

- 🔭 Contributing to Python AI/ML libraries and cloud-native projects
- 🧠 Learning GenAI in depth: LLM APIs, RAG, vector databases, on-device inference
- 🤝 Open to internships in backend, ML engineering and open source

---

## 🌍 Open Source Contributions

<table>
<tr>
<td width="80" align="center" valign="top">
  <a href="https://github.com/mlflow/mlflow"><img src="https://github.com/mlflow.png" width="56" alt="MLflow" /></a>
</td>
<td valign="top">

**MLflow** &nbsp;·&nbsp; *merged*<br/>
<sub>Open source AI engineering platform</sub>

- [#28133](https://github.com/mlflow/mlflow/pull/28133) Keep falsy tool outputs when extracting tool calls from traces
- [#28115](https://github.com/mlflow/mlflow/pull/28115) Escape literal braces in `PromptVersion.to_single_brace_format` *(in review)*

</td>
</tr>
<tr>
<td width="80" align="center" valign="top">
  <a href="https://github.com/deepset-ai/haystack"><img src="https://github.com/deepset-ai.png" width="56" alt="Haystack" /></a>
</td>
<td valign="top">

**Haystack (deepset)** &nbsp;·&nbsp; *merged*<br/>
<sub>LLM orchestration framework</sub>

- [#13932](https://github.com/deepset-ai/haystack/pull/13932) Raise `RouteConditionException` for all `ConditionalRouter` condition errors
- [#13967](https://github.com/deepset-ai/haystack/pull/13967) Make `DocumentCleaner` pick repeated substrings deterministically *(in review)*

</td>
</tr>
<tr>
<td width="80" align="center" valign="top">
  <a href="https://github.com/onnx/ir-py"><img src="https://github.com/onnx.png" width="56" alt="ONNX" /></a>
</td>
<td valign="top">

**ONNX IR** &nbsp;·&nbsp; *merged*<br/>
<sub>In-memory representation for ONNX, in Python</sub>

- [#554](https://github.com/onnx/ir-py/pull/554) Fix `convert_attribute` for TENSORS built from TensorProtos

</td>
</tr>
<tr>
<td width="80" align="center" valign="top">
  <a href="https://github.com/riscv/riscv-isa-explorer"><img src="https://github.com/riscv.png" width="56" alt="RISC-V" /></a>
</td>
<td valign="top">

**RISC-V ISA Explorer** &nbsp;·&nbsp; *merged*<br/>
<sub>Visualizer for RISC-V extensions and profiles</sub>

- [#651](https://github.com/riscv/riscv-isa-explorer/pull/651) Use integer registers in Zfinx, Zdinx and Zhinx examples
- [#639](https://github.com/riscv/riscv-isa-explorer/pull/639) Keep F out of the `-march` for Zfinx instructions

</td>
</tr>
</table>

**In review:** [pandas](https://github.com/pandas-dev/pandas/pull/72327) · [Docling](https://github.com/docling-project/docling/pull/5590) · [docling-core](https://github.com/docling-project/docling-core/pull/1073) · [WasmEdge](https://github.com/WasmEdge/WasmEdge/pull/5676) · [Headlamp](https://github.com/kubernetes-sigs/headlamp/pull/8825) · [LangExtract](https://github.com/google/langextract/pull/634) · [Parse Server](https://github.com/parse-community/parse-server/pull/10898) · [Parse Dashboard](https://github.com/parse-community/parse-dashboard/pull/3532) · [AsyncAPI](https://github.com/asyncapi/website/pull/5943) · [p5.js](https://github.com/processing/p5.js-website/pull/1673)

---

## 🚀 Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### [🎙️ voice-notes-demo](https://github.com/Mani7527/voice-notes-demo)
Command-line tool that turns a recorded voice note into a markdown note with a summary, action items and a timestamped transcript. **Runs fully on your laptop**, so audio never leaves the machine.

- Whisper for speech-to-text, Qwen3 for a JSON-schema summary
- Both models on CPU with OpenVINO GenAI
- ~0.5 s to transcribe and 3–5 s to summarise a 20 s note on Apple Silicon

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" /> <img src="https://img.shields.io/badge/OpenVINO-0071C5?style=flat-square&logo=intel&logoColor=white" /> <img src="https://img.shields.io/badge/Whisper-0d1117?style=flat-square" />

</td>
<td width="50%" valign="top">

### [🤖 GenAI: AI Tutor & RAG](https://github.com/Mani7527/GenAi)
Hands-on Generative AI projects: an interactive AI tutor and a full Retrieval-Augmented Generation pipeline.

- CLI AI tutor on Gemini with structured JSON output and rate-limit handling
- RAG system that loads and chunks PDFs, builds a ChromaDB index and answers grounded questions

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" /> <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" /> <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" />

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🛒 ShopKart](https://github.com/Mani7527/shopkart-react)
E-commerce frontend with product listing and product detail pages.

- Built with React and Vite
- Component-based UI with routing between list and detail views

<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" /> <img src="https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white" />

</td>
<td width="50%" valign="top">

### [🎓 Student Management System](https://github.com/vikash2006-dot/Student-Management-System)
Team project for managing student records.

- Implemented user registration and login ([#10](https://github.com/vikash2006-dot/Student-Management-System/pull/10))
- Built the "View All Students" feature ([#9](https://github.com/vikash2006-dot/Student-Management-System/pull/9))

<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" /> <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" />

</td>
</tr>
</table>

---

## 🛠️ Tech Stack

**Languages**<br/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" /> <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" /> <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" /> <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" /> <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" />

**AI / ML**<br/>
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" /> <img src="https://img.shields.io/badge/OpenVINO-0071C5?style=for-the-badge&logo=intel&logoColor=white" /> <img src="https://img.shields.io/badge/ChromaDB-FF6446?style=for-the-badge" /> <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" /> <img src="https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white" /> <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" />

**Backend & Data**<br/>
<img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" /> <img src="https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express&logoColor=white" /> <img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" /> <img src="https://img.shields.io/badge/EJS-B4CA65?style=for-the-badge&logo=ejs&logoColor=black" />

**Frontend**<br/>
<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" /> <img src="https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white" />

**Tools**<br/>
<img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" /> <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" /> <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />

---

## 🏆 Highlights

- ✅ **Merged PRs** in MLflow, Haystack, ONNX IR and RISC-V ISA Explorer
- 🔍 **15+ open PRs** across pandas, Docling, WasmEdge, Headlamp, Parse, LangExtract and more
- 🧪 Built a fully local voice-notes assistant with Whisper + Qwen3 on OpenVINO
- 💻 Competitive programming on [LeetCode](https://leetcode.com/u/Mani16575/) and [Codeforces](https://codeforces.com/profile/Mani16575)

---

## 📊 GitHub Activity

<p align="center">
  <img src="https://raw.githubusercontent.com/Mani7527/Mani7527/output/stats.svg" height="190" alt="GitHub Stats" />
  &nbsp;
  <img src="https://raw.githubusercontent.com/Mani7527/Mani7527/output/langs.svg" height="190" alt="Top Languages" />
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Mani7527&background=0d1117&border=30363d&stroke=30363d&ring=a78bfa&fire=a78bfa&currStreakNum=ffffff&sideNums=ffffff&currStreakLabel=a78bfa&sideLabels=00d4ff&dates=8b949e" alt="GitHub Streak Stats" />
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Mani7527/Mani7527/output/github-snake-dark.svg" alt="GitHub Contribution Snake" />
</p>

---

<p align="center">
  <b>Let's build something.</b> Reach out on <a href="https://www.linkedin.com/in/manikesh-kumar-a9556537a/">LinkedIn</a> or see my problem solving on <a href="https://leetcode.com/u/Mani16575/">LeetCode</a> and <a href="https://codeforces.com/profile/Mani16575">Codeforces</a>.
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=Mani7527&color=0d1117&style=flat-square&label=profile+views" alt="Profile views" />
</p>
