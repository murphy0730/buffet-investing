# Buffett Investing Skill

`buffett-investing` is a Codex skill for analyzing investment decisions with Buffett-style discipline. It packages a Chinese Buffett/Berkshire knowledge base, a compact decision workflow, source indexes, and a local search script so future agents can reason from Buffett's shareholder letters, partnership letters, concepts, company cases, and related materials without loading the full corpus into context at once.

This skill is intended for investment analysis and decision support. It is not financial advice, and live investment decisions still require current market data, filings, news, prices, and independent judgment.

## What Is Included

- `buffett-investing/SKILL.md`: the skill entry point and required analysis workflow.
- `buffett-investing/references/source/`: 220 bundled Markdown source files, including Berkshire shareholder letters, Buffett Partnership letters, concept pages, company cases, people profiles, and special letters.
- `buffett-investing/references/catalog.md`: generated catalog of all bundled source files.
- `buffett-investing/references/source-guide.md`: guide for choosing the smallest relevant source set.
- `buffett-investing/references/decision-checklist.md`: Buffett-style investment checklist.
- `buffett-investing/scripts/search_sources.py`: dependency-free source search helper.
- `buffett-investing/agents/openai.yaml`: UI metadata for Codex skill discovery.

## Installation

Clone this repository, then copy the skill folder into your Codex personal skills directory:

```bash
git clone <repo-url>
cd buffet
mkdir -p ~/.agents/skills
cp -R buffett-investing ~/.agents/skills/
```

If `CODEX_HOME` is configured differently in your environment, install to that agent's skill directory instead.

You can verify the skill exists with:

```bash
ls ~/.agents/skills/buffett-investing
```

## Usage

Invoke the skill explicitly in Codex:

```text
Use $buffett-investing to analyze whether I should buy Apple at the current price.
```

Chinese prompts work naturally:

```text
使用 $buffett-investing，按巴菲特的思维分析我是否应该买入这家公司。
```

For live securities, provide or allow Codex to fetch current facts:

- ticker or company name
- current price and market cap
- recent financial statements or key metrics
- debt, cash flow, margins, and capital allocation history
- your time horizon, position size, and alternatives

The skill's expected output is a compact investment memo covering:

- verdict: buy, watch, avoid, sell/trim, or insufficient information
- circle of competence
- business quality and moat
- management and capital allocation
- intrinsic value range
- margin of safety
- permanent loss risks
- opportunity cost
- source notes

## Searching the Source Corpus

The bundled search script is useful when developing or debugging the skill:

```bash
cd buffett-investing
python3 scripts/search_sources.py 护城河 定价权
python3 scripts/search_sources.py 德克斯特 错误
python3 scripts/search_sources.py 回购 内在价值
```

The script searches `references/source/` and prints compact context with source paths.

## How This Skill Was Built

The core design principle is progressive disclosure: keep the always-loaded skill instructions small, and move large knowledge into references that are loaded only when relevant.

The skill has three layers:

- `description` in `SKILL.md`: tells Codex when the skill should trigger, using concrete phrases such as investment decisions, stocks, acquisitions, intrinsic value, margin of safety, moat, management quality, and capital allocation.
- `SKILL.md` body: defines the repeatable workflow. It tells Codex to clarify the decision, get current facts when needed, read the checklist, locate relevant Buffett sources, search the corpus, analyze through the checklist, and state uncertainty.
- `references/` and `scripts/`: hold heavy materials and deterministic tools. The 4.7MB source corpus stays outside the entry file, while `catalog.md`, `source-guide.md`, and `search_sources.py` make retrieval targeted.

This avoids the common mistake of making a skill by dumping all source material into one huge prompt. A good skill should teach the agent how to find and apply the right information, not force it to read everything every time.

## General Pattern for Creating Similar Skills

Use this structure when building other personal skills:

1. Define the repeated task the skill should improve.
2. Write a trigger-focused `description` in `SKILL.md`.
3. Put only the core workflow in `SKILL.md`.
4. Put large domain knowledge, indexes, schemas, or examples in `references/`.
5. Put repeated deterministic operations in `scripts/`.
6. Add `agents/openai.yaml` for UI metadata.
7. Validate the skill and run at least one representative task.

For knowledge-heavy skills, prefer this shape:

```text
my-skill/
  SKILL.md
  agents/openai.yaml
  references/
    catalog.md
    source-guide.md
    source/
      ...
  scripts/
    search_sources.py
```

## Validation

This skill was validated with:

```bash
PYTHONPATH=/tmp/codex_pyyaml python3 /path/to/skill-creator/scripts/quick_validate.py buffett-investing
python3 buffett-investing/scripts/search_sources.py 护城河 定价权 --limit 3
python3 buffett-investing/scripts/search_sources.py 德克斯特 错误 --limit 2
```

Expected result:

```text
Skill is valid!
```

## Source Notes

The bundled source corpus was extracted from the user's local `buffet-md.zip`, whose internal README attributes the material to `buffett-letters-eir.pages.dev`.
