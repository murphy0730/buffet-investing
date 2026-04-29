# Source Guide

Use the smallest source set needed for the decision. Start with `catalog.md` to locate files, then read only the relevant concept, company, person, or annual-letter documents.

## Source Layout

- `references/source/partnership/`: Buffett Partnership letters, 1956-1970. Best for early Graham-style value investing, workouts, control investments, market-cycle discipline, and safety margin.
- `references/source/berkshire/`: Berkshire shareholder letters, 1965-2024. Best for capital allocation, insurance float, business quality, management, buybacks, intrinsic value, and long-term owner communication.
- `references/source/concepts/`: 49 distilled investing concepts. Start here for questions about moat, intrinsic value, margin of safety, circle of competence, management quality, leverage, inflation, buybacks, dividends, and capital allocation.
- `references/source/companies/`: 61 company case studies. Use these to compare a target company with Buffett's successes and mistakes.
- `references/source/people/`: Key people, including Graham, Munger, Abel, Ajit Jain, and B Mrs. Use when management style, partner selection, or succession matters.
- `references/source/special/`: Special letters. Use for Berkshire's enduring principles, Munger's lens, and recent reflections.
- `references/source/index-pages/`: Human-oriented index pages. Use when unsure where to start.

## Search Tactics

Run:

```bash
python3 scripts/search_sources.py 护城河 定价权
python3 scripts/search_sources.py 苹果 消费品牌
python3 scripts/search_sources.py 德克斯特 错误
python3 scripts/search_sources.py 回购 内在价值
```

Prefer primary letters for high-stakes claims. Concept and company files are useful summaries, but a final investment view should cite the underlying letter years when the source provides them.
