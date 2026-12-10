from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
out = root / 'dist'
out.mkdir(exist_ok=True)
for skill in sorted((root / 'skills').iterdir()):
    if not (skill / 'SKILL.md').is_file():
        continue
    with ZipFile(out / f'{skill.name}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(skill.rglob('*')):
            if path.is_file():
                archive.write(path, path.relative_to(skill))
    print(out / f'{skill.name}.zip')
