import argparse
import shutil
from pathlib import Path

PATHS = {'claude': '.claude/skills', 'cursor': '.cursor/skills', 'opencode': '.opencode/skills', 'codex': '.agents/skills', 'agents': '.agents/skills'}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('platform', choices=PATHS)
    p.add_argument('--project', type=Path, default=Path.cwd())
    a = p.parse_args()
    src = Path(__file__).resolve().parents[1] / 'skills'
    project = a.project.resolve()
    dst = project / PATHS[a.platform]
    try:
        if not project.is_dir(): raise ValueError('Project must be an existing directory')
        if not dst.resolve().is_relative_to(project): raise ValueError('Destination escapes project')
        skills = sorted(src.glob('*/SKILL.md'))
        if not skills: raise ValueError('No skills found')
        for f in skills:
            target = dst / f.parent.name
            if target.is_symlink() or target.exists():
                print('Skipped existing:', target)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(f.parent, target)
            print('Installed:', target)
    except (OSError, ValueError) as e:
        p.exit(1, f'Installation failed: {e}\n')

if __name__ == '__main__': main()
