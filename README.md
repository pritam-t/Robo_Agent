# 🤖 RoboAgent — Agentic AI for Autonomous Robot Navigation

> *An autonomous robot that observes, reasons, plans, acts, and remembers — without a single hardcoded rule.*

## 📌 Overview

Traditional robots break the moment reality deviates from their hardcoded rules. **RoboAgent** solves this by implementing a full **Agentic AI loop** — a continuous cycle where the robot:

```
Observe → Reason → Plan → Act → Remember → Repeat
```

The result is a robot that navigates dynamic, unpredictable environments, understands high-level language goals, and genuinely learns from its own past experiences.

---

## 🧩 The Problem

Modern automation demands robots that can handle:

| Challenge | Description |
|---|---|
| **Uncertainty** | Obstacles unknown in advance |
| **Adaptability** | Environment changes mid-mission |
| **Memory** | Avoiding previously made mistakes |
| **Goal Understanding** | Interpreting language, not just coordinates |

Traditional rule-based systems (BFS, Dijkstra, if-else logic) fail at all of the above. They require complete knowledge of the environment, have no memory, and cannot understand natural language.

---

## ✅ Solution — Four Architectural Pillars

### Pillar 1 · Perception (`grid.py`)
The robot observes its full grid state at every step — its own position, all obstacle locations, and the goal. This snapshot feeds every subsequent decision.

### Pillar 2 · Reasoning (`brain.py`, `reasoning.py`)
Instead of hardcoded rules, the robot sends its observation to **OpenAI GPT-4o-mini**. The AI reasons about safe directions, proximity to the goal, and relevant past experiences. Chain-of-thought analysis is logged at each step.

### Pillar 3 · Planning (`planner.py`)
Two planners work in tandem:
- **BFS (Breadth-First Search)** — guarantees the shortest path when the map is known
- **AI Planner** — fallback for novel or partially known environments that BFS cannot handle

The controller automatically re-plans whenever the current path becomes invalid.

### Pillar 4 · Memory (`qdrant_store.py`)
Every step is stored in **Qdrant** as a semantic vector embedding using OpenAI's `text-embedding-3-small` model (1536 dimensions). Before each decision, the robot retrieves the most relevant past experiences via similarity search — genuine episodic memory.

---

## 🏗️ Architecture

```
controller.py  ←  Agent Orchestrator (the loop that ties everything together)
     │
     ├── grid.py          →  get_state()        [Perception]
     ├── brain.py         →  reason()           [AI Reasoning — GPT-4o-mini]
     ├── reasoning.py     →  chain_of_thought() [Step-by-step analysis]
     ├── planner.py       →  bfs_plan()         [BFS + AI Planner]
     └── qdrant_store.py  →  store_memory()     [Vector Memory — Qdrant]
```

---

## 🤖 What Makes This Agentic AI?

Most systems use AI as a stateless function — one input, one output. An **Agentic AI** is fundamentally different:

| Property | Description | How RoboAgent Implements It |
|---|---|---|
| **Autonomy** | Runs without step-by-step human direction | Full mission from a single goal command |
| **Reactivity** | Responds to real-world changes | Re-plans instantly when path is blocked |
| **Proactiveness** | Anticipates future states | BFS looks ahead before acting |
| **Memory** | Learns from past experience | Qdrant vector store with semantic retrieval |
| **Goal-Directedness** | Every action serves a high-level goal | All components converge on one objective |

> **Key insight:** `controller.py` is the agent orchestrator — not any single component, but the loop that connects them all. This is the defining characteristic of Agentic AI architecture.

---

## 🌍 Real-World Applications

| Domain | Use Case |
|---|---|
| 🏭 **Warehouse Robotics** | Amazon/Flipkart-style shelf-fetching bots navigating dynamic human environments |
| 🏥 **Hospital Delivery Robots** | Medicine and lab sample delivery through unpredictable hospital corridors |
| 🧹 **Autonomous Vacuum Cleaners** | Next-gen Roomba that understands "clean only the kitchen" and remembers furniture |
| 🚁 **Search & Rescue Drones** | Navigating disaster zones with completely unknown, shifting environments |
| 🚗 **Autonomous Vehicles** | Handling edge cases (debris, construction zones) beyond standard lane algorithms |

---

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.10+ |
| AI Reasoning | OpenAI GPT-4o-mini |
| Embeddings | OpenAI `text-embedding-3-small` (1536 dims) |
| Vector Database | Qdrant |
| Path Planning | BFS (custom implementation) |
| Orchestration | Custom agentic controller loop |

---

## 🚀 Getting Started

### Prerequisites

```bash
pip install openai qdrant-client
```

### Environment Setup

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

### Run the Agent

```bash
python controller.py
```

The agent will initialize the grid, connect to Qdrant, and begin its autonomous navigation loop. Logs will display the reasoning chain and memory retrievals at each step.

---

## 📁 Project Structure

```
roboagent/
├── controller.py       # Agent orchestrator — the main agentic loop
├── grid.py             # Environment representation & state observation
├── brain.py            # GPT-4o-mini reasoning interface
├── reasoning.py        # Chain-of-thought logging & analysis
├── planner.py          # BFS planner + AI fallback planner
├── qdrant_store.py     # Vector memory: store & retrieve past experiences
└── README.md
```

---

## 💡 Why Not Just Use Algorithms?

> *"We are not replacing the algorithm — BFS is still used inside RoboAgent for reliable path planning. What Agentic AI adds is everything BFS cannot do: language understanding, memory, reasoning, and adaptation. BFS is a tool the agent uses. The agent is more than the tool."*

| Capability | BFS / A\* | RoboAgent |
|---|---|---|
| Finds shortest path | ✅ | ✅ (uses BFS internally) |
| Handles dynamic obstacles | ❌ | ✅ |
| Understands language goals | ❌ | ✅ |
| Remembers past experiences | ❌ | ✅ |
| Reasons about trade-offs | ❌ | ✅ |
| Works in unknown environments | ❌ | ✅ |
| Improves over time | ❌ | ✅ |

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

*Built as part of an Artificial Intelligence & Robotics project.*