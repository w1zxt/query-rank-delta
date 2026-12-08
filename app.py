"""Изменение поисковых позиций."""
import argparse
import json
from pathlib import Path



def analyze(data):
    old, new = data["before"], data["after"]
    result = []
    for query in sorted(old.keys() | new.keys()):
        previous, current = old.get(query), new.get(query)
        change = previous - current if query in old and query in new else None
        result.append(dict(query=query, previous=previous, current=current, gain=change))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Путь к файлу JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        result = analyze(data)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(2, f"Ошибка входных данных: {exc}\n")
    if isinstance(result, str):
        print(result, end="" if result.endswith("\n") else "\n")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
