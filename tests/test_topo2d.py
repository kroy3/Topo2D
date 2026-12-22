import matplotlib

matplotlib.use("Agg")

from topo2d import draw_topology, parse_pdb  # noqa: E402

# Records laid out in the fixed columns of the PDB format
HELIX = "HELIX    1  HA GLY A   86  GLY A   94  1                                   9"
SHEET = "SHEET    1   A 5 THR A 107  ARG A 110  0"


def write_pdb(tmp_path, *lines):
    path = tmp_path / "protein.pdb"
    path.write_text("\n".join(lines) + "\n")
    return str(path)


def test_reads_helix(tmp_path):
    assert parse_pdb(write_pdb(tmp_path, HELIX)) == [
        {"type": "helix", "chain": "A", "start": 86, "end": 94}
    ]


def test_reads_sheet(tmp_path):
    assert parse_pdb(write_pdb(tmp_path, SHEET)) == [
        {"type": "sheet", "chain": "A", "start": 107, "end": 110}
    ]


def test_writes_image(tmp_path):
    out = tmp_path / "out.png"
    draw_topology(write_pdb(tmp_path, HELIX, SHEET), output_file=str(out))
    assert out.stat().st_size > 0


def test_no_structure_writes_nothing(tmp_path):
    out = tmp_path / "out.png"
    draw_topology(write_pdb(tmp_path, "END"), output_file=str(out))
    assert not out.exists()
