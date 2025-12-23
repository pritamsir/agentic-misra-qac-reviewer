from agents.orchestrator import run_agentic_review

if __name__ == "__main__":
    result = run_agentic_review(
        source_file="example.c",
        qac_bin="/opt/prqa/qac/bin/qacli",
        config="misra_c_2012"
    )

    print("\n=== Agentic MISRA Review ===\n")
    print(result)
