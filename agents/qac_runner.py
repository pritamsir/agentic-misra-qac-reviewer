import subprocess

def run_qac(source_file: str, qac_bin: str, config: str) -> str:
    result = subprocess.run(
        [qac_bin, "-config", config, source_file],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return result.stdout

def parse_qac_output(raw_output: str):
    violations = []
    for line in raw_output.splitlines():
        if "MISRA" in line:
            violations.append({
                "rule": line.split()[0],
                "message": line.strip()
            })
    return violations
