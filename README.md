# TaskFlow Lite

TaskFlow Lite is a small personal project that explores how to break down everyday tasks into simple, repeatable flows.

The goal is not to build a heavy workflow engine, but a lightweight library that makes it easy to:

- Define tasks with inputs and outputs
- Connect tasks into linear or branching flows
- Run flows step by step or all at once
- Inspect what happened after a run

This project is intentionally minimal and focused on learning and experimentation.

## Features (planned)

- Simple `Task` abstraction with sync callables
- `Flow` composition with named steps
- In-memory run history
- Basic CLI to run a flow definition
- Examples for different use cases

## Status

Work in progress and changing frequently. Expect rough edges and incomplete pieces. The code is intentionally small enough to read in one sitting.

## Getting Started

For now there is no packaging or installation story. You can clone the repository and run Python files directly.

Once the package is on your `PYTHONPATH`, you can run a small demo flow:

```bash
python -m taskflow_lite.cli --name "TaskFlow Lite"
```

The CLI will print the outputs of each step in the demo flow.
