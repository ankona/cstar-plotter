from pathlib import Path

from cstar_plotter.app import PlotterBlueprint


def test_bp_init() -> None:
    bp = PlotterBlueprint(
        name="example",
        description="sample blueprint",
        input_dir=Path(),
        output_dir=Path(),
        variables=["a"],
        time_indices=range(100),
        s_indices=range(100),
        grid_file_path=Path("./grid.nc"),
    )
    assert bp
