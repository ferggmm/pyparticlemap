# PyParticleMap

Desktop application for creating and visualizing weighted graphs in 2D space. Particles can be configured with position, color, and velocity. Supports minimum spanning tree algorithms and route optimization. You can save some particle configuracion via JSON

## Requirements

- Python 3.9
- PySide2 5.15.2

## Installation

```bash
# Clone the repository
git clone https://github.com/tu-usuario/pyparticlemap.git
cd pyparticlemap

# Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # (Linux/Mac)
venv\Scripts\activate           # (Windows)

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Regenerating the UI file

If you modify `mainwindow.ui` in Qt Designer, regenerate the Python class with:

```bash
pyside2-uic mainwindow.ui > ui_mainwindow.py
```

## Notes

- If pylint reports false errors for PySide2, then you must add `extension-pkg-whitelist=PySide2` under `[MASTER]` in `.pylintrc`.
