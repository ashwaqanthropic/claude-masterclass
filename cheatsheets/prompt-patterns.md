# Prompt Patterns Cheatsheet

Quick-reference for reusable prompt structures. Copy, fill in `{{PLACEHOLDERS}}`, paste.

---

## Core Patterns

### Role + Task + Format
```
You are a {{ROLE}}. {{TASK}}. Return your answer as {{FORMAT}}.
```
Example:
```
You are a financial analyst. Summarize this earnings report. Return your answer as 5 bullet points, one sentence each.
```

### Chain of Thought
```
Think step by step. {{TASK}}. Show your reasoning before giving the final answer.
```

### Constraint Framing
```
{{TASK}}. Requirements: {{CONSTRAINT_1}}, {{CONSTRAINT_2}}. Do not {{ANTI_REQUIREMENT}}.
```

### Persona + Audience
```
Write as a {{PERSONA}} explaining {{TOPIC}} to {{AUDIENCE}}. Tone: {{TONE}}.
```

---

## Research & Analysis

### Deep Research
```
Research {{TOPIC}} thoroughly. Cover: (1) key facts, (2) main debates or nuances,
(3) recent developments, (4) actionable takeaways. Cite sources where possible.
```

### Document Synthesis
```
I'm attaching {{N}} documents. Synthesize the key themes across all of them.
Highlight agreements, contradictions, and gaps. Output a structured summary.
```

### PDF Data Extraction
```
Extract all {{DATA_TYPE}} from this document into a structured table with columns:
{{COL_1}}, {{COL_2}}, {{COL_3}}. If a value is missing, write N/A.
```

### Competitor Analysis
```
Analyze {{COMPANY}} vs {{COMPETITOR_1}} and {{COMPETITOR_2}} across:
pricing, features, target market, and positioning. Format as a comparison table.
```

---

## Writing & Content

### Content Brief → Draft
```
Write a {{FORMAT}} about {{TOPIC}} for {{AUDIENCE}}.
Tone: {{TONE}}. Length: {{LENGTH}}. Include: {{MUST_INCLUDE}}. Avoid: {{AVOID}}.
```

### Rewrite / Improve
```
Rewrite the following to be more {{QUALITY}} (clearer / more concise / more persuasive).
Keep the original meaning. Flag any sentences you changed significantly.

[PASTE TEXT]
```

### Summarize
```
Summarize the following in {{N}} sentences / bullet points. Focus on {{FOCUS_AREA}}.

[PASTE TEXT]
```

---

## Code Generation

### New Feature
```
In {{LANGUAGE}}, write a function that {{DESCRIPTION}}.
Inputs: {{INPUTS}}. Output: {{OUTPUT}}. Handle edge cases: {{EDGE_CASES}}.
Include a brief docstring and one usage example.
```

### Debug
```
The following {{LANGUAGE}} code throws {{ERROR}}. Explain why and fix it.
Do not change behavior beyond what is needed to fix the bug.

[PASTE CODE]
```

### Refactor
```
Refactor the following code to be more {{GOAL}} (readable / efficient / testable).
List what you changed and why. Do not change the public interface.

[PASTE CODE]
```

---

## Planning

### Project Plan
```
Create a step-by-step plan to {{GOAL}}. For each step include:
- What to do
- Tools or resources needed
- Estimated time
- Definition of done
```

### Learning Plan
```
I want to learn {{SKILL}} in {{TIMEFRAME}}. I already know {{PRIOR_KNOWLEDGE}}.
Create a week-by-week learning plan with specific resources and practice tasks.
```

---

## Tips

| Technique | When to use |
|-----------|-------------|
| Add "Think step by step" | Math, logic, multi-step tasks |
| Add "Be concise" | When responses are too long |
| Add "Ask me if anything is unclear" | Ambiguous or open-ended tasks |
| Add "Return only the code" | Code tasks where explanation isn't needed |
| Paste examples | When format matters — show don't tell |
