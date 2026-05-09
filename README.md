# readme-gen

Auto-generate README.md from your project structure. Detects tech stack, license, and creates a clean README.

## Install
```bash
pip install readme-gen-cli
```

## Usage
```bash
readme-gen                    # Print README for current directory
readme-gen ./my-project       # Print README for specific directory
readme-gen . README.md        # Write to file
```

## What It Detects
- Project structure (tree view)
- Tech stack (Node.js, Python, React, TypeScript, Docker, etc.)
- License type
- Getting started commands

## License
MIT
