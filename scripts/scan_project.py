#!/usr/bin/env python3
"""
scan_project.py — deterministic project inventory for the RPG skill (Phase 1).

Detects the tech stack from manifest files, prints the directory layout, and
locates entry points, tests, and config. Emits a Markdown summary on stdout.

Usage:
    python3 scan_project.py [path]   # defaults to current directory

Standard library only — safe to run inside any project.
"""

import json
import os
import sys
from pathlib import Path

IGNORE_DIRS = {
    ".git", "node_modules", ".venv", "venv", "env", "__pycache__",
    "dist", "build", "target", ".next", ".nuxt", "out", ".idea", ".vscode",
    "vendor", ".gradle", "bin", "obj", ".pytest_cache", ".mypy_cache",
    "coverage", ".terraform", ".cache",
}

# manifest filename -> (ecosystem label, optional parser key)
MANIFESTS = {
    "package.json": "Node.js / JavaScript",
    "tsconfig.json": "TypeScript",
    "requirements.txt": "Python (pip)",
    "pyproject.toml": "Python",
    "Pipfile": "Python (pipenv)",
    "go.mod": "Go",
    "Cargo.toml": "Rust",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Java/Kotlin (Gradle)",
    "build.gradle.kts": "Kotlin (Gradle)",
    "Gemfile": "Ruby",
    "composer.json": "PHP",
    "mix.exs": "Elixir",
    "pubspec.yaml": "Dart/Flutter",
    "Package.swift": "Swift",
    "CMakeLists.txt": "C/C++ (CMake)",
}

CONFIG_HINTS = {
    "dockerfile", "docker-compose.yml", "docker-compose.yaml", ".env.example",
    "makefile", "vite.config.ts", "vite.config.js", "webpack.config.js",
    "next.config.js", "tailwind.config.js", ".eslintrc", ".prettierrc",
    "jest.config.js", "vitest.config.ts", "pytest.ini", "tox.ini",
    "nest-cli.json", "angular.json", "nuxt.config.ts", "svelte.config.js",
    ".github",
}

TEST_DIR_HINTS = {"test", "tests", "__tests__", "spec", "e2e", "cypress"}


def read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def detect_manifests(root):
    found = []
    for name, label in MANIFESTS.items():
        p = root / name
        if p.exists():
            found.append((name, label, p))
    return found


def summarize_package_json(path):
    data = read_json(path)
    if not data:
        return []
    lines = []
    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    # surface framework-defining deps
    notable = [
        "react", "vue", "@angular/core", "svelte", "next", "nuxt", "express",
        "@nestjs/core", "fastify", "koa", "graphql", "@apollo/server",
        "prisma", "typeorm", "sequelize", "mongoose", "jest", "vitest",
        "tailwindcss", "vue-router", "react-router-dom",
    ]
    hits = [d for d in notable if d in deps]
    if hits:
        lines.append("  - Key deps: " + ", ".join(hits))
    scripts = data.get("scripts", {})
    if scripts:
        keys = ", ".join(list(scripts.keys())[:8])
        lines.append("  - npm scripts: " + keys)
    return lines


def build_tree(root, max_depth=3):
    lines = []

    def walk(dir_path, prefix, depth):
        if depth > max_depth:
            return
        try:
            entries = sorted(
                [e for e in os.scandir(dir_path)
                 if e.name not in IGNORE_DIRS and not e.name.startswith(".git")],
                key=lambda e: (not e.is_dir(), e.name.lower()),
            )
        except PermissionError:
            return
        entries = entries[:40]  # cap per directory
        for i, e in enumerate(entries):
            last = i == len(entries) - 1
            branch = "└── " if last else "├── "
            lines.append(prefix + branch + e.name + ("/" if e.is_dir() else ""))
            if e.is_dir():
                ext = "    " if last else "│   "
                walk(e.path, prefix + ext, depth + 1)

    walk(root, "", 1)
    return lines


def find_tests_and_config(root):
    tests, configs = set(), set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 3:
            dirnames[:] = []
            continue
        base = os.path.basename(dirpath).lower()
        if base in TEST_DIR_HINTS:
            tests.add(os.path.relpath(dirpath, root))
        for fn in filenames:
            low = fn.lower()
            if low in CONFIG_HINTS or low.startswith(".eslintrc") or low.startswith(".prettierrc"):
                configs.add(os.path.relpath(os.path.join(dirpath, fn), root))
            if any(k in low for k in ("test", "spec")) and depth <= 2:
                tests.add(os.path.relpath(os.path.join(dirpath, fn), root))
    return sorted(tests)[:20], sorted(configs)[:20]


def find_entry_points(root):
    candidates = [
        "main.py", "app.py", "manage.py", "src/main.ts", "src/main.js",
        "src/index.ts", "src/index.js", "index.js", "index.ts", "main.go",
        "src/main.rs", "cmd", "src/app.module.ts", "src/App.vue", "src/App.tsx",
        "app/main.py", "server.js", "server.ts",
    ]
    found = [c for c in candidates if (root / c).exists()]
    return found


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.exists():
        print(f"Path not found: {root}", file=sys.stderr)
        sys.exit(1)

    out = []
    out.append(f"# Project scan: {root.name}\n")
    out.append(f"Path: `{root}`\n")

    manifests = detect_manifests(root)
    out.append("## Detected stack")
    if manifests:
        for name, label, p in manifests:
            out.append(f"- **{label}** (`{name}`)")
            if name == "package.json":
                out.extend(summarize_package_json(p))
    else:
        out.append("- No standard manifest files found at the root.")
    out.append("")

    entries = find_entry_points(root)
    out.append("## Likely entry points")
    out.extend([f"- `{e}`" for e in entries] or ["- None of the usual entry points matched — inspect the tree below."])
    out.append("")

    tests, configs = find_tests_and_config(root)
    out.append("## Tests")
    out.extend([f"- `{t}`" for t in tests] or ["- No obvious test directories/files found."])
    out.append("")
    out.append("## Config / tooling")
    out.extend([f"- `{c}`" for c in configs] or ["- No notable config files found."])
    out.append("")

    out.append("## Directory layout (depth 3)")
    out.append("```")
    out.append(root.name + "/")
    out.extend(build_tree(root))
    out.append("```")
    out.append("")
    out.append("> Next: read the entry points and the files relevant to the task, "
               "then present findings + the new→familiar stack mapping and STOP for confirmation.")

    print("\n".join(out))


if __name__ == "__main__":
    main()
