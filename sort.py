import math

TOO_HEAVY = 20
MAX_DIMENSION = 150
MAX_VOLUME = 1_000_000


def _is_valid_input(*values: float) -> bool:
    return all(isinstance(v, (int, float)) and v >= 0 for v in values)


def _is_heavy(mass: float) -> bool:
    return mass >= TOO_HEAVY


def _is_bulky(dimensions: list[float | int]) -> bool:
    return any(d >= MAX_DIMENSION for d in dimensions) \
        or math.prod(dimensions) >= MAX_VOLUME


def sort(width: float|int, height: float|int, length: float|int, mass: float|int) -> str:
    """Dispatch a package to the correct stack based on its dimensions and mass.

    Args:
        width: Package width in centimeters.
        height: Package height in centimeters.
        length: Package length in centimeters.
        mass: Package mass in kilograms.

    Returns:
        "STANDARD", "SPECIAL", or "REJECTED".
    """
    if not _is_valid_input(width, height, length, mass):
        return "REJECTED"

    is_heavy, is_bulky = _is_heavy(mass), _is_bulky([width, height, length])

    if is_bulky and is_heavy:
        return "REJECTED"
    if is_bulky or is_heavy:
        return "SPECIAL"
    return "STANDARD"