import os
import subprocess
import sys

PROJECT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'project.godot')

GODOT_ENV = os.environ.get('GODOT_PATH')

def find_godot():
    candidates = []
    if GODOT_ENV:
        candidates.append(GODOT_ENV)
    candidates.extend(['godot', 'godot.exe'])
    for exe in candidates:
        try:
            subprocess.run([exe, '--version'], capture_output=True, text=True, timeout=5)
            return exe
        except Exception:
            continue
    return None

if __name__ == '__main__':
    godot = find_godot()
    if not godot:
        print('Godot executable not found. Set GODOT_PATH environment variable or add Godot to PATH.')
        sys.exit(1)

    if not os.path.exists(PROJECT):
        print('Could not find project.godot in the workspace.')
        sys.exit(1)

    print('Launching project with', godot)
    subprocess.run([godot, PROJECT])
