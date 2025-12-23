from agents.qac_runner import run_qac, parse_qac_output
from agents.misra_explainer_agent import explain_misra_violations

def run_agentic_review(source_file, qac_bin, config):
    raw = run_qac(source_file, qac_bin, config)
    violations = parse_qac_output(raw)

    if not violations:
        return "No MISRA violations detected."

    return explain_misra_violations(violations)
