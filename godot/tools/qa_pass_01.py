# QA pass 1: grammar, story-consistency and fact fixes found in the review of build 1.0.
# Each entry: (path, old, new, note). `path` is "<file>:<json/path>" as in the review dump,
# e.g. "game:rooms/hall/hotspots/3/ko". `old` must occur exactly once in that string; it is
# replaced by `new`. Applied in place to data/game.json and data/slice01.json; writes
# docs/qa_pass_01_changes.md (before/after). Run from godot/:  python3 -I tools/qa_pass_01.py
# Re-running is safe: an entry whose `new` text is already present is skipped.
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = {"game": "data/game.json", "slice01": "data/slice01.json"}

E = [
]


def _get(doc, parts):
    o = doc
    for p in parts[:-1]:
        o = o[int(p)] if isinstance(o, list) else o[p]
    return o, (int(parts[-1]) if isinstance(o, list) else parts[-1])


def main():
    docs = {k: json.load(open(os.path.join(ROOT, v), encoding="utf-8")) for k, v in FILES.items()}
    done, skipped, failed = [], [], []
    for path, old, new, note in E:
        fkey, jpath = path.split(":", 1)
        try:
            parent, key = _get(docs[fkey], jpath.split("/"))
            cur = parent[key]
        except (KeyError, IndexError, ValueError) as e:
            failed.append((path, f"bad path ({e})")); continue
        if old == "" or cur.count(old) != 1:
            if new and new in cur and old not in cur:
                skipped.append(path); continue
            failed.append((path, f"old text found {cur.count(old) if old else 0} times")); continue
        parent[key] = cur.replace(old, new)
        done.append((path, cur, parent[key], note))
    if failed:
        for p, why in failed: print("FAIL", p, why)
        sys.exit(1)
    for k, v in FILES.items():
        with open(os.path.join(ROOT, v), "w", encoding="utf-8") as f:
            json.dump(docs[k], f, ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(ROOT), "docs", "qa_pass_01_changes.md"), "w", encoding="utf-8") as f:
        f.write("# 점검 1차: 고친 문장 목록 (전 → 후)\n\n")
        for path, before, after, note in done:
            f.write(f"- `{path}` · {note}\n  - 전: {before}\n  - 후: {after}\n\n")
    print(f"applied {len(done)}, already applied {len(skipped)}")


if __name__ == "__main__":
    main()
