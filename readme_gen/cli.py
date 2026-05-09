#!/usr/bin/env python3
"""readme-gen - Auto-generate README.md from project structure."""

import os
import sys
import json


IGNORE = {'.git', 'node_modules', '__pycache__', '.venv', 'venv', 'dist', 'build',
           '.egg-info', '.eggs', '.tox', '.mypy_cache', '.pytest_cache', '.DS_Store'}


def get_tree(path, prefix='', max_depth=3, depth=0):
    if depth >= max_depth:
        return ''
    entries = sorted(os.listdir(path))
    entries = [e for e in entries if e not in IGNORE and not e.startswith('.')]
    lines = []
    for i, entry in enumerate(entries):
        full = os.path.join(path, entry)
        is_last = i == len(entries) - 1
        connector = '└── ' if is_last else '├── '
        lines.append(f'{prefix}{connector}{entry}')
        if os.path.isdir(full):
            ext = '    ' if is_last else '│   '
            lines.append(get_tree(full, prefix + ext, max_depth, depth + 1))
    return '\n'.join(filter(None, lines))


def detect_tech(path):
    techs = []
    files = os.listdir(path)
    if 'package.json' in files:
        techs.append('Node.js')
        try:
            pkg = json.load(open(os.path.join(path, 'package.json')))
            deps = {**pkg.get('dependencies', {}), **pkg.get('devDependencies', {})}
            if 'react' in deps: techs.append('React')
            if 'next' in deps: techs.append('Next.js')
            if 'vue' in deps: techs.append('Vue.js')
            if 'express' in deps: techs.append('Express')
            if 'typescript' in deps: techs.append('TypeScript')
        except: pass
    if 'requirements.txt' in files or 'setup.py' in files or 'pyproject.toml' in files:
        techs.append('Python')
    if 'Cargo.toml' in files: techs.append('Rust')
    if 'go.mod' in files: techs.append('Go')
    if 'Dockerfile' in files: techs.append('Docker')
    if '.github' in files: techs.append('GitHub Actions')
    return techs


def detect_license(path):
    for f in os.listdir(path):
        if f.upper().startswith('LICENSE'):
            try:
                content = open(os.path.join(path, f)).read(200)
                if 'MIT' in content: return 'MIT'
                if 'Apache' in content: return 'Apache 2.0'
                if 'GPL' in content: return 'GPL'
            except: pass
            return 'See LICENSE file'
    return None


def generate(path):
    name = os.path.basename(os.path.abspath(path))
    tree = get_tree(path)
    techs = detect_tech(path)
    license_name = detect_license(path)

    readme = f'# {name}\n\n'
    readme += f'> Auto-generated README\n\n'

    if techs:
        readme += f'## Tech Stack\n\n'
        for t in techs:
            readme += f'- {t}\n'
        readme += '\n'

    readme += '## Project Structure\n\n```\n'
    readme += f'{name}/\n{tree}\n```\n\n'

    readme += '## Getting Started\n\n'
    if 'Node.js' in techs:
        readme += '```bash\nnpm install\nnpm start\n```\n\n'
    elif 'Python' in techs:
        readme += '```bash\npip install -r requirements.txt\npython main.py\n```\n\n'

    if license_name:
        readme += f'## License\n\n{license_name}\n'

    return readme


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else '.'
    output = sys.argv[2] if len(sys.argv) > 2 else None

    if not os.path.isdir(path):
        print(f"  Error: {path} is not a directory")
        sys.exit(1)

    readme = generate(path)

    if output:
        with open(output, 'w') as f:
            f.write(readme)
        print(f"  README written to {output}")
    else:
        print(readme)


if __name__ == '__main__':
    main()
