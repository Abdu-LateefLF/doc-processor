# Document Processor

A small LangGraph project that processes sample documents through a simple workflow.

![Workflow visualization](images/graph-visualization.jpeg)

## What it does

The app analyzes a document, extracts basic metadata and keywords, classifies it as a resume, invoice, or unknown, and then generates a simple processing result.

## Install

From the project root, install the package and dependencies:

```bash
pip install .
```

## Run

Start the demo with:

```bash
python -m doc_processor.main
```

This prints the workflow graph and runs the sample documents through the pipeline.

## Project structure

- src/doc_processor/graph.py: defines the LangGraph workflow
- src/doc_processor/nodes.py: implements the processing steps
- src/doc_processor/state.py: typed state for the graph
- src/doc_processor/main.py: entry point for the demo
