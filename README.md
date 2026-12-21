# LifeAdmin AI

End-to-end Generative AI document intelligence: upload a lease or agreement PDF, ask questions, and get answers grounded in the document with page-level citations — or an honest "not in the document" when there is no evidence.

## What it does (v1)

- Parses text-based PDFs, preserving page numbers
- Chunks, embeds, and indexes documents for semantic retrieval
- Answers questions with evidence-backed citations (RAG)
- Extracts key clauses, dates, amounts, and obligations as structured
  data with supporting quotes
- Calls deterministic Python tools for date and financial calculations
- Abstains when the document doesn't contain the answer

## Status

Under active development. Built incrementally, ticket by ticket, with
tests and evaluation at each step.

## Roadmap

- v2: Personal finance intelligence (statements, receipts, spending)
- v3: Unified personal administration (obligations, deadlines)
- v4: Agentic AI (LangGraph, human-in-the-loop)
- v5: Connected assistant (MCP integrations)