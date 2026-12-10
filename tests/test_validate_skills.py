import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import validate_skills as v  # noqa: E402

GOOD_BODY = """# t

## Procedimiento

1. Haz algo.

## Reglas comunes

- VERIFICADO, NO VERIFICADO o PROPUESTO.

Si debes citar o justificar un criterio, lee `references/fuentes.md`.
"""


def make_skill(root, name='mi-skill', desc=None, body=GOOD_BODY, extra_fm='', evals=3, yes=4, no=4, fuentes=True):
    d = root / name
    (d / 'references').mkdir(parents=True)
    (d / 'evals').mkdir()
    desc = desc if desc is not None else 'Usa esta skill cuando pruebes algo. No la uses para otra cosa.'
    (d / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: {json.dumps(desc)}\n{extra_fm}---\n\n{body}', encoding='utf-8')
    if fuentes:
        (d / 'references' / 'fuentes.md').write_text('| [x](https://example.org) | y |\n\n## No verificado en esta revisión\n- nada\n', encoding='utf-8')
    (d / 'evals' / 'evals.json').write_text(json.dumps({'skill_name': name, 'evals': [
        {'id': i, 'prompt': 'p', 'expected_output': 'e', 'assertions': ['a', 'b', 'c']} for i in range(evals)]}), encoding='utf-8')
    qs = [{'query': 'q', 'should_trigger': True}] * yes + [{'query': 'q', 'should_trigger': False}] * no
    (d / 'evals' / 'trigger_queries.json').write_text(json.dumps(qs), encoding='utf-8')
    return d


class ValidatorTests(unittest.TestCase):
    def run_case(self, **kw):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            make_skill(root, **kw)
            return v.validate(root)

    def test_valid_skill_passes(self):
        self.assertEqual(self.run_case(), [])

    def test_name_must_match_directory(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            d = make_skill(root)
            s = (d / 'SKILL.md').read_text().replace('name: mi-skill', 'name: otro')
            (d / 'SKILL.md').write_text(s)
            self.assertTrue(any('no coincide' in e for e in v.validate(root)))

    def test_rejects_consecutive_or_edge_hyphens_and_reserved(self):
        for bad in ('mi--skill', '-mi-skill', 'mi-skill-', 'claude-tools', 'Mi-Skill'):
            with self.subTest(bad=bad):
                with tempfile.TemporaryDirectory() as t:
                    root = Path(t)
                    make_skill(root, name=bad)
                    self.assertTrue(v.validate(root))

    def test_description_requires_when_and_boundary(self):
        errs = self.run_case(desc='Ayuda con cosas.')
        self.assertTrue(any('Usa esta skill cuando' in e for e in errs))
        self.assertTrue(any('No la uses' in e for e in errs))

    def test_description_length_and_xml(self):
        long_desc = 'Usa esta skill cuando ' + 'x' * 1100 + ' No la uses para y.'
        self.assertTrue(any('1024' in e for e in self.run_case(desc=long_desc)))
        self.assertTrue(any('XML' in e for e in self.run_case(desc='Usa esta skill cuando <b>x</b>. No la uses para y.')))

    def test_unknown_frontmatter_key(self):
        self.assertTrue(any('no permitidos' in e for e in self.run_case(extra_fm='foo: bar\n')))

    def test_body_line_limit(self):
        body = GOOD_BODY + '\nlínea\n' * 520
        self.assertTrue(any('líneas' in e for e in self.run_case(body=body)))

    def test_requires_common_rules_and_status_vocabulary(self):
        errs = self.run_case(body='# t\n\nLee `references/fuentes.md`.\n')
        self.assertTrue(any('Reglas comunes' in e for e in errs))

    def test_requires_sources_file_and_pointer(self):
        self.assertTrue(any('fuentes.md' in e for e in self.run_case(fuentes=False)))
        errs = self.run_case(body=GOOD_BODY.replace('references/fuentes.md', 'otra cosa'))
        self.assertTrue(any('cuándo leer' in e for e in errs))

    def test_broken_reference(self):
        body = GOOD_BODY + '\nVer `references/no-existe.md`.\n'
        self.assertTrue(any('referencia rota' in e for e in self.run_case(body=body)))

    def test_eval_minimums(self):
        self.assertTrue(any('≥3 casos' in e for e in self.run_case(evals=2)))
        self.assertTrue(any('positivos' in e for e in self.run_case(yes=1)))

    def test_folded_description_is_parsed(self):
        fm, _, e = v.parse_frontmatter('---\nname: a\ndescription: >\n  Usa esta skill cuando x.\n  No la uses para y.\n---\ncuerpo\n')
        self.assertIsNone(e)
        self.assertIn('No la uses', fm['description'])


if __name__ == '__main__':
    unittest.main()
