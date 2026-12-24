# I study whether machine learning holds up outside the benchmark.

I work on coding agents: what they may run, how they share work, when they are stuck, and how to measure them fairly. My papers range from model compression to computer vision and edge computing, and I am open to other problems in machine learning.

[Website](https://minhtran241.github.io) · [Google Scholar](https://scholar.google.com/citations?user=EiLVS6UAAAAJ) · [LinkedIn](https://www.linkedin.com/in/tranmiq) · [ORCID](https://orcid.org/0009-0008-9607-0834)

## Does it hold up?

**A coral classifier, on videos it has never seen?**<br>
Better than before. **91.0%** on 27 species, up from 82.1% for our earlier model, by training only a 23M-parameter head on two frozen encoders.<br>
<sub>IEEE OCEANS 2026 · [Code](https://github.com/imtiendat0311/coral-dinov3)</sub>

**A small document model, without a pretrained start?**<br>
No. F1 drops from **0.95 to 0.33**, even with a teacher. With that start, INT8 cuts memory by 43.6% and keeps 99.9% of F1.<br>
<sub>ACM MLCI 2026 · [Paper](https://doi.org/10.1145/3815970.3815979)</sub>

**Smarter data placement, on real devices?**<br>
Yes. It cuts total latency by **13–20%** on a Raspberry Pi testbed, and by about 20% in larger simulations.<br>
<sub>IEEE SoutheastCon 2026 · [Paper](https://doi.org/10.1109/SoutheastCon63549.2026.11476452) · [Code](https://github.com/minhtran241/edge-data-placement)</sub>

**AI workloads, split across three small servers?**<br>
Yes. OCR, sequence alignment and sentiment analysis finish in **33–35%** of the time one server needs.<br>
<sub>IEEE AIIoT 2025 · [Paper](https://doi.org/10.1109/AIIoT65859.2025.11105362) · [Code](https://github.com/minhtran241/edge-computing-models)</sub>

## At work

Most of my code is in private repositories. This is what it does.

- **Command safety.** Which shell commands an agent may run without asking. Clear cases need no model call, and it fails closed.
- **Loop guard.** Failures are grouped by error signature, so changing the input can't hide a loop.
- **Subagents.** A child never gets more permission than its parent, and reports back data, not instructions.
- **Agent evaluation.** Five harnesses on SWE-bench Verified, one model, exact McNemar tests.
- **RAG ingestion.** A parser for each PDF page, and separate reviewers who check it against the page image.
