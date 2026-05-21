# omni-architect-playwright 🤖🎭

An enterprise-grade, AI-augmented Quality Assurance (QA) protocol designed to allow autonomous agents (`PLANNER`, `GENERATOR`, `HEALER`) to completely own, execute, and maintain a Playwright automation codebase without human code intervention.

This repository serves as a plug-and-play **AI Skill** that enforces a strict, three-stage operational pipeline directly within an AI agent's system prompt or knowledge base.

---

## Quick Start

1. Create the blueprint directory (first-run):

```bash
mkdir -p .omni-architect/blueprints
```

2. Preview the master specification quickly from Python:

```bash
python -c "from tool import OmniArchitectProtocolLoader; print(OmniArchitectProtocolLoader().get_protocol_text()[:1000])"
```

Note: The `templates/MASTER_AI_TESTING_SPEC.md` file is agent-maintained. Do not edit it directly — agents will update it. Version: 1.1.0


## 📐 The 3-Stage QA Operational Pipeline

1. **The PLANNER:** Conducts the application intake interview, builds the directory tree, inventories E2E testing scenarios, and generates architectural blueprints.
2. **The GENERATOR:** Executes a tiered implementation process from Page Object Models (POM) up to fully integrated, auto-waiting E2E business flows.
3. **The HEALER:** Automatically intercepts test failures, evaluates root causes against strict Rules of Engagement, refactors locators safely, and updates the specification.

---

## 📦 Repository Structure

```text
omni-architect-playwright/
├── templates/
│   └── MASTER_AI_TESTING_SPEC.md   # The Source of Truth specification file
├── README.md                      # Human and Agent onboarding guide
├── ai-plugin.json                 # Discovery manifest for LLM plugin registries
└── tool.py                        # Python loader tool for multi-agent frameworks
```

## 🛡️ Core QA Guiding Principles Enforced
* **Strict Page Object Model (POM) Isolation:** ...
* **Selector Hierarchy of Quality:** ...


## 🤝 Acknowledgments & Credits

This protocol and the accompanying agentic architecture were developed through a collaboration between **FINKI** and **G+D Netcetera**.


---

*Maintained under the Omni-Architect Protocol standard. The human reads and approves; the agents write and execute.*