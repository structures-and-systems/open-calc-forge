from typing import Callable
import json
import sys


def _reaction_udl(span: float, w: float) -> tuple[float, float]:
    total = w * span
    r = total / 2.0
    return r, r


def _reaction_point_load(span: float, P: float, a: float) -> tuple[float, float]:
    if a < 0 or a > span:
        raise ValueError("point_load 'a' must be within [0, span]")
    b = span - a
    return (P * b / span), (P * a / span)


def _reaction_partial_udl(span: float, w: float, a: float, b: float) -> tuple[float, float]:
    if a < 0 or b > span or a >= b:
        raise ValueError("partial_udl requires 0 <= a < b <= span")
    length = b - a
    total = w * length
    centroid = a + length / 2.0
    r_right = total * centroid / span
    r_left = total - r_right
    return r_left, r_right


def _reaction_triangular(span: float, w_max: float, direction: str) -> tuple[float, float]:
    total = 0.5 * w_max * span
    if direction == "left-to-right":
        # centroid at 2/3 from left
        r_right = total * (2 * span / 3) / span
        r_left = total - r_right
    elif direction == "right-to-left":
        # centroid at 1/3 from left
        r_right = total * (span / 3) / span
        r_left = total - r_right
    else:
        raise ValueError(
            f"triangular 'direction' must be 'left-to-right' or 'right-to-left'")
    return r_left, r_right


_LOAD_HANDLERS: dict[str, Callable[..., tuple[float, float]]] = {
    "udl": lambda span, load: _reaction_udl(span, load["w"]),
    "point_load": lambda span, load: _reaction_point_load(span, load["P"], load["a"]),
    "partial_udl": lambda span, load: _reaction_partial_udl(span, load["w"], load["a"], load["b"]),
    "triangular": lambda span, load: _reaction_triangular(span, load["w_max"], load["direction"]),
}


def support_reactions(span: float, loads: list) -> dict:
    if span <= 0:
        raise ValueError("span must be greater than 0")
    if not loads:
        raise ValueError("loads must not be empty")

    left = 0.0
    right = 0.0

    for load in loads:
        load_type = load.get("type")
        handler = _LOAD_HANDLERS.get(load_type)
        if handler is None:
            raise ValueError(f"unknown load type: '{load_type}'")
        l, r = handler(span, load)
        left += l
        right += r

    return {"left_reaction": left, "right_reaction": right}


def main():
    try:
        if len(sys.argv) > 1:
            with open(sys.argv[1]) as f:
                data = json.load(f)
        else:
            data = json.load(sys.stdin)

        results = support_reactions(
            span=data["span"],
            loads=data["loads"],
        )
        print(json.dumps({"status": "success", "results": results}))
        sys.exit(0)

    except (KeyError, TypeError, ValueError) as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        sys.exit(1)

    except json.JSONDecodeError as e:
        print(json.dumps({"status": "error", "message": f"invalid JSON: {e}"}))
        sys.exit(2)


if __name__ == "__main__":
    main()
