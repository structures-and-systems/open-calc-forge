import json
import subprocess
import sys
from pathlib import Path

import pytest

CALCULATOR = Path(__file__).parent.parent / "calculator.py"


def run(input_data: dict) -> tuple[dict, int]:
    result = subprocess.run(
        [sys.executable, str(CALCULATOR)],
        input=json.dumps(input_data),
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout), result.returncode


# --- UDL ---

def test_udl_symmetric():
    output, code = run({"span": 6.0, "loads": [{"type": "udl", "w": 10.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(30.0)
    assert output["results"]["right_reaction"] == pytest.approx(30.0)


def test_udl_zero():
    output, code = run({"span": 5.0, "loads": [{"type": "udl", "w": 0.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(0.0)


# --- Point load ---

def test_point_load_centre():
    output, code = run(
        {"span": 6.0, "loads": [{"type": "point_load", "P": 12.0, "a": 3.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(6.0)
    assert output["results"]["right_reaction"] == pytest.approx(6.0)


def test_point_load_at_left_support():
    output, code = run(
        {"span": 6.0, "loads": [{"type": "point_load", "P": 10.0, "a": 0.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(10.0)
    assert output["results"]["right_reaction"] == pytest.approx(0.0)


def test_point_load_offset():
    # P=12, a=2, span=6 → R_left=12*(6-2)/6=8, R_right=12*2/6=4
    output, code = run(
        {"span": 6.0, "loads": [{"type": "point_load", "P": 12.0, "a": 2.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(8.0)
    assert output["results"]["right_reaction"] == pytest.approx(4.0)


# --- Partial UDL ---

def test_partial_udl_full_span():
    # Equivalent to UDL
    output, code = run({"span": 6.0, "loads": [
                       {"type": "partial_udl", "w": 10.0, "a": 0.0, "b": 6.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(30.0)
    assert output["results"]["right_reaction"] == pytest.approx(30.0)


def test_partial_udl_half_span():
    # w=10, a=0, b=3, span=6 → total=30, centroid=1.5 → R_right=30*1.5/6=7.5, R_left=22.5
    output, code = run({"span": 6.0, "loads": [
                       {"type": "partial_udl", "w": 10.0, "a": 0.0, "b": 3.0}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(22.5)
    assert output["results"]["right_reaction"] == pytest.approx(7.5)


# --- Triangular ---

def test_triangular_left_to_right():
    # span=6, w_max=12 → total=36, centroid=4 from left → R_right=36*4/6=24, R_left=12
    output, code = run({"span": 6.0, "loads": [
                       {"type": "triangular", "w_max": 12.0, "direction": "left-to-right"}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(12.0)
    assert output["results"]["right_reaction"] == pytest.approx(24.0)


def test_triangular_right_to_left():
    # span=6, w_max=12 → total=36, centroid=2 from left → R_right=36*2/6=12, R_left=24
    output, code = run({"span": 6.0, "loads": [
                       {"type": "triangular", "w_max": 12.0, "direction": "right-to-left"}]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(24.0)
    assert output["results"]["right_reaction"] == pytest.approx(12.0)


# --- Superposition ---

def test_superposition_udl_and_point_load():
    # UDL: R=30 each; point load P=12 at centre: R=6 each → total: 36 each
    output, code = run({"span": 6.0, "loads": [
        {"type": "udl", "w": 10.0},
        {"type": "point_load", "P": 12.0, "a": 3.0},
    ]})
    assert code == 0
    assert output["results"]["left_reaction"] == pytest.approx(36.0)
    assert output["results"]["right_reaction"] == pytest.approx(36.0)


# --- Error cases ---

def test_invalid_span():
    output, code = run({"span": 0.0, "loads": [{"type": "udl", "w": 10.0}]})
    assert code == 1
    assert output["status"] == "error"


def test_missing_loads():
    output, code = run({"span": 6.0})
    assert code == 1
    assert output["status"] == "error"


def test_unknown_load_type():
    output, code = run({"span": 6.0, "loads": [{"type": "wind", "w": 5.0}]})
    assert code == 1
    assert output["status"] == "error"
