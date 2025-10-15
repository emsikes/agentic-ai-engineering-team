# 🧠 Agentic AI Engineering Team

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/Framework-CrewAI-8A2BE2.svg)](https://www.crewai.com/)
[![GitHub Stars](https://img.shields.io/github/stars/emsikes/agentic-ai-engineering-team?style=social)](https://github.com/emsikes/agentic-ai-engineering-team/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/emsikes/agentic-ai-engineering-team?color=yellow)](https://github.com/emsikes/agentic-ai-engineering-team/commits/main)

> A modular, multi-agent AI “engineering team” built with **CrewAI**, demonstrating autonomous software design, implementation, testing, and UI generation.

---

## 🧭 Overview

The **Agentic AI Engineering Team** is an experimental research project that simulates a real-world software engineering workflow — entirely executed by AI agents.

Each agent has a clearly defined **role**, **goal**, and **responsibility**, mirroring the collaboration dynamics of an actual product team.  
The system demonstrates how autonomous AI agents can coordinate to plan, design, implement, test, and demonstrate software features end-to-end.

---

## ⚙️ Core Technologies

| Layer | Technology |
|-------|-------------|
| 🧩 **Orchestration Framework** | [CrewAI](https://www.crewai.com/) |
| 💬 **LLM Backend** | OpenAI GPT / Claude / Local Models |
| 🧠 **Agents** | CrewAI YAML definitions & Python roles |
| 🧰 **Tools** | Gradio, Pytest, Planning, File I/O, Memory Context |
| ⚙️ **Environment** | `uv` package manager, `pyproject.toml` |
| 📂 **Structure** | `src/engineering_team/` modular package design |

---

## 🧱 Project Structure

```
agentic-ai-engineering-team/
├── src/
│   └── engineering_team/
│       ├── agents/              # Agent definitions & behavior logic
│       ├── tasks/               # Task orchestration definitions
│       ├── tools/               # Supporting utilities and tool functions
│       ├── crew.py              # Crew setup and workflow coordination
│       └── __init__.py
├── knowledge/                   # Contextual or project-specific data
├── output/                      # Sample agent outputs and run logs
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

```bash
export OPENAI_API_KEY="your_key_here"
export ANTHROPIC_API_KEY="your_key_here"
```

### 3️⃣ Run the Demo Crew

```bash
python -m src.engineering_team.crew
```

The agents will autonomously plan, design, code, test, and generate a functional demo UI.

---

## 🧩 Agent Roles

| Agent | Role Description |
|--------|------------------|
| 🧠 **Engineering Lead** | Interprets high-level requirements and produces a **detailed backend design** for the system. Defines inputs, outputs, classes, and function-level specifications for implementation. |
| 👨‍💻 **Backend Engineer** | Implements the **Python backend logic** following the Engineering Lead’s design. Focuses on correctness, readability, and modularity to achieve the intended behavior. |
| 🧩 **Frontend Engineer** | Builds a **Gradio-based user interface** for the backend program. The UI should allow users to interact with the system and demonstrate its core functionality through a simple, clean layout. |
| 🧪 **Test Engineer** | Writes **Python unit tests** using `pytest` to validate the backend implementation. Ensures functions meet design specs and outputs are consistent under different conditions. |

Each agent contributes its outputs to a shared workspace, enabling the next stage of the development pipeline.

---

## 🔍 Example Output

```text
[Engineering Lead] → Designed backend class "TextSummarizer" with summarize() method
[Backend Engineer] → Implemented class and verified logic in Python
[Frontend Engineer] → Built Gradio UI with text input and summary output
[Test Engineer] → Wrote pytest test_textsummarizer.py ✅
```

---

## 🧠 Concepts Demonstrated

- Multi-agent orchestration via CrewAI  
- End-to-end software lifecycle simulation  
- Autonomous code generation and review  
- Cross-agent communication and task dependency handling  
- UI and testing automation through delegated roles  

---

## 🧪 Testing

```bash
pytest tests/
```

Run automated unit tests produced by the `Test Engineer` agent to verify correctness.

---

## 🛠️ Roadmap

- [ ] Add persistent memory and context tracking  
- [ ] Integrate evaluation metrics for agent collaboration  
- [ ] Expand agent roles (e.g., Data Engineer, QA Reviewer)  
- [ ] Introduce feedback/reflection loops  
- [ ] Add visualization dashboard (Streamlit or Gradio)  

---

## 🤝 Contributing

Contributions welcome!  
Fork the repo → create a branch → open a pull request.

```bash
git checkout -b feature/new-agent
git commit -m "Add new role: documentation specialist"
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
