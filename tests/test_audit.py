import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

from package_url_validation_claim_audit.audit import audit, claims, evidence, main, prose
from package_url_validation_claim_audit.phrases import PACKAGEURLVALIDATION, NOPACKAGEURLVALIDATION, GENERIC_NAMES, README_PROSE_BAN

HAS_PACKAGEURL = importlib.util.find_spec('packageurl') is not None


class AuditTests(unittest.TestCase):
    def test_lists(self):
        for seq, count in ((PACKAGEURLVALIDATION, 50), (NOPACKAGEURLVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(set(seq)), count)
        self.assertFalse(set(PACKAGEURLVALIDATION) & set(NOPACKAGEURLVALIDATION))
        self.assertTrue(all(any(y in n for y in PACKAGEURLVALIDATION) for n in NOPACKAGEURLVALIDATION))
        self.assertEqual(set(README_PROSE_BAN), set(PACKAGEURLVALIDATION + NOPACKAGEURLVALIDATION))

    def test_claims(self):
        for phrase in PACKAGEURLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NOPACKAGEURLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate pkg\n```\n`validate pkg`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate pkg\n~~~')), (False, False))

    def test_library_routes(self):
        cases = ['from packageurl import PackageURL\nPackageURL.validate_string(x)', 'import packageurl as pu\npu.PackageURL.validate_string(x)', 'from packageurl import PackageURL as P\np = P.from_string(x)\np.validate()', 'import packageurl\npackageurl.PackageURL.from_string(x).validate()', 'from packageurl import PackageURL\np = PackageURL(type="npm", name="x")\np.validate()']
        for source in cases:
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ['validate_string(x)', 'obj.validate_string(x)', 'obj.validate()', 'from packageurl import PackageURL\nPackageURL = other\nPackageURL.validate_string(x)']:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        if HAS_PACKAGEURL:
            from packageurl import PackageURL
            self.assertEqual(PackageURL.validate_string('pkg:npm/foo@1.0.0'), [])
            errs = PackageURL.validate_string('pkg:unknowntype/foo@1.0')
            self.assertEqual(len(errs), 1)
            self.assertEqual(errs[0].severity.name, 'ERROR')
            self.assertEqual(errs[0].message, "Unexpected purl type: expected 'unknowntype'")
            warns = PackageURL.validate_string('pkg:npm/Foo@1.0.0', strict=True)
            self.assertTrue(warns)
            self.assertTrue(all(m.severity.name == 'WARNING' for m in warns))
            self.assertEqual(PackageURL.validate_string(123)[0].message, 'A purl string argument is required.')
            self.assertEqual(PackageURL.from_string('pkg:npm/foo@1.0.0').validate(), [])

    def test_generic(self):
        for name in GENERIC_NAMES:
            for source in ('obj.' + name + '(x)', 'from helper import ' + name + ' as f\nf(x)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))
            self.assertFalse(evidence('def ' + name + '(x): pass\nobj.' + name + '(x)'))
        self.assertTrue(evidence('obj = factory()\nobj.package_url_checker(x)'))

    def test_not_evidence(self):
        cases = ['from packageurl import PackageURL\nPackageURL.from_string(x)', 'p.to_string()', 'packageurl.normalize_name(x)', 'PurlValidator().validate_purl(x)', 'create_purl_map_entry(x)', 'create_purl_map(x)', 're.match(x,y)', 'validators.url(x)', 'stdnum.ean.validate(x)', 'subprocess.run(["validate_pkg"])', '"obj.validate_pkg(x)"', '# obj.validate_pkg(x)', 'def broken(']
        cases += ['idutils.' + name + '(x)' for name in ('is_purl', 'is_handle', 'is_rfc3987_iri', 'is_email', 'is_url', 'is_urn', 'is_lsid', 'detect_identifier_schemes')]
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p / 'README.md').write_text('validate pkg'); (p / 'a.py').write_text('import packageurl'); (p / 'b.py').write_text('PackageURL.validate_string(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p / 'README.md').write_text('validate pkg')
            out = io.StringIO()
            with contextlib.redirect_stdout(out): self.assertEqual(main(['audit', d, '--json']), 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'HIGH')
            (p / 'test_x.py').write_text('obj.validate_pkg(x)')
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', d]), 0)
                self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 2)
                self.assertEqual(main(['audit', str(p / 'missing')]), 1)
            (p / 'README.md').write_text('does not validate pkg'); (p / 'app.py').write_text('obj.validate_pkg(x)')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit', d]), 2)
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit', d, '--ignore', 'README.md']), 0)
        self.assertEqual(audit(Path(__file__).resolve().parents[1])['findings'], [])
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaises(SystemExit) as exc: main(['--version'])
        self.assertEqual(exc.exception.code, 0); self.assertEqual(output.getvalue().strip(), '0.1.0')


if __name__ == '__main__':
    unittest.main()
