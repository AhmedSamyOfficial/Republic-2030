from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path('/home/ubuntu/republic-2030-native/nvda-addon')
OUT = Path('/home/ubuntu/republic-2030-native/dist/republic2030-standalone-0.2.0.nvda-addon')
REQUIRED = [
    ROOT / 'manifest.ini',
    ROOT / 'globalPlugins/republic2030.py',
    ROOT / 'globalPlugins/game_engine.py',
    ROOT / 'data/countries.json',
]

for path in REQUIRED:
    if not path.is_file():
        raise SystemExit(f'missing required NVDA add-on file: {path}')

OUT.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(OUT, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
    for path in sorted(ROOT.rglob('*')):
        if path.is_file() and '__pycache__' not in path.parts and path.suffix not in {'.pyc', '.pyo'}:
            archive.write(path, path.relative_to(ROOT).as_posix())

with ZipFile(OUT) as archive:
    names = set(archive.namelist())
    assert 'manifest.ini' in names
    assert 'globalPlugins/republic2030.py' in names
    assert 'globalPlugins/game_engine.py' in names
    assert 'data/countries.json' in names
    assert all(not name.endswith(('.pyc', '.pyo')) for name in names)

print(f'{OUT} {OUT.stat().st_size} bytes')
