from pathlib import Path
import re

root = Path(__file__).resolve().parents[1] / 'skills'
errors = []
files = sorted(root.glob('*/SKILL.md'))
if not files:
    errors.append('No skills found')
for path in files:
    content = path.read_text(encoding='utf-8')
    parts = content.split('---', 2)
    if len(parts) != 3 or parts[0].strip():
        errors.append(f'{path}: missing frontmatter')
        continue
    name = re.search(r'^name:\s*([a-z0-9-]+)\s*$', parts[1], re.M)
    description = re.search(r'^description:\s*(.+)$', parts[1], re.M)
    if not name or name.group(1) != path.parent.name or len(path.parent.name) > 64:
        errors.append(f'{path}: invalid name')
    if not description or len(description.group(1)) > 1024:
        errors.append(f'{path}: invalid description')
    if not parts[2].strip():
        errors.append(f'{path}: empty body')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'{len(files)} skills passed basic structural validation')
