# PromptPM: Privacy-Preserving Task-Specific Prompting for Process Mining

PromptPM is a modular Python toolkit that connects process mining platforms (such as BehfaLab, Celonis, or Apromore) to Large Language Models (ChatGPT) without exposing raw event logs. It abstracts outputs from five core analytical modules into structured zero-shot prompt templates and includes a reproducible inter-rater reliability (Fleiss' kappa) evaluation script.

## Architecture

1. **ETL & Data Warehousing**: Extracts raw logs into standard event log schemas (`case_id`, `activity`, `timestamp`, `resource`).
2. **Process Mining Engine**: Computes indicators across five modules:
   - Dashboard
   - Process Discovery
   - Performance Mining
   - Conformance Checking
   - Organizational Mining
3. **Local Module Output Store**: Persists aggregated module outputs locally; raw event logs never leave this boundary.
4. **Prompt Construction Layer**: Formats stored module outputs into baseline or optimized zero-shot prompts (`prompt_builder.py`).
5. **Secure Conversational AI Interface**: Sends only structured prompts to the LLM API.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### 1. Build a Task-Specific Prompt

```python
from prompt_builder import PromptBuilder

builder = PromptBuilder()
prompt = builder.build_optimized_prompt(
    role="Senior Process Mining Analyst",
    task="Identify bottlenecks and recommend cycle-time reductions",
    process="Issuance Of Municipal License",
    organization="City Municipality",
    analysis_focus="Rework loops and waiting time between approval steps",
    deep_dive="Compare median vs. 90th percentile throughput times",
    recommendations="Provide 3 actionable workflow changes",
    additional_considerations="Account for regulatory review constraints",
    module_data={"module": "Performance Mining", "avg_cycle_time_days": 14.2, "rework_rate": 0.18}
)
print(prompt)
```

### 2. Compute Inter-Rater Reliability (Fleiss' Kappa)

```bash
python evaluate_fleiss_kappa.py --input sample_data/rating_matrix_sample.csv
```

## Citation

If you use PromptPM in your research, please cite the accompanying *SoftwareX* paper (see `CITATION.cff`).

## License

MIT License. See `LICENSE` for details.
