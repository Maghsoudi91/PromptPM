"""PromptPM: Privacy-preserving prompt construction for process mining modules."""

import json
from typing import Any, Dict


class PromptBuilder:
    """Constructs baseline and optimized zero-shot prompts from aggregated module outputs."""

    def build_baseline_prompt(
        self,
        role: str,
        task: str,
        process: str,
        organization: str,
        sector: str,
        kpis: str,
        objective: str,
        considerations: str,
        deliverables: str,
        analysis_guidelines: str,
        additional_instructions: str,
        module_data: Dict[str, Any],
    ) -> str:
        """Build a 12-slot baseline zero-shot prompt."""
        serialized_data = json.dumps(module_data, indent=2)
        return (
            f"[Role]: {role}\n"
            f"[Task]: {task}\n"
            f"[Process]: {process}\n"
            f"[Organization]: {organization}\n"
            f"[Sector]: {sector}\n"
            f"[KPIs]: {kpis}\n"
            f"[Objective]: {objective}\n"
            f"[Considerations]: {considerations}\n"
            f"[Deliverables]: {deliverables}\n"
            f"[Analysis Guidelines]: {analysis_guidelines}\n"
            f"[Additional Instructions]: {additional_instructions}\n"
            f"[Module data]:\n{serialized_data}"
        )

    def build_optimized_prompt(
        self,
        role: str,
        task: str,
        process: str,
        organization: str,
        analysis_focus: str,
        deep_dive: str,
        recommendations: str,
        additional_considerations: str,
        module_data: Dict[str, Any],
    ) -> str:
        """Build a 9-slot task-specific optimized zero-shot prompt."""
        serialized_data = json.dumps(module_data, indent=2)
        return (
            f"[Role]: {role}\n"
            f"[Task]: {task}\n"
            f"[Process]: {process}\n"
            f"[Organization]: {organization}\n"
            f"[Analysis Focus]: {analysis_focus}\n"
            f"[Deep Dive]: {deep_dive}\n"
            f"[Recommendations]: {recommendations}\n"
            f"[Additional Considerations]: {additional_considerations}\n"
            f"[Module data]:\n{serialized_data}"
        )
