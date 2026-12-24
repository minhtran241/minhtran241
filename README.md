# I build AI agents, and the checks that keep them safe to use.

[Website](https://minhtran241.github.io) · [LinkedIn](https://www.linkedin.com/in/tranmiq) · [Google Scholar](https://scholar.google.com/citations?user=EiLVS6UAAAAJ)

## What I have built

Most of the code is in private repositories, so here is how each part works.

**Coding agents**

- **Command safety.** I lead this on [Vita Code](https://suite.vita.day/code), a coding agent for the terminal and VS Code. It decides which Bash and PowerShell commands may run without asking. The syntax tree settles clear cases with no model call. Models judge only what is left, and anything still unclear is not run automatically.
- **Subagents.** Agents work in parallel and message each other. A child never gets more permission than its parent, and every write rechecks the file under a lock, so two agents can't silently overwrite each other.
- **Loop guard.** Adapted from [TokenEconomizer](https://arxiv.org/abs/2610.22732). It groups failures by error signature, so changing the input can't hide a loop. A model is called only when failures repeat.

**Retrieval and tools**

- **RAG ingestion.** Turns PDF, Office, HTML and scanned files into Markdown. A vision model picks a parser for each PDF page, then separate reviewers check tables, missing text and layout against the page image.
- **Code sandbox.** An MCP server that runs agent-written code in short-lived KVM microVMs.
- **Agent memory.** Long-term memory on Qdrant that only adds and links facts, so a contradiction shows up instead of being overwritten.

**LLM products**

- **[MindMeter AI](https://mindmeter.ai).** Spoken exams run by an agent that asks, transcribes and scores against the instructor's rubric. I built the agent and the FastAPI backend.
- **[Eli Review](https://elireview.com) summaries.** A Flask service that takes jobs from AWS SQS and turns peer reviews into a summary or a list of themes.

## Code you can read

- **[edge-computing-models](https://github.com/minhtran241/edge-computing-models).** An IoT, edge and cloud pipeline over WebSockets on Raspberry Pis. It runs the same jobs on one server or split across several, and times both.
- **[edge-data-placement](https://github.com/minhtran241/edge-data-placement).** Decides which edge server should hold each file. The same algorithm runs on simulated bandwidth or on read times measured on real devices.
- **[minhtran241.github.io](https://github.com/minhtran241/minhtran241.github.io).** My website. Its dot grid is a small wave simulation, with tests for the physics.
