# Autonomous Task Solver (CLI Goal Decomposer)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The CLI Goal Decomposer is the first step in building autonomous AI agents (similar to AutoGPT or BabyAGI). It takes a high-level user goal expressed in natural language and uses an LLM to decompose it into a structured, sequential list of actionable sub-tasks.

## Features
- **Goal Parsing:** Accepts broad, complex goals via the command line.
- **AI Task Decomposition:** Forces the LLM to output a strict JSON array of sequential steps required to complete the goal.
- **Agent Planning:** Outputs a clear plan that could theoretically be fed into an execution agent.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Provide a high-level goal to the decomposer:
```bash
python src/goal_decomposer.py --goal "Build a simple Python script to scrape a website and save the titles to a CSV."
```
