# Excel Prompt Templates

Copy-paste these into Claude inside Excel. Fill in `{{PLACEHOLDERS}}`.

---

## Data Insights

### General Summary
```
Analyze this dataset and give me a general summary. Include:
- Number of rows and columns
- Data types for each column
- Key statistics (min, max, average) for numeric columns
- Any obvious data quality issues
```

### Statistical Summary
```
For the column {{COLUMN_NAME}}, calculate:
- Mean, median, mode
- Standard deviation and variance
- 25th, 50th, 75th percentiles
- Count of nulls/blanks
```

### Filter Rows by Condition
```
Show me all rows where {{COLUMN}} {{CONDITION}}.
Example: Show me all rows where "Revenue" is greater than 100000 and "Region" is "North".
Return as a filtered table.
```

---

## Data Cleaning

### Handle Missing Values
```
Identify all columns with missing values. For each one, recommend the best
imputation strategy (mean, median, mode, forward-fill, or drop) and explain why.
Then apply the recommended strategy.
```

### Remove Duplicates
```
Find and remove duplicate rows based on columns: {{COL_1}}, {{COL_2}}.
Tell me how many duplicates were found before removing them.
```

### Standardize Formatting
```
Standardize the {{COLUMN_NAME}} column:
- Trim whitespace
- Convert to {{CASE}} case (upper / lower / title)
- Remove special characters: {{CHARS_TO_REMOVE}}
```

---

## Data Visualization

### Chart Recommendation
```
Based on this data, what type of chart would best visualize {{WHAT_YOU_WANT_TO_SHOW}}?
Create that chart with appropriate title, axis labels, and color scheme.
```

### Time Series
```
Create a line chart showing {{METRIC}} over time using the {{DATE_COLUMN}} column.
Add a trend line. Highlight the highest and lowest points.
```

### Comparison Chart
```
Create a bar chart comparing {{METRIC}} across {{CATEGORY_COLUMN}}.
Sort bars from highest to lowest. Add data labels.
```

---

## Sorting & Filtering

### Multi-Column Sort
```
Sort this data by {{COL_1}} {{ascending/descending}}, then by {{COL_2}} {{ascending/descending}}.
```

### Conditional Formatting
```
Apply conditional formatting to {{COLUMN}}:
- Red: values below {{LOW_THRESHOLD}}
- Yellow: values between {{LOW_THRESHOLD}} and {{HIGH_THRESHOLD}}
- Green: values above {{HIGH_THRESHOLD}}
```

### Top N
```
Show the top {{N}} rows by {{COLUMN_NAME}}, descending.
Include columns: {{COL_LIST}}.
```

---

## Financial Modeling

### DCF Model
```
Build a Discounted Cash Flow (DCF) model using this data.
Assumptions:
- Discount rate (WACC): {{WACC}}%
- Terminal growth rate: {{GROWTH_RATE}}%
- Forecast period: {{N}} years

Show: Free Cash Flows, Terminal Value, Enterprise Value, Equity Value.
```

### LBO Model
```
Build a Leveraged Buyout (LBO) model with these inputs:
- Entry EBITDA: {{ENTRY_EBITDA}}
- Entry multiple: {{ENTRY_MULTIPLE}}x
- Debt/Equity split: {{DEBT_PCT}}% / {{EQUITY_PCT}}%
- Exit multiple: {{EXIT_MULTIPLE}}x
- Hold period: {{YEARS}} years

Output: IRR, MOIC, exit equity value.
```

### Revenue Forecast
```
Forecast {{METRIC}} for the next {{N}} periods using:
- Method: {{linear trend / % growth / moving average}}
- Growth assumption: {{GROWTH_RATE}}% per period

Show actuals vs forecast in a table and chart.
```

### Scenario Analysis
```
Run a 3-scenario analysis (Base, Bull, Bear) on {{MODEL_NAME}}:
- Bull: {{BULL_ASSUMPTION}}
- Base: {{BASE_ASSUMPTION}}
- Bear: {{BEAR_ASSUMPTION}}

Output a summary table showing key outputs for each scenario.
```
