import json
import pytest
from pathlib import Path
CASES=json.loads((Path(__file__).resolve().parents[1]/"test_data"/"golden_cases.json").read_text(encoding="utf-8"))
@pytest.mark.regression
def test_golden_scenarios(agent):
    for case in CASES:
        r=agent.run(case["query"])
        for expected in case["must_contain"]:
            assert expected.lower() in r.answer.lower(), f"{case['id']} missing {expected!r}: {r.answer!r}"
