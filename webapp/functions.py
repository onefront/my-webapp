from pathlib import Path

# Always resolve path relative to this file
BASE_DIR = Path(__file__).parent
FILEPATH = BASE_DIR / "todos.txt"


def get_todos():
    """Read todos from file"""
    if not FILEPATH.exists():
        FILEPATH.write_text("")

    return FILEPATH.read_text().splitlines(keepends=True)


def write_todos(todos):
    """Write todos to file"""
    FILEPATH.write_text("".join(todos))
