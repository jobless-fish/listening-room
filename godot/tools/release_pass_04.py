# Release pass 4: what a public 1.0 needs, plus the fixes from the last read-through.
#  A. The end card names who made the game and points at the full credits on the title screen.
#  (B. story and readability fixes are added below as they are agreed.)
# Every step sets values, so running it twice changes nothing.
# Run from godot/:  python3 -I tools/release_pass_04.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
GAME = os.path.join(ROOT, "data", "game.json")
SLICE = os.path.join(ROOT, "data", "slice01.json")

def load(p):
    return json.load(open(p, encoding="utf-8"))

def dump(p, d):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

# ================================================================== A. end card
END_EN = "THE LISTENING ROOM\n\nWhat's written down. What isn't.\n\nmade by jobless-fish\n\n(end of game · full credits on the title screen)"
END_KO = "더 리스닝 룸 (THE LISTENING ROOM)\n\n적힌 것. 적히지 않은 것.\n\n만든 사람 · jobless-fish\n\n(게임 끝 · 전체 크레딧은 타이틀 화면의 '만든 사람들'에서)"

def pass_a(game, slc):
    for st in game["sequences"]["credits"]:
        if "end" in st:
            st["end"]["en"] = END_EN
            st["end"]["ko"] = END_KO

# ================================================================== main
if __name__ == "__main__":
    game = load(GAME); slc = load(SLICE)
    for name in ("pass_a", "pass_b", "pass_c", "pass_d"):
        if name in globals():
            globals()[name](game, slc)
    dump(GAME, game)
    dump(SLICE, slc)
    print("release pass 4 applied")
