import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False, sort_keys=True)
    os.replace(file.name, path)


def run(folder, command):
    state = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(state, data)
        return data
    data = json.loads(state.read_text(encoding="utf-8")) if state.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(state, data)
    return output
STATE = "open-pantry.json"

def handle(data, action, *args):
    if action == "shopping":
        return {key: target-count for key, (count, target) in sorted(data.items()) if count < target}
    if action == "stock" and len(args) == 3 and min(int(args[1]), int(args[2])) >= 0:
        data[args[0]] = [int(args[1]), int(args[2])]
    elif action == "use" and len(args) == 2 and args[0] in data and 0 < int(args[1]) <= data[args[0]][0]:
        data[args[0]][0] -= int(args[1])
    else:
        raise ValueError("invalid operation")
    return data[args[0]]


if __name__ == "__main__":
    print("open-pantry")
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError) as error:
            print("Check input or local data:", type(error).__name__)
