# Financial Model — Project Starter

Templates and prompts for building Wall Street-level financial models with Claude in Excel.

## Models Included

| Model | File | Module |
|-------|------|--------|
| DCF (Discounted Cash Flow) | `dcf-template.xlsx` | Module 4 |
| LBO (Leveraged Buyout) | `lbo-template.xlsx` | Module 4 |
| Three-Statement Model | `three-statement.xlsx` | Module 4 |

## Quick Prompts

### Build a DCF from scratch
```
Build a 5-year DCF model for a company with:
- Year 1 Revenue: $10M, growing at 20% per year
- EBITDA margin: 25%
- CapEx: 5% of revenue
- WACC: 10%
- Terminal growth rate: 3%

Show FCF projections, terminal value, and implied enterprise value.
```

### Sensitivity Table
```
Create a sensitivity table showing Enterprise Value at different combinations of:
- WACC: 8%, 9%, 10%, 11%, 12%
- Terminal growth rate: 2%, 2.5%, 3%, 3.5%, 4%
```

### Sanity Check
```
Review this financial model for errors. Check:
- Do formulas reference the correct cells?
- Are growth rates and margins reasonable?
- Does the balance sheet balance?
- Are there any circular references?
```

## Module Reference

**Module 4: Claude in Excel**
- Build Advanced Wall Street-level Financial Models with Claude Cowork
- Perform Discounted Cash Flow modelling
- Leveraged Buyout Modeling using Claude
