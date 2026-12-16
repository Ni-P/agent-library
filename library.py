"""Manage a project-local collection using Python 3.10+."""
import argparse
import json
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valid_name(name):
    return isinstance(name, str) and len(name) <= 64 and re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name)


def catalog(root=ROOT):
    skills = {}
    for folder in ('skills', 'templates'):
        base = root / folder
        require(not base.is_symlink() and base.is_dir(), f'Invalid {base}')
        for path in base.rglob('*'):
            require(not path.is_symlink() and (path.is_dir() or path.is_file()), f'Unsafe path {path}')
    for path in sorted((root / 'skills').iterdir()):
        name = path.name
        require(valid_name(name), f'Invalid name {name}')
        lines = (path / 'SKILL.md').read_text(encoding='utf8').splitlines()
        require(5 <= len(lines) < 500 and lines[:2] == ['---', 'name: '+name]
                and lines[2].startswith('description: "') and lines[3] == '---'
                and any(s.startswith('1. ') for s in lines[4:]), f'Invalid skill {name}')
        desc = json.loads(lines[2][13:])
        require(0 < len(desc.strip()) <= 1024, f'Invalid description for {name}')
        skills[name] = desc
    profiles = json.loads((root / 'profiles.json').read_text(encoding='utf8'))
    require(isinstance(profiles, dict) and profiles and skills, 'Empty catalog')
    for key, entry in profiles.items():
        require(valid_name(key) and isinstance(entry, dict), f'Invalid profile {key}')
        group, template = entry['skills'], entry['template']
        require(isinstance(group, list) and group and len(set(group)) == len(group)
                and set(group) <= skills.keys(), f'Invalid skills in {key}')
        require(valid_name(template) and (root / 'templates' / template / 'AGENTS.md')
                .read_text(encoding='utf8').strip(), f'Invalid template for {key}')
    cases = []
    for line in (root / 'evaluation.md').read_text(encoding='utf8').splitlines():
        if line.startswith('| ') and not line.startswith('| Skill |'):
            row = [s.strip() for s in line.strip('|').split('|')]
            require(len(row) == 4 and all(row) and row[1] != row[2], f'Invalid case {line}')
            cases.append(row[0])
    require(sorted(cases) == sorted(skills), 'Expected one evaluation row per skill')
    return skills, profiles


def snapshot(folder):
    files = {}
    for path in folder.rglob('*'):
        require(not path.is_symlink() and (path.is_file() or path.is_dir()), f'Unsafe path {path}')
        if path.is_file():
            files[path.relative_to(folder)] = path.read_bytes()
    return files


def install(target, names, apply=False):
    skills, _ = catalog()
    require(names and set(names) <= skills.keys(), 'Select known skills or profiles')
    require(target.is_dir(), 'Choose an existing project directory')
    base = target.resolve()
    for part in ('.agents', 'skills'):
        base /= part
        require(not base.is_symlink() and (not base.exists() or base.is_dir()), f'Invalid {base}')
    pending = []
    for name in sorted(set(names)):
        src, dest = ROOT / 'skills' / name, base / name
        require(not dest.is_symlink(), f'Symlink at {dest}')
        if dest.exists():
            require(dest.is_dir() and snapshot(dest) == snapshot(src), f'Conflict at {dest}')
            print('Unchanged', dest)
        else:
            pending.append((src, dest))
    for src, dest in pending:
        if apply:
            base.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=base) as tmp:
                stage = Path(tmp) / 'copy'
                shutil.copytree(src, stage)
                require(not dest.exists() and not dest.is_symlink(), f'Conflict at {dest}')
                stage.rename(dest)
        print('Installed' if apply else 'Would install', dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    subs.add_parser('list')
    subs.add_parser('validate')
    add = subs.add_parser('install')
    add.add_argument('project', type=Path)
    add.add_argument('--profile', action='append', default=[])
    add.add_argument('--skill', action='append', default=[])
    add.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        skills, profiles = catalog()
        if args.command == 'validate':
            print(f'Validated {len(skills)} skills and {len(profiles)} profiles')
        elif args.command == 'list':
            for key, item in profiles.items():
                print(key, ', '.join(item['skills']), '→ templates/'+item['template']+'/AGENTS.md')
            for name, description in skills.items():
                print(name, description)
        else:
            names = args.skill.copy()
            for key in args.profile:
                require(key in profiles, f'Unknown profile {key}')
                names.extend(profiles[key]['skills'])
            install(args.project, names, args.apply)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
