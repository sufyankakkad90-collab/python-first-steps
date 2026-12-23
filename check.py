"""Marks the exercises. Run: python check.py   or   python check.py 3"""
import os
import pathlib
import subprocess
import sys

# Each test is (what the user types, the last line the program should print).
TESTS = {
    1: [([], "I like Dubai")],
    2: [([], "15")],
    3: [([], "DataType")],
    4: [([], "50.0")],
    5: [(["Sara"], "Hello Sara"), (["Omar"], "Hello Omar")],
    6: [(["2", "3"], "5"), (["10", "-4"], "6")],
    7: [(["60"], "Pass"), (["59"], "Try again"), (["95"], "Pass")],
    8: [(["red"], "Stop"), (["yellow"], "Slow down"),
        (["green"], "Go"), (["blue"], "Unknown")],
}
FOLDER = pathlib.Path(__file__).resolve().parent / "exercises"


def is_empty(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return all(not s.strip() or s.strip().startswith("#") for s in lines)


def run_test(path, typed, expected):
    """Return an empty string if the test passes, or a message if it fails."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    try:
        result = subprocess.run(
            [sys.executable, str(path)], input="\n".join(typed) + "\n",
            capture_output=True, encoding="utf-8", timeout=5, env=env)
    except subprocess.TimeoutExpired:
        return "The program took too long."
    if result.returncode != 0:
        errors = result.stderr.strip().splitlines() or ["unknown error"]
        return "Python error: " + errors[-1]
    lines = result.stdout.strip().splitlines()
    last = lines[-1].strip() if lines else ""
    # Input questions stay on the same line as the answer, so check the end.
    ok = last.endswith(expected) if typed else last == expected
    if ok:
        return ""
    when = f" when the user types {', '.join(typed)}" if typed else ""
    return f"Expected '{expected}'{when}, but the last line was '{last}'"


def main():
    if len(sys.argv) > 1:
        if not sys.argv[1].isdigit() or int(sys.argv[1]) not in TESTS:
            print(f"Choose an exercise from 1 to {len(TESTS)}.")
            return 2
        numbers = [int(sys.argv[1])]
    else:
        numbers = list(TESTS)
    passed = 0
    for number in numbers:
        found = list(FOLDER.glob(f"{number:02d}_*.py"))
        if not found:
            print(f"Exercise {number}: file not found")
            continue
        if is_empty(found[0]):
            print(f"Exercise {number}: not started")
            continue
        problem = ""
        for typed, expected in TESTS[number]:
            problem = run_test(found[0], typed, expected)
            if problem:
                break
        if problem:
            print(f"Exercise {number}: not yet. {problem}")
        else:
            print(f"Exercise {number}: correct")
            passed += 1
    print(f"\nScore: {passed} out of {len(numbers)}")
    return 0 if passed == len(numbers) else 1


if __name__ == "__main__":
    sys.exit(main())
