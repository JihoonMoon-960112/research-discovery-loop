# research-discovery-loop 🔬

**An idea-to-experiment academic research agent for Claude Code.**

Give it a one-line research objective. It runs the full discovery loop a researcher would — read the literature, find the real gap, form falsifiable hypotheses, have the field's top-cited experts critique them, design the fastest validation experiment with precise readouts, write the statistics and publication figures, and produce a **reference-verified** report and a summary deck.

It is **field-agnostic** (immunology, neuroscience, RNA synthetic biology, …) and built on one principle:

> **The agent that *generates* and the agent that *evaluates* must be physically separate.**
> A single model grades its own work too kindly. We measured the value of separating them by held-out retrodiction on 2026 papers: **+25–33 points** of concordance (generator-only 50–69% → generator+evaluator 83–94%).

---

## What it does (one objective → these artifacts)

```
objective ──▶ align gate (clarify intent, write handoff)
          ──▶ Team A · Discovery      literature recon + citation tracing → research-flow map, gaps, datasets
          ──▶ Team B · Hypothesis     competing hypotheses → field-luminary validation → adopted hypothesis
          ──▶ Team C · Experiment     fastest validation experiment + readout → reviewer-rigor → stats/figure code
          ──▶ Phase 4.5 convergence   miss → loop back to the source team (≤3 cycles)
          ──▶ Phase 5 finalize        2-stage review → revision patch → reference integrity gate → REPORT + deck
```

Outputs land in `_workspace/research_loop/` (literature map, gap analysis, hypotheses, luminary review, experiment plan, stats/figures, `REPORT_final.md`, summary `.pptx`).

## Design principles (and why)

| Principle | Why | Where |
|-----------|-----|-------|
| **Specialized multi-agent split** | one context can't both diverge (search) and converge (critique) | 6 role agents, 1 job each |
| **Generator ≠ Evaluator** | LLMs over-rate their own output; separation is the strongest quality lever | hypothesis-architect ↔ domain-luminary + reviewer-rigor + figure-critic |
| **Convergence loop-back** | research is non-linear; downstream defects break upstream assumptions | Phase 4.5, ≤3 cycles |
| **Verification gates** | hallucinated citations & confirmation bias are fatal in research | reference auto-verify (existence·metadata·retraction), rigor gate, 2-stage review |
| **Field generalization** | a real research agent can't be hard-coded to one field | domain-luminary identifies the field's top-cited experts dynamically |
| **Fable5 thinking discipline** | force completion/verification/grounding as *procedure* | align→forge→verification-grounding |

## Install

Requires [Claude Code](https://claude.com/claude-code).

```bash
# as a plugin marketplace
claude plugin marketplace add <your-github-user>/research-discovery-loop
claude plugin install research-discovery-loop@research-discovery-loop
```

Or drop `agents/` and `skills/` into your project's `.claude/` directory.

**Optional deps** (only when you reach those stages): `python-pptx` (report deck fallback), `matplotlib`/`numpy`/`scipy`/`statsmodels` (stats), R + `tidyplots`/`ggpubr`/`ggsci` (figures), `pptxgenjs` (Claude-designed deck). Literature & verification use free public REST APIs (Europe PMC, Semantic Scholar, OpenAlex, arXiv, bioRxiv) — no API keys.

## Use

In Claude Code, just state an objective:

```
연구 시작: <your hypothesis or objective>
# or
research loop: design a study testing whether <X> causes <Y> via <mechanism>
```

The `research-discovery-loop` skill orchestrates the teams. For a single step, call a skill directly — `literature-recon` (citation tracing), `experiment-design` (readout + power), `figure-forge` (critic-refined figures).

## What's inside

- **Agents** (`agents/`): literature-scout, gap-hunter, hypothesis-architect, domain-luminary, experiment-designer, figure-critic + research-advisor, reviewer-rigor, bioinformatics-analyst. A splicing **domain pack** (expert-burge/ule/blencowe/valcarcel, editor-nat-biotech/methods) shows how `domain-luminary` delegates to a field's named experts — replace or add packs for your field.
- **Skills** (`skills/`): `research-discovery-loop` (orchestrator), `literature-recon`, `experiment-design`, `figure-forge`, each with `references/` and bundled `scripts/` (citation tracer, reference verifier, deck builder).

## Honest limitations

- **In silico only** — designs and validates *experiments*; it does not run wet-lab work.
- **External validity** measured by retrodiction at **N=11, single domain** — a structural signal, not a precision benchmark. One memorization case flagged.
- Literature recall is bounded by free APIs / full-text access; missing a key paper can produce a false gap.
- Model tiering: judgment agents run on Opus, retrieval/codegen on Sonnet.

## Evidence

Held-out 2026-paper retrodiction (`examples/` for the worked RNA-aptamer run): the generator alone over-commits and rejects correct approaches; the independent evaluator restores them, matching the actual papers — **+25–33 points across two independent sets.** The same evaluation surfaced and fixed a systematic generator bias (under-weighting ligand/chemistry-side approaches).

## License

MIT — see [LICENSE](LICENSE).
