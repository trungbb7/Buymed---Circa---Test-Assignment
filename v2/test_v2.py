import json
import subprocess
import sys
from pathlib import Path
import pytest

BASE_DIR = Path(__file__).parent
PROGRAM = BASE_DIR / "v2.py"


def get_test_cases():
    inputs = json.loads((BASE_DIR / "test_cases_v2.json").read_text(encoding="utf-8"))
    outputs = json.loads(
        (BASE_DIR / "expected_output_v2.json").read_text(encoding="utf-8")
    )
    expected_map = {item["id"]: item for item in outputs}

    cases = []
    for item in inputs:
        tc_id = item["id"]
        cases.append(pytest.param(item, expected_map[tc_id], id=tc_id))
    return cases


@pytest.mark.parametrize("input_item, expected_item", get_test_cases())
def test_each_case(input_item, expected_item, tmp_path):
    temp_input = tmp_path / f"{input_item['id']}.json"
    temp_input.write_text(json.dumps([input_item]), encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(PROGRAM), str(temp_input)],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, f"Lỗi thực thi CLI:\n{result.stderr}"

    actual_list = json.loads(result.stdout)
    actual_item = actual_list[0]

    assert actual_item == expected_item, (
        f"\nSai kết quả tại {input_item['id']}:"
        f"\n  Input   : {input_item}"
        f"\n  Expected: {expected_item}"
        f"\n  Actual  : {actual_item}"
    )
