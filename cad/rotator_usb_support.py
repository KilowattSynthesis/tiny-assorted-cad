from dataclasses import dataclass
from pathlib import Path

import build123d as bd
from build123d_ease import show
from loguru import logger


@dataclass
class Spec:
    """Specification for usb_rotator_support."""

    cable_d: float = 4.3

    support_amount: float = 6.5

    length_along_cable: float = 14.0

    def __post_init__(self) -> None:
        """Post initialization checks."""
        assert True


def usb_rotator_support(spec: Spec) -> bd.Part | bd.Compound:
    """Create a CAD model of usb_rotator_support."""
    p = bd.Part(None)

    p += bd.Box(
        spec.support_amount + spec.cable_d / 2,
        7.0,
        spec.length_along_cable,
        align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER),
    )

    p -= bd.Cylinder(radius=spec.cable_d / 2, height=20)

    # Chop a bit for a zip tie.
    p -= bd.Box(
        spec.cable_d,
        40,  # Arbitrary, large.
        5,  # Zip tie width.
    )

    return p


if __name__ == "__main__":
    parts = {
        "usb_rotator_support": show(usb_rotator_support(Spec())),
    }

    logger.info("Showing CAD model(s)")

    (export_folder := Path(__file__).parent.with_name("build")).mkdir(
        exist_ok=True
    )
    for name, part in parts.items():
        assert isinstance(part, bd.Part | bd.Solid | bd.Compound), (
            f"{name} is not an expected type ({type(part)})"
        )
        if not part.is_manifold:
            logger.warning(f'Part "{name}" is not manifold')

        bd.export_stl(part, str(export_folder / f"{name}.stl"))
        bd.export_step(part, str(export_folder / f"{name}.step"))
