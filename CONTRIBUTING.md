# Contributing to Topo2D

Bug reports and pull requests are welcome. For a larger change, open an issue first so we can agree on the approach.

## Setup

You need Python 3.9 or newer.

```bash
git clone https://github.com/kroy3/Topo2D.git
cd Topo2D
pip install -e . pytest flake8
pytest
```

## Where things are

- `topo2d/draw.py` reads HELIX and SHEET records and draws the diagram.
- `topo2d/cli.py` is the `topo2d` command.
- `tests/test_topo2d.py` has the tests.

## Reporting a bug

Include the command you ran, the full error or the image you got, and the PDB ID or the HELIX and SHEET lines involved.

## Pull requests

- Keep each one to a single change, and say why it's needed.
- Add a test for new behavior. PDB records use fixed columns, so copy real lines into tests.
- Run `pytest` and `flake8 . --select=E9,F63,F7,F82`. The same checks run on the pull request.
- If the drawing changes, attach before and after images.

## Where to start

- Chains share one axis, so elements from different chains can overlap. Drawing one row per chain would fix it.
- The README has no example image.

By contributing, you agree that your work is released under the project's [GPLv2 license](LICENSE).
