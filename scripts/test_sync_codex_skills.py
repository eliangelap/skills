import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name('sync_codex_skills.sh')

class SyncTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.dest = self.root / 'skills'
        self.backups = self.root / 'backups'
        self.git('init', '-q')
        self.git('checkout', '-qb', 'develop')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'user.name', 'Test')
        self.write(self.repo / 'alpha/SKILL.md', 'new')
        self.write(self.repo / 'alpha/new.md', 'added')
        self.commit()

    def git(self, *args):
        subprocess.run(['git', '-C', str(self.repo), *args], check=True, capture_output=True)

    def commit(self):
        self.git('add', '.')
        self.git('commit', '-qm', 'fixture')

    def write(self, path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

    def run_sync(self, *args, ok=True, env_overrides=None):
        env = dict(os.environ, SKILLS_REPO_URL=self.repo.as_uri(), SKILLS_BRANCH='develop', CODEX_SKILLS_DIR=str(self.dest))
        env.update(env_overrides or {})
        result = subprocess.run(['bash', str(SCRIPT), *map(str, args)], env=env, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def seed(self):
        self.write(self.dest / 'alpha/SKILL.md', 'old')
        self.write(self.dest / 'alpha/stale.md', 'obsolete')
        self.write(self.dest / 'local/SKILL.md', 'keep')

    def test_dry_run_existing(self):
        self.seed()
        output = self.run_sync('--dry-run', '--backup-dir', self.backups)
        self.assertIn('stale.md', output)
        self.assertIn('new.md', output)
        self.assertIn('SKILL.md', output)
        self.assertEqual((self.dest / 'alpha/SKILL.md').read_text(), 'old')
        self.assertTrue((self.dest / 'alpha/stale.md').exists())
        self.assertFalse((self.dest / 'alpha/new.md').exists())
        self.assertFalse(self.backups.exists())

    def test_dry_run_missing(self):
        self.assertIn('new.md', self.run_sync('--dry-run'))
        self.assertFalse(self.dest.exists())

    def test_backup_and_preservation(self):
        self.seed()
        self.write(self.dest / 'alpha/.local/notes.md', 'local notes')
        self.run_sync('--backup-dir', self.backups)
        run, = self.backups.iterdir()
        self.assertEqual((run / 'alpha/SKILL.md').read_text(), 'old')
        self.assertEqual((run / 'alpha/stale.md').read_text(), 'obsolete')
        self.assertEqual((run / 'alpha/.local/notes.md').read_text(), 'local notes')
        self.assertFalse((run / 'local').exists())
        self.assertEqual((self.dest / 'alpha/SKILL.md').read_text(), 'new')
        self.assertFalse((self.dest / 'alpha/stale.md').exists())
        self.assertEqual((self.dest / 'local/SKILL.md').read_text(), 'keep')
        self.assertIn('Sem alterações.', self.run_sync())

    def test_backup_failure_aborts_before_any_sync(self):
        self.seed()
        self.write(self.repo / 'beta/SKILL.md', 'new beta')
        self.commit()
        self.write(self.dest / 'beta/SKILL.md', 'old beta')
        wrapper = self.root / 'bin/cp'
        self.write(wrapper, '''#!/bin/sh
case "$2" in
  */beta) exit 1 ;;
esac
exec /bin/cp "$@"
''')
        wrapper.chmod(0o755)

        output = self.run_sync(
            '--backup-dir', self.backups, ok=False,
            env_overrides={'PATH': str(wrapper.parent) + os.pathsep + os.environ['PATH']},
        )

        self.assertIn('Falha ao copiar a skill beta', output)
        self.assertEqual((self.dest / 'alpha/SKILL.md').read_text(), 'old')
        self.assertEqual((self.dest / 'alpha/stale.md').read_text(), 'obsolete')
        self.assertFalse((self.dest / 'alpha/new.md').exists())
        self.assertEqual((self.dest / 'beta/SKILL.md').read_text(), 'old beta')

    def test_default_and_checksum(self):
        self.run_sync()
        path = self.dest / 'alpha/SKILL.md'
        stat = path.stat()
        path.write_text('old')
        os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        self.run_sync()
        self.assertEqual(path.read_text(), 'new')
        self.assertFalse(Path(str(self.dest) + '-backups').exists())

    def test_symlink_rejected(self):
        self.dest.mkdir()
        outside = self.root / 'outside'
        outside.mkdir()
        (self.dest / 'alpha').symlink_to(outside, target_is_directory=True)
        self.run_sync(ok=False)
        self.assertEqual(list(outside.iterdir()), [])

    def test_nested_backup_rejected(self):
        self.run_sync('--backup-dir', self.dest / 'backup', ok=False)
        self.assertFalse(self.dest.exists())

    def test_invalid_option(self):
        self.run_sync('--invalid', ok=False)
        self.run_sync('--backup-dir', ok=False)
        self.assertFalse(self.dest.exists())

    def test_empty_repo(self):
        self.git('rm', '-r', 'alpha')
        self.commit()
        self.run_sync('--backup', ok=False)
        self.assertFalse(self.dest.exists())

if __name__ == '__main__':
    unittest.main()
