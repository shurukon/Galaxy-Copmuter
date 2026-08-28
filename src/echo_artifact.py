"""Test fixture for the Galaxy Echo provider's CSV-read scenario.

providers.echo.py simulates a Code Agent emitting file.write + file.read
calls whose target path is "src/echo_artifact.py". tests/test_integration.py
asserts the orchestrator creates this file as a real artifact at runtime.
Do not delete.
"""
import csv

def read_csv_rows(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))
