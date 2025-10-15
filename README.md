# 🧠 Agentic AI Engineering Team

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/Framework-CrewAI-8A2BE2.svg)](https://www.crewai.com/)
[![GitHub Stars](https://img.shields.io/github/stars/emsikes/agentic-ai-engineering-team?style=social)](https://github.com/emsikes/agentic-ai-engineering-team/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/emsikes/agentic-ai-engineering-team?color=yellow)](https://github.com/emsikes/agentic-ai-engineering-team/commits/main)

> A modular, multi-agent AI “engineering team” built with **CrewAI**, demonstrating autonomous task planning, delegation, and collaborative problem solving.

---

## 🧭 Overview

The **Agentic AI Engineering Team** is an experimental research project exploring how autonomous agents can coordinate like human software engineering teams.  
Each agent has a defined **role**, **goal**, and **toolset**, allowing them to plan, build, test, and improve collaboratively.

---

## ⚙️ Core Technologies

| Layer | Technology |
|-------|-------------|
| 🧩 **Orchestration Framework** | [CrewAI](https://www.crewai.com/) |
| 💬 **LLM Backend** | OpenAI GPT / Claude / Local Models |
| 🧠 **Agents** | Python-based Crew definitions using YAML & JSON config |
| 🔧 **Environment** | `uv` package manager, `pyproject.toml` |
| 🧰 **Tools** | Web Search, Planning, File I/O, Memory Context |
| 📂 **Structure** | `src/engineering_team/` package with modular design |

---

## 🧱 Project Structure

```
agentic-ai-engineering-team/
├── src/
│   └── engineering_team/
│       ├── agents/              # Individual role definitions
│       ├── tasks/               # Task specs and orchestration logic
│       ├── tools/               # Tool functions and interfaces
│       ├── crew.py              # Crew setup and execution flow
│       └── __init__.py
├── knowledge/                   # Contextual datasets or knowledge bases
├── output/                      # Sample agent outputs
├── pyproject.toml               # Build configuration
├── uv.lock                      # Dependency lockfile
└── README.md
```

---

## 🚀 Quick Start

### 1️⃣ Clone and Setup

```bash
git clone https://github.com/emsikes/agentic-ai-engineering-team.git
cd agentic-ai-engineering-team
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2️⃣ Configure Environment

Set up your API keys for LLM providers:

```bash
export OPENAI_API_KEY="your_key_here"
export ANTHROPIC_API_KEY="your_key_here"
```

### 3️⃣ Run the Demo Crew

```bash
python -m src.engineering_team.crew
```

Agents will begin planning, assigning, and validating tasks autonomously.

---

## 🧩 Example Agents

| Agent | Description |
|--------|--------------|
| 🧠 **Planner** | Defines the overall development roadmap |
| 👨‍💻 **Developer** | Generates implementation logic and pseudocode |
| 🧪 **Tester** | Validates outputs, ensures correctness |
| 🧾 **Reviewer** | Reviews and consolidates results |
| 🗂 **Coordinator** | Oversees workflow and maintains memory context |

---

## 🔍 Example Output

```text
[Planner] → Breaking task into modules
[Developer] → Implementing module_1.py
[Tester] → Unit test passed: module_1.py ✅
[Reviewer] → Code quality 9.1/10. Suggest docstring updates.
```

---

## 🧠 Concepts Demonstrated

- **Multi-agent orchestration**
- **Autonomous task decomposition**
- **LLM-driven planning and reasoning**
- **Reflection & memory chaining**
- **CrewAI hierarchical workflows**
- **Delegation and collaboration between agents**

---

## 🧪 Testing

```bash
pytest tests/
```

Ensure logic consistency and validate agent workflows before production use.

---

## 🛠️ Roadmap

- [ ] Add Retrieval-Augmented Memory  
- [ ] Integrate GitHub issue automation  
- [ ] Add Crew Dashboard (Streamlit)  
- [ ] Support local LLM inference via Ollama  
- [ ] Extend with data engineering and analytics agents  

---

## 🤝 Contributing

Contributions welcome!  
Fork the repo → create a branch → open a pull request with clear descriptions.

```bash
git checkout -b feature/new-agent
git commit -m "Add documentation specialist agent"
git push origin feature/new-agent
```

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

---

## 🧭 Author

**Matt Sikes**  
Principal Architect • AI & Data Engineering Enthusiast  
🔗 [GitHub](https://github.com/emsikes) • [LinkedIn](https://linkedin.com/in/matt-sikes)

---

## ⭐ Acknowledgments

Built with ❤️ using [CrewAI](https://www.crewai.com/) — enabling collaborative agentic intelligence for autonomous software teams.
