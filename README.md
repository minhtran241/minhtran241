<a href="https://minhtran241.github.io">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/banner-narrow.svg">
    <img src="assets/banner.svg" alt="I study whether machine learning holds up outside the benchmark." width="100%">
  </picture>
</a>

I work on coding agents: what they may run, how they share work, when they are stuck, and how to measure them fairly. My papers range from model compression to computer vision and edge computing, and I am open to other problems in machine learning.

[Website](https://minhtran241.github.io) · [Google Scholar](https://scholar.google.com/citations?user=EiLVS6UAAAAJ) · [LinkedIn](https://www.linkedin.com/in/tranmiq) · [ORCID](https://orcid.org/0009-0008-9607-0834)

## Does it hold up?

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/coral-dark.svg">
    <img align="right" src="assets/coral.svg" width="152" hspace="8" alt="">
  </picture>
  <b>A coral classifier, on videos it has never seen?</b><br>
  Better than before. <b>91.0%</b> on 27 species, up from 82.1% for our earlier model, by training only a 23M-parameter head on two frozen encoders.<br>
  <sub>IEEE OCEANS 2026 · <a href="https://github.com/imtiendat0311/coral-dinov3">Code</a></sub>
  <br clear="right">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/compression-dark.svg">
    <img align="right" src="assets/compression.svg" width="152" hspace="8" alt="">
  </picture>
  <b>A small document model, without a pretrained start?</b><br>
  No. F1 drops from <b>0.95 to 0.33</b>, even with a teacher. With that start, INT8 cuts memory by 43.6% and keeps 99.9% of F1.<br>
  <sub>ACM MLCI 2026 · <a href="https://doi.org/10.1145/3815970.3815979">Paper</a></sub>
  <br clear="right">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/allocation-dark.svg">
    <img align="right" src="assets/allocation.svg" width="152" hspace="8" alt="">
  </picture>
  <b>Smarter data placement, on real devices?</b><br>
  Yes. It cuts total latency by <b>13–20%</b> on a Raspberry Pi testbed, and by about 20% in larger simulations.<br>
  <sub>IEEE SoutheastCon 2026 · <a href="https://doi.org/10.1109/SoutheastCon63549.2026.11476452">Paper</a> · <a href="https://github.com/minhtran241/edge-data-placement">Code</a></sub>
  <br clear="right">
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/prototype-dark.svg">
    <img align="right" src="assets/prototype.svg" width="152" hspace="8" alt="">
  </picture>
  <b>AI workloads, split across three small servers?</b><br>
  Yes. OCR, sequence alignment and sentiment analysis finish in <b>33–35%</b> of the time one server needs.<br>
  <sub>IEEE AIIoT 2025 · <a href="https://doi.org/10.1109/AIIoT65859.2025.11105362">Paper</a> · <a href="https://github.com/minhtran241/edge-computing-models">Code</a></sub>
  <br clear="right">
</p>

## At work

Most of my code is in private repositories. This is what it does.

- **Command safety.** Which shell commands an agent may run without asking. Clear cases need no model call, and it fails closed.
- **Loop guard.** Failures are grouped by error signature, so changing the input can't hide a loop.
- **Subagents.** A child never gets more permission than its parent, and reports back data, not instructions.
- **Agent evaluation.** Five harnesses on SWE-bench Verified, one model, exact McNemar tests.
- **RAG ingestion.** A parser for each PDF page, and separate reviewers who check it against the page image.
