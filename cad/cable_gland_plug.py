from dataclasses import dataclass
from pathlib import Path

import build123d as bd
from build123d_ease import show
from loguru import logger


@dataclass
class Spec:
    """Specification for cable_gland_plug."""

    base_od: float = 20.0
    base_h: float = 3.0

    plugger_od: float = 7.0  # 7mm for M16
    plugger_h: float = 25

    def __post_init__(self) -> None:
        """Post initialization checks."""
        assert True


def cable_gland_plug(spec: Spec) -> bd.Part | bd.Compound:
    """Create a CAD model of cable_gland_plug."""
    p = bd.Part(None)

    p += bd.Cylinder(
        radius=spec.base_od / 2,
        height=spec.base_h,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )
    p += bd.Pos(Z=spec.base_h) * bd.Cylinder(
        radius=spec.plugger_od / 2,
        height=spec.plugger_h,
        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
    )

    return p


if __name__ == "__main__":
    parts = {
        "cable_gland_plug": show(cable_gland_plug(Spec())),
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
