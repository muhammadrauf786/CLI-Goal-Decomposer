# Product Requirements Document (PRD)

**Project Title:** Autonomous Task Solver (CLI Goal Decomposer)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** AI Developers, Automation Engineers.

## 1. Executive Summary & Objective
The CLI Goal Decomposer is an AI agent framework that takes a high-level, natural language user goal (e.g., "Build a markdown to HTML converter") and uses an LLM to autonomously break it down into a list of specific, actionable sub-tasks (e.g., "Parse CLI arguments", "Read file", "Convert Markdown", "Write output"). It acts as the planning phase of an autonomous coding agent.

## 2. Core Features & Capabilities
- **Goal Ingestion:** Accepts a broad, ambiguous user goal via CLI.
- **AI Task Decomposition:** Prompts OpenAI to generate a structured JSON array of discrete, sequential tasks required to accomplish the goal.
- **Task Formatting:** Outputs the decomposed tasks clearly to the terminal, mimicking the initial planning phase of tools like AutoGPT or BabyAGI.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
CLI_Goal_Decomposer/
├── CLI_Goal_Decomposer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── goal_decomposer.py
└── tests/
    └── test_goal_decomposer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Agent Planning Module.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for AI goal decomposer`.
  - **Commit 2:** Message: `Implement CLI argument parsing and OpenAI integration`.
  - **Commit 3:** Message: `Add strict JSON schema prompting for task decomposition`.

## 5. Security & Edge Cases
- **Prompt Injection:** Because user input is sent directly to the LLM, the system prompt strictly instructs the LLM to only output JSON arrays representing tasks, regardless of the input.
