"""Validador estricto de skills (solo biblioteca estándar).

Comprueba la especificación de Agent Skills (https://agentskills.io/specification) y las
políticas de este repositorio. Uso: python scripts/validate_skills.py [ruta/a/skills]
"""
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
ALLOWED_KEYS = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}
RESERVED = ('anthropic', 'claude')
MAX_BODY_LINES = 500
MIN_EVALS = 3
MIN_TRIGGERS_EACH = 4
TRIGGER_PHRASE = re.compile(r'\busa esta skill cuando\b', re.I)
XML_TAG = re.compile(r'</?[A-Za-z][^>]*>')
URL_RE = re.compile(r'https://[^\s)\]|>]+')
MD_LINK_LOCAL = re.compile(r'\]\((?!https?://|#|mailto:)([^)\s]+)\)')


def parse_frontmatter(text):
    """Devuelve (dict, cuerpo, error). Admite escalares, cadenas JSON/entrecomilladas,
    bloques plegados (>) y un bloque `metadata:` con claves de primer nivel de texto."""
    if not text.startswith('---\n'):
        return None, text, 'falta el frontmatter (debe empezar con ---)'
    end = text.find('\n---', 4)
    if end == -1:
        return None, text, 'frontmatter sin cierre ---'
    raw = text[4:end]
    body = text[end + 4:].lstrip('\n')
    data, lines, i = {}, raw.split('\n'), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith((' ', '\t')):
            return None, body, f'sangría inesperada en el frontmatter: {line!r}'
        m = re.match(r'^([A-Za-z0-9_-]+):\s*(.*)$', line)
        if not m:
            return None, body, f'línea de frontmatter no válida: {line!r}'
        key, val = m.group(1), m.group(2)
        i += 1
        if key == 'metadata' and val == '':
            meta = {}
            while i < len(lines) and lines[i].startswith('  '):
                mm = re.match(r'^\s+([A-Za-z0-9_-]+):\s*(.*)$', lines[i])
                if not mm:
                    return None, body, f'metadata no válida: {lines[i]!r}'
                meta[mm.group(1)] = _scalar(mm.group(2))
                i += 1
            data[key] = meta
        elif val in ('>', '>-', '|', '|-'):
            chunk = []
            while i < len(lines) and (lines[i].startswith('  ') or not lines[i].strip()):
                chunk.append(lines[i].strip())
                i += 1
            data[key] = (' ' if val.startswith('>') else '\n').join(c for c in chunk if c)
        else:
            data[key] = _scalar(val)
    return data, body, None


def _scalar(v):
    v = v.strip()
    if v.startswith('"') and v.endswith('"') and len(v) >= 2:
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    if v.startswith("'") and v.endswith("'") and len(v) >= 2:
        return v[1:-1].replace("''", "'")
    return v


def validate_skill(skill_dir, readme_text):
    errs = []
    name_dir = skill_dir.name
    p = skill_dir / 'SKILL.md'

    def err(msg):
        errs.append(f'{name_dir}: {msg}')

    text = p.read_text(encoding='utf-8')
    fm, body, e = parse_frontmatter(text)
    if e:
        err(e)
        return errs
    unknown = set(fm) - ALLOWED_KEYS
    if unknown:
        err(f'campos de frontmatter no permitidos: {sorted(unknown)}')
    name = fm.get('name', '')
    if not isinstance(name, str) or not name:
        err('falta name')
    else:
        if not NAME_RE.match(name) or len(name) > 64:
            err(f'name inválido: {name!r} (minúsculas, números y guiones; sin guiones al inicio/fin ni consecutivos; ≤64)')
        if name != name_dir:
            err(f'name {name!r} no coincide con la carpeta {name_dir!r}')
        if any(r in name for r in RESERVED):
            err('name contiene una palabra reservada')
    desc = fm.get('description', '')
    if not isinstance(desc, str) or not desc.strip():
        err('falta description')
    else:
        if len(desc) > 1024:
            err(f'description excede 1024 caracteres ({len(desc)})')
        if XML_TAG.search(desc):
            err('description contiene etiquetas XML/HTML')
        if not TRIGGER_PHRASE.search(desc):
            err('description debe incluir «Usa esta skill cuando…» (qué y cuándo)')
        if not re.search(r'\bno la uses\b', desc, re.I):
            err('description debe delimitar el alcance con «No la uses para…»')
    meta = fm.get('metadata')
    if meta is not None and not (isinstance(meta, dict) and all(isinstance(v, str) for v in meta.values())):
        err('metadata debe ser un mapa de cadenas')
    if len(fm.get('compatibility', '')) > 500:
        err('compatibility excede 500 caracteres')
    if not body.strip():
        err('cuerpo vacío')
    nlines = len(text.splitlines())
    if nlines > MAX_BODY_LINES:
        err(f'SKILL.md tiene {nlines} líneas (máximo {MAX_BODY_LINES}); mueve detalle a references/')
    if XML_TAG.search(re.sub(r'`[^`]*`', '', re.sub(r'```.*?```', '', body, flags=re.S))):
        err('el cuerpo contiene etiquetas XML/HTML fuera de bloques de código')
    if '## Reglas comunes' not in body:
        err('falta la sección «Reglas comunes»')
    for status in ('VERIFICADO', 'NO VERIFICADO', 'PROPUESTO'):
        if status not in body:
            err(f'el vocabulario de estado no menciona {status}')

    # enlaces locales: existen y a un nivel de profundidad
    for target in set(MD_LINK_LOCAL.findall(body)) | set(re.findall(r'`(references/[^`\s]+|scripts/[^`\s]+|assets/[^`\s]+)`', body)):
        target = target.split('#')[0]
        if not (skill_dir / target).exists():
            err(f'referencia rota: {target}')
    refs = skill_dir / 'references'
    if refs.is_dir():
        for f in refs.glob('**/*.md'):
            if f.parent != refs:
                err(f'references anidado: {f.relative_to(skill_dir)} (mantén un nivel)')
            for t in MD_LINK_LOCAL.findall(f.read_text(encoding='utf-8')):
                if t.endswith('.md'):
                    err(f'{f.relative_to(skill_dir)} enlaza a otro archivo local ({t}); evita cadenas de referencias')
    fuentes = skill_dir / 'references' / 'fuentes.md'
    if not fuentes.is_file():
        err('falta references/fuentes.md')
    else:
        ft = fuentes.read_text(encoding='utf-8')
        if not URL_RE.search(ft):
            err('references/fuentes.md no contiene URLs de fuentes')
        if 'No verificado' not in ft:
            err('references/fuentes.md debe tener la sección «No verificado»')
        if 'references/fuentes.md' not in body:
            err('SKILL.md debe indicar cuándo leer references/fuentes.md')

    # evaluaciones
    ev = skill_dir / 'evals' / 'evals.json'
    if not ev.is_file():
        err('falta evals/evals.json')
    else:
        try:
            data = json.loads(ev.read_text(encoding='utf-8'))
            if data.get('skill_name') != name_dir:
                err('evals.json: skill_name no coincide con la carpeta')
            items = data.get('evals', [])
            if len(items) < MIN_EVALS:
                err(f'evals.json: se requieren ≥{MIN_EVALS} casos (hay {len(items)})')
            for it in items:
                for k in ('id', 'prompt', 'expected_output', 'assertions'):
                    if k not in it:
                        err(f'evals.json: caso sin «{k}»')
                if len(it.get('assertions', [])) < 3:
                    err(f'evals.json: el caso {it.get("id")} necesita ≥3 aserciones')
        except ValueError as ex:
            err(f'evals.json inválido: {ex}')
    tq = skill_dir / 'evals' / 'trigger_queries.json'
    if not tq.is_file():
        err('falta evals/trigger_queries.json')
    else:
        try:
            qs = json.loads(tq.read_text(encoding='utf-8'))
            yes = sum(1 for q in qs if q.get('should_trigger') is True)
            no = sum(1 for q in qs if q.get('should_trigger') is False)
            if yes < MIN_TRIGGERS_EACH or no < MIN_TRIGGERS_EACH:
                err(f'trigger_queries.json: se requieren ≥{MIN_TRIGGERS_EACH} positivos y ≥{MIN_TRIGGERS_EACH} negativos (hay {yes}/{no})')
        except ValueError as ex:
            err(f'trigger_queries.json inválido: {ex}')

    if name_dir not in readme_text:
        err('no aparece en el README (catálogo)')
    return errs


def validate(root, readme=None):
    root = Path(root)
    errors = []
    dirs = sorted(d for d in root.iterdir() if d.is_dir()) if root.is_dir() else []
    if not dirs:
        return ['no se encontraron skills']
    readme_text = Path(readme).read_text(encoding='utf-8') if readme and Path(readme).is_file() else None
    if readme_text is None:
        readme_text = ' '.join(d.name for d in dirs)  # sin README (pruebas): no exigir catálogo
    for d in dirs:
        if not (d / 'SKILL.md').is_file():
            errors.append(f'{d.name}: falta SKILL.md')
            continue
        errors += validate_skill(d, readme_text)
    return errors


def main(argv):
    repo = Path(__file__).resolve().parents[1]
    root = Path(argv[1]) if len(argv) > 1 else repo / 'skills'
    errors = validate(root, repo / 'README.md' if len(argv) <= 1 else None)
    if errors:
        print('\n'.join(errors))
        print(f'\n{len(errors)} error(es)')
        return 1
    n = len([d for d in root.iterdir() if d.is_dir()])
    print(f'{n} skills válidas')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
