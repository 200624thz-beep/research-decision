"""Install into disposable homes. Run the native shell on each OS."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = 'research-decision'
SOURCE = ROOT / 'skills' / NAME
TARGETS = {
    'codex': '.agents/skills',
    'claude': '.claude/skills',
    'antigravity': '.gemini/config/skills',
    'workbuddy': '.workbuddy/skills',
}
WINDOWS = os.name == 'nt'


def contents(directory):
    return {f.relative_to(directory): f.read_bytes() for f in directory.rglob('*')
            if f.is_file() and '__pycache__' not in f.parts and f.name != '.DS_Store'}


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / '测试 用户'
        self.home.mkdir()

    def invoke(self, target=None, *, directory=None, update=False, success=True):
        env = dict(os.environ, HOME=str(self.home))
        if WINDOWS:
            shell = os.environ.get('TEST_POWERSHELL', 'powershell.exe')
            cmd = [shell, '-NoProfile', '-NonInteractive', '-File', str(ROOT / 'install.ps1')]
            if directory is None:
                cmd += ['-Target', target, '-HomeDir', str(self.home)]
            else:
                cmd += ['-SkillsDir', str(directory)]
            if update:
                cmd.append('-Update')
        else:
            cmd = ['bash', str(ROOT / 'install.sh')]
            cmd += [target] if directory is None else ['--dir', str(directory)]
            if update:
                cmd.append('--update')
        res = subprocess.run(cmd, cwd=self.root, env=env, capture_output=True, timeout=40)
        self.assertEqual(res.returncode == 0, success, (res.stdout, res.stderr))

    def test_portable_zip(self):
        with ZipFile(ROOT / 'downloads/research-decision.zip') as bundle:
            expected = {f'{NAME}/{rel.as_posix()}': data.replace(b'\r\n', b'\n')
                        for rel, data in contents(SOURCE).items()}
            self.assertCountEqual(bundle.namelist(), expected)
            for entry, data in expected.items():
                self.assertEqual(bundle.read(entry), data, entry)

    def test_single_targets(self):
        for tool, subdir in TARGETS.items():
            with self.subTest(tool=tool):
                self.invoke(tool)
                dest = self.home / subdir / NAME
                self.assertEqual(contents(dest), contents(SOURCE))
                self.assertEqual(list(self.home.rglob('SKILL.md')), [dest / 'SKILL.md'])
                shutil.rmtree(dest)

    def test_all_and_updates(self):
        self.invoke('all')
        for path in TARGETS.values():
            dest = self.home / path / NAME
            self.assertEqual(contents(dest), contents(SOURCE))
            (dest / 'user-notes.txt').write_bytes(b'keep')
        self.invoke('all')
        for path in TARGETS.values():
            self.assertEqual((self.home / path / NAME / 'user-notes.txt').read_bytes(), b'keep')
        self.invoke('all', update=True)
        for path in TARGETS.values():
            dest = self.home / path / NAME
            self.assertEqual(contents(dest), contents(SOURCE))
            backups = list(dest.parent.parent.glob('.research-decision-backup.*/research-decision'))
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / 'user-notes.txt').read_bytes(), b'keep')
            self.assertEqual(list(dest.parent.rglob('SKILL.md')), [dest / 'SKILL.md'])

    def test_custom(self):
        skills = self.root / '其他 [project]' / 'skills'
        self.invoke(directory=skills)
        self.assertEqual(contents(skills / NAME), contents(SOURCE))
        self.assertFalse(contents(self.home))

    def test_unknown(self):
        self.invoke('typo', success=False)
        self.assertFalse(contents(self.home))

    def test_conflict(self):
        dest = self.home / TARGETS['claude'] / NAME
        dest.mkdir(parents=True)
        (dest / 'SKILL.md').write_bytes(b'name: something-else')
        before = contents(self.home)
        self.invoke('claude', update=True, success=False)
        self.assertEqual(contents(self.home), before)

    @unittest.skipIf(WINDOWS, 'Creating symbolic links can require privileges on Windows')
    def test_link(self):
        dest = self.home / TARGETS['claude'] / NAME
        dest.parent.mkdir(parents=True)
        dest.symlink_to(self.root / 'dangling')
        self.invoke('claude', update=True, success=False)
        self.assertTrue(dest.is_symlink())


if __name__ == '__main__':
    unittest.main()
