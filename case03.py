import subprocess


def ping_host(host: str) -> str:
    result = subprocess.run(
        f"ping -c 1 {host}",
        shell=True,
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result.stdout
