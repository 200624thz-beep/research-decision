"""Build the portable zip from the published skill resources only."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'research-decision'
ZIP = ROOT / 'downloads' / 'research-decision.zip'


def build():
    paths = [SKILL / 'SKILL.md', SKILL / 'agents/openai.yaml',
             SKILL / 'assets/decision-record.md', SKILL / 'scripts/audit_units.py']
    paths.extend(sorted((SKILL / 'references').glob('*.md')))
    for path in paths:
        if not path.is_file() or path.is_symlink() or SKILL not in path.resolve().parents:
            raise ValueError(f'Unexpected resource: {path.name}')
    ZIP.parent.mkdir(parents=True, exist_ok=True)
    tmp = ZIP.with_suffix('.tmp')
    with ZipFile(tmp, 'w') as bundle:
        for path in paths:
            # Avoid checkout-dependent timestamps and Windows line endings.
            info = ZipInfo(path.relative_to(SKILL.parent).as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            data = path.read_text(encoding='utf-8').encode('utf-8')
            bundle.writestr(info, data, compress_type=ZIP_DEFLATED)
    tmp.replace(ZIP)
    print(f'Created {ZIP} ({len(paths)} files)')


if __name__ == '__main__':
    build()
