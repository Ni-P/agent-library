import contextlib
import io
from pathlib import Path
import tempfile
import unittest
import shutil
import subprocess
import sys
import library as lib


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.base = self.root / '.agents/skills'
        with contextlib.ExitStack() as stack:
            self.out = stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            self.addCleanup(stack.pop_all().close)

    def test_preview(self):
        lib.install(self.root, ['diff-review'])
        self.assertFalse(self.base.exists())
        self.assertIn('Would install', self.out.getvalue())

    def test_profiles(self):
        skills, profiles = lib.catalog()
        seen = set()
        for key, entry in profiles.items():
            dest = self.root / key
            dest.mkdir()
            (dest/'AGENTS.md').write_text('keep')
            subprocess.run([sys.executable, lib.ROOT/'library.py', 'install', dest,
                            '--profile', key, '--apply'], check=True, capture_output=True)
            actual = {p.name for p in (dest/'.agents/skills').iterdir()}
            self.assertEqual(actual, set(entry['skills']))
            self.assertEqual((dest/'AGENTS.md').read_text(), 'keep')
            seen.update(actual)
        for name in set(skills) - seen:
            lib.install(self.root, [name], True)
            self.assertEqual(lib.snapshot(self.base/name), lib.snapshot(lib.ROOT/'skills'/name))

    def test_boost_cli(self):
        args = [sys.executable, lib.ROOT/'library.py', 'install', self.root,
                '--target', 'boost', '--profile', 'laravel-full']
        subprocess.run(args, check=True, capture_output=True)
        base = self.root/'.ai/skills'
        self.assertFalse(base.exists())
        for _ in range(2):
            subprocess.run(args + ['--apply'], check=True, capture_output=True)
        self.assertEqual(len(list(base.iterdir())), 10)
        self.assertTrue((base/'laravel-eloquent/references/relationships.md').is_file())
        self.assertFalse(self.base.exists())
        self.assertFalse((self.root/'AGENTS.md').exists())

    def test_cross_target_conflict(self):
        lib.install(self.root, ['laravel-testing'], True)
        (self.base/'laravel-testing/SKILL.md').write_text('custom')
        with self.assertRaises(ValueError):
            lib.install(self.root, ['laravel-api','laravel-testing'], True, 'boost')
        self.assertFalse((self.root/'.ai').exists())

    def test_boost_links(self):
        (self.root/'.ai').symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            lib.install(self.root, ['laravel-api'], True, 'boost')

    def test_go_catalog(self):
        skills, profiles = lib.catalog()
        names = {name for name in skills if name.startswith('go-')}
        groups = [v for k, v in profiles.items() if k == 'go' or k.startswith('go-')]
        self.assertEqual(len(names), 62)
        self.assertEqual(len(groups), 25)
        self.assertEqual({v['template'] for v in groups},
                         {'go', 'go-web', 'go-desktop', 'go-linux', 'go-windows', 'go-cli'})
        core = profiles['go-full']['skills']
        self.assertEqual(len(core), 12)
        self.assertTrue(set(core) <= names)
        for group in groups:
            self.assertTrue(names.intersection(group['skills']))

    def test_go_combinations(self):
        _, profiles = lib.catalog()
        for name, required in {
            'go-wails-vue': {'go-wails', 'vue-components'},
            'go-linux-service': {'go-systemd', 'go-background-services'},
            'go-windows-service': {'go-windows-service', 'go-background-services'},
            'go-nuxt': {'go-rest-api', 'nuxt-data-fetching'},
            'go-vue': {'go-rest-api', 'vue-development'},
            'go-postgres': {'go-pgx', 'postgres-migration'},
        }.items():
            self.assertTrue(required <= set(profiles[name]['skills']))
        subprocess.run([sys.executable, lib.ROOT/'library.py', 'install', self.root,
                        '--profile', 'go-wails-vue', '--profile', 'go-cross-platform',
                        '--apply'], check=True, capture_output=True)
        for name, guide in [('go-wails', 'lifecycle'), ('go-cross-platform', 'targets')]:
            self.assertTrue((self.base/name/'references'/(guide+'.md')).is_file())
        self.assertTrue((self.base/'vue-components/SKILL.md').is_file())
        self.assertFalse((self.base/'go-fyne').exists())

    def test_vue_nuxt_profiles(self):
        skills, profiles = lib.catalog()
        for prefix, total in [('vue', 22), ('nuxt', 24)]:
            group = {name for name in skills if name.startswith(prefix + '-')}
            self.assertEqual(len(group), total)
            core = set(profiles[prefix + '-full']['skills'])
            self.assertEqual(len(core), 12)
            self.assertTrue(core <= group)
            self.assertIn(prefix + '-development', core)
            self.assertIn(prefix + '-testing', core)
            for name, entry in profiles.items():
                if name == prefix or name.startswith(prefix + '-'):
                    self.assertEqual(entry['template'], prefix)

    def test_combined_profiles(self):
        _, profiles = lib.catalog()
        for name, required in {
            'laravel-vue': {'laravel-inertia', 'vue-inertia', 'vue-components'},
            'nuxt-nodejs': {'nuxt-nitro', 'nodejs-deployment', 'nuxt-server'},
            'nuxt-cloudflare': {'nuxt-cloudflare', 'nuxt-nitro', 'nuxt-deployment'},
            'nuxt-frontend': {'nuxt-development', 'vue-components'},
        }.items():
            self.assertTrue(required <= set(profiles[name]['skills']))
        self.assertEqual(profiles['laravel-vue']['template'], 'laravel')
        subprocess.run([sys.executable, lib.ROOT/'library.py', 'install', self.root,
                        '--profile', 'nuxt', '--profile', 'nuxt-frontend',
                        '--skill', 'nuxt-ui-components', '--apply'], check=True, capture_output=True)
        self.assertFalse((self.base/'nuxt-ui').exists())
        self.assertTrue((self.base/'nuxt-ui-components/SKILL.md').is_file())
        self.assertTrue((self.base/'vue-components/SKILL.md').is_file())

    def test_shared_isolation_guide(self):
        names = ['vue-state-management', 'nuxt-ssr', 'nuxt-state-management']
        lib.install(self.root, names, True)
        copies = [(self.base/name/'references/isolation.md').read_bytes() for name in names]
        self.assertTrue(copies[0])
        self.assertEqual(len(set(copies)), 1)

    def test_node_profiles(self):
        skills, profiles = lib.catalog()
        core = set(profiles['nodejs-full']['skills'])
        node = {name for name in skills if name.startswith('nodejs-')}
        self.assertEqual(len(core), 12)
        self.assertEqual(len(node - core), 15)
        self.assertTrue(core <= node)
        groups = [v for k, v in profiles.items() if k.startswith('nodejs')]
        self.assertEqual(len(groups), 7)
        for group in groups:
            self.assertEqual(group['template'], 'nodejs')
            self.assertLessEqual(set(group['skills']), core)

    def test_node_combined_install(self):
        subprocess.run([sys.executable, lib.ROOT/'library.py', 'install', self.root,
                        '--profile', 'nodejs', '--skill', 'nodejs-fastify', '--apply'],
                       check=True, capture_output=True)
        self.assertTrue((self.base/'nodejs-async/references/pool.mjs').is_file())
        self.assertTrue((self.base/'nodejs-fastify/SKILL.md').is_file())
        self.assertFalse((self.base/'nodejs-express').exists())

    def test_laravel_profile_scope(self):
        skills, profiles = lib.catalog()
        core = set(profiles['laravel-full']['skills'])
        self.assertEqual(len(core), 10)
        self.assertEqual(sum(name.startswith('laravel-') for name in skills), 20)
        for key, entry in profiles.items():
            if key.startswith('laravel') and key != 'laravel-vue':
                self.assertLessEqual(set(entry['skills']), core)
                self.assertEqual(entry['template'], 'laravel')


    def test_repeat(self):
        lib.install(self.root, ['diff-review']*2, True)
        lib.install(self.root, ['diff-review'], True)
        self.assertIn('Unchanged', self.out.getvalue())

    def test_conflict_before_writes(self):
        dest = self.base/'ui-journey'
        dest.mkdir(parents=True)
        (dest/'SKILL.md').write_text('custom')
        with self.assertRaises(ValueError):
            lib.install(self.root, ['diff-review','ui-journey'], True)
        self.assertFalse((self.base/'diff-review').exists())
        self.assertEqual((dest/'SKILL.md').read_text(), 'custom')

    def test_unknown(self):
        with self.assertRaises(ValueError):
            lib.install(self.root, ['../test'], True)

    def test_link(self):
        (self.root/'.agents').symlink_to(self.root, target_is_directory=True)
        with self.assertRaises(ValueError):
            lib.install(self.root, ['diff-review'], True)

    def test_catalog_mutations(self):
        for name in ['profiles.json','evaluation.md']:
            shutil.copy(lib.ROOT/name, self.root/name)
        for folder in ['templates','skills']:
            shutil.copytree(lib.ROOT/folder, self.root/folder)
        for path, old in [('profiles.json','diff-review'),('evaluation.md','ui-journey'),
                          ('skills/regression-fix/SKILL.md','regression-fix')]:
            with self.subTest(path=path):
                file = self.root/path
                content = file.read_text()
                file.write_text(content.replace(old,'missing'))
                with self.assertRaises(ValueError):
                    lib.catalog(self.root)
                file.write_text(content)

    def test_oracle(self):
        fixture = lib.ROOT/'evaluations/quantity/quantity.py'
        dest = self.root/'quantity.py'
        for code, expected in [(fixture.read_text(),1),
                               (fixture.read_text().replace('value or', 'value if value is not None else'),0)]:
            dest.write_text(code)
            result = subprocess.run([sys.executable,lib.ROOT/'evaluations/check_quantity.py',self.root],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, expected)
            self.assertIn('FAIL' if expected else 'PASS',result.stderr if expected else result.stdout)
