# CLI Goal Decomposer: AI Goal Decomposition

A small Python planning tool. Give it one high level goal on the command line and it asks a model to break the goal into a sequential JSON list of sub tasks, then prints a numbered execution plan.

Full write-up: https://muhammadrauf.com/ai-goal-decomposition-task-planner-python/

## Honest scope, read first

Failure behaviour is honest: missing model package, missing key, decode error, empty plan, and API error all print the reason and exit one, and a missing goal flag exits two. Plan shape is never validated after JSON parsing. A single JSON object or a list of plain strings crashes the printer with AttributeError. An empty object item prints as a mystery step, duplicate step numbers are accepted, and wrong field types print as given. A capital JSON fence or prose around the array fails decoding; only a lowercase json fence is stripped. Steps carry only a number and a sentence: no dependencies, tool names, inputs, outputs, or done criteria, so the plan is a reading list, not a schedule an executor can run. Empty goals are accepted, goal text travels verbatim inside the prompt, the plan is printed but never saved, temperature is unset, the 300 token cap can truncate long plans, the model name is hardcoded and dated, and the dependency is unpinned. The single test only checks that the decompose function exists. Live model behaviour was not verified in the 2026-12-27 check; fake model replies forced the failure cases.

## Features

- Goal ingestion from the command line
- Planning prompt demanding a JSON array of step objects
- Lowercase json fence stripping before parsing
- Numbered plan printing with honest failure exit codes

## Installation

```bash
git clone https://github.com/muhammadrauf786/CLI-Goal-Decomposer.git
cd CLI-Goal-Decomposer
pip install -r requirements.txt
python src/goal_decomposer.py --goal "Build a simple Python script to scrape a website and save the titles to a CSV."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists. Probes on 2026-12-27 verified: missing package and empty goal exit one, missing flag exits two, valid and lowercase fenced JSON parse, capital fence and prose fail decoding, single object and string list crash the printer, empty item and duplicate steps accepted, empty content, empty choices, and API error exit one.

## Limitations

- Plan shape never validated, printer crashes on object or string list
- No dependencies, tools, inputs, or done criteria per step
- Empty goal accepted, goal text is prompt injection surface
- Plan printed, never saved for an executor
- Hardcoded dated model, unpinned dependency, one import test

## Contributing

See CONTRIBUTING.md. Shape validation and plan saving come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
