---
name: buffett-investing
description: Use when analyzing investment decisions, stocks, acquisitions, portfolio actions, business quality, intrinsic value, margin of safety, moat, management quality, capital allocation, or Buffett/Berkshire shareholder-letter reasoning.
---

# Buffett Investing

## Overview

Apply Buffett-style investment discipline using the bundled Chinese Berkshire, Buffett Partnership, concept, company, people, and special-letter knowledge base. This skill supports analysis; it does not replace current market data, filings, or professional financial advice.

## Required Workflow

1. Clarify the decision: buy, sell, hold, trim, compare, or reject. Identify the security/business, time horizon, position size, price, and known constraints.
2. Get current facts when needed. For live investments, use current price, market cap, filings, debt, cash flows, and material news; do not rely only on the bundled historical sources.
3. Read `references/decision-checklist.md` before forming a view.
4. Locate relevant Buffett sources with `references/catalog.md` and `references/source-guide.md`. Prefer concept files first, then company cases and primary letters.
5. Use `scripts/search_sources.py` for targeted evidence:

```bash
python3 scripts/search_sources.py 安全边际 内在价值
python3 scripts/search_sources.py 护城河 定价权
python3 scripts/search_sources.py 德克斯特 错误
```

6. Analyze through the checklist: circle of competence, business quality, moat durability, management/culture, intrinsic value range, margin of safety, opportunity cost, and kill criteria.
7. State the verdict with uncertainty. If intrinsic value cannot be estimated conservatively, say so and default to watch/avoid rather than forcing a recommendation.

## Evidence Rules

- Distinguish Buffett-derived principles from your own inference.
- Cite specific bundled source paths or letter years when using historical claims.
- Do not quote long passages; summarize and use short excerpts only when necessary.
- Use counterexamples, not just success stories. Common negative cases include Dexter Shoe, General Re, airlines, derivatives, excessive leverage, and commodity businesses without durable advantage.
- Treat "good company" and "good investment" separately. Price and margin of safety decide the latter.

## Output Shape

Return a compact investment memo:

- `Verdict`: buy, watch, avoid, sell/trim, or insufficient information.
- `Circle of Competence`: whether the business is understandable and stable enough.
- `Business Quality`: moat, economics, reinvestment runway, and fragility.
- `Management and Capital Allocation`: incentives, candor, leverage, buybacks/dividends/acquisitions.
- `Intrinsic Value`: conservative range or why it cannot be estimated.
- `Margin of Safety`: current price versus conservative value and required discount.
- `Permanent Loss Risks`: risks that can impair value, not just volatility.
- `Opportunity Cost`: comparison with cash, index exposure, and best alternatives.
- `Source Notes`: concept/company/letter files consulted.

## Bundled Sources

- `references/source/` contains the original extracted markdown knowledge base.
- `references/catalog.md` lists all documents and paths.
- `references/source-guide.md` explains which source class to read.
- `references/decision-checklist.md` is the operating checklist.
- `scripts/search_sources.py` searches the source corpus without external dependencies.
