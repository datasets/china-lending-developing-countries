Net lending from China to developing countries peaked at $22 billion in 2018 and turned negative again in 2022: in 2025 borrowers repaid $8 billion more in principal than they received in new Chinese loans, and paid $6 billion in interest on top. How much low- and middle-income countries borrowed from China, and paid back, every year since 1970: new loans paid out, principal repaid, interest paid, net flows and debt outstanding, for about 120 countries (119 low- and middle-income countries, plus Guyana) and for regional and income groups, with the same figures for all creditors for comparison. From the World Bank's International Debt Statistics.

## What stands out

China's lending to developing countries boomed and then reversed. Net lending (new loans minus principal repaid) rose from almost nothing before 2005 to $22 billion in 2018, then fell, and turned negative again in 2022 (it was last negative, briefly, in 2002). In 2024 borrowers repaid $12 billion more principal to China than they received in new loans, and in 2025 $8 billion more, while paying another $6 billion in interest. Debt owed to China peaked at $189 billion in 2021 and was $165 billion in 2025.

## Data

- `by-country`: one row per borrowing country, creditor (China or all creditors) and year.
- `by-group`: the same for World Bank groups (low and middle income, low income, Sub-Saharan Africa, IDA countries and so on).

All amounts are in current US dollars.

## Coverage and method

The figures cover public and publicly guaranteed long-term external debt: loans to public sector borrowers and to private borrowers with a public guarantee, as reported by borrowing countries to the World Bank (some country figures are World Bank estimates). Lending to private borrowers without a government guarantee is not included, and some Chinese lending is known to go unreported, so these figures do not capture all Chinese lending; the effect on net flows is uncertain. Net flows exclude interest. IDS also publishes payments scheduled for future years; those projections are left out, so the data end in 2025.

Run `python3 scripts/build.py` to rebuild the CSVs from the API responses in `archive/`, or `python3 scripts/build.py --download` to fetch fresh ones. This is a frozen snapshot retrieved on 13 December 2026.

## Source and licence

[World Bank, International Debt Statistics](https://datacatalog.worldbank.org/search/dataset/0038015/International-Debt-Statistics), retrieved through the World Bank API. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) under the World Bank's open data terms. Compiled by DataHub.
