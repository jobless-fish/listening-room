# Feedback pass 2 (playtest notes on the opening): the first tape was too slow, its door sound should come
# from the recorded sounds and sound like tape, and items should be used by the player, not by the game.
#  1. The first tape (slice01.json) is retimed from 152 s to 82 s: the lines keep their order but the long
#     silences between them go. The transcript stamps, the two marked sounds, the gate and every text that
#     names a time on that tape (hints, evidence cards, the dream's rewind station) move with it.
#     tools/make_audio.py --tapes renders the matching audio (TAPE1_* there).
#  2. The front door: Beth's key is under the mat (a new "mat" hotspot); the player picks it up, uses it on
#     the door, and walks in with a third click. Nothing opens or moves on its own.
#  3. Rose's recorder (attic) is no longer played the moment it is found: the player takes it down to
#     Dana's deck in the living room and uses it there to start the restore.
#  4. Pete's copy (study) is laid next to the originals by using it on the MEDICAL cabinet; the first click
#     on the cabinet only opens the folder.
# Every step sets values or finds what it changes by content, so running it twice changes nothing.
# Run from godot/:  python3 -I tools/feedback_pass_02.py
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = {"game": "data/game.json", "slice01": "data/slice01.json"}

def say(who, en, ko):
    return {"say": {"who": who, "en": en, "ko": ko}}

# ------------------------------------------------------------------ 1. the first tape
# (start, end) of each spoken cue, in the order of slice01 audio.cues
CUES = [(0.0, 3.8), (5.0, 9.2), (10.0, 16.2), (17.0, 23.2), (24.0, 27.8), (33.5, 36.1),
        (37.0, 41.7), (43.0, 47.9), (52.0, 55.6), (57.0, 59.7), (61.0, 66.3), (67.0, 70.4)]
STAMPS = ["00:00", "00:05", "00:10", "00:17", "00:24", "00:29", "00:37", "00:43", "00:52", "00:57", "01:01", "01:07"]
GATE = 60.0
DOOR = {"time": 30.6, "window": 1.8, "label": "door"}      # creak from 29.0, the slam at about 30.9
CLICK = {"time": 49.5, "window": 1.2}

# texts that name a time on the first tape: (file, old, new, how many strings must contain `old`)
TEXT = [
    ("slice01", "01:42", "00:49", 4), ("slice01", "01:40", "00:48", 2), ("slice01", "02:00", "01:00", 2),
    ("slice01", "[door creaks]", "[a door creaks, then bangs shut]", 1),
    ("slice01", "[문이 삐걱거림]", "[문이 삐걱이다가 쾅 닫힘]", 1),
    ("slice01", "The creak. Dana already noted it", "The door. Dana already noted it", 1),
    ("slice01", "삐걱거림. 다나가 이미", "문소리. 다나가 이미", 1),
    ("game", "01:40", "00:48", 4), ("game", "01:42", "00:49", 6), ("game", "01:50", "00:57", 1),
    ("game", "1분 42초", "49초", 4), ("game", "1분 50초", "57초", 1),
    ("game", "a minute forty-two", "forty-nine seconds", 1),
    ("game", "The counter says three minutes ten.", "The counter says two minutes ten.", 1),
    ("game", "카운터는 3분 10초.", "카운터는 2분 10초.", 1),
    # 2. Beth left the key under the mat (it was mailed in the opening, but found under the mat at the door)
    ("game", "Beth, Richard Marlow's niece, mailed me the key.", "Beth, Richard Marlow's niece, wrote that she'd left a key under the mat.", 1),
    ("game", "People who mail you a key never do.", "People who leave you a key never do.", 1),
    ("game", "리처드 말로의 조카 베스가 열쇠를 우편으로 보내 줬다.", "리처드 말로의 조카 베스가 매트 밑에 열쇠를 두었다고 편지를 보냈다.", 1),
    ("game", "열쇠를 우편으로 부치는 사람들은 늘 그 말을 빼먹는다.", "열쇠를 남겨 두는 사람들은 늘 그 말을 빼먹는다.", 1),
    ("game", "Locked. None of the keys on Beth's ring fit.", "Locked. Beth's key doesn't fit this one.", 1),
    ("game", "잠겨 있다. 베스가 보낸 열쇠 꾸러미에는 맞는 열쇠가 없다.", "잠겨 있다. 베스가 두고 간 열쇠는 이 문에 맞지 않는다.", 1),
]

def _strings(o, fn):
    """call fn on every string leaf; fn returns the new string"""
    if isinstance(o, dict):
        for k in o:
            if isinstance(o[k], str): o[k] = fn(o[k])
            else: _strings(o[k], fn)
    elif isinstance(o, list):
        for i in range(len(o)):
            if isinstance(o[i], str): o[i] = fn(o[i])
            else: _strings(o[i], fn)

def texts(docs, log):
    for fkey, old, new, count in TEXT:
        hits = []
        _strings(docs[fkey], lambda s: (hits.append(s), s)[1] if old in s else s)
        if not hits:
            done = []
            _strings(docs[fkey], lambda s: (done.append(s), s)[1] if new in s else s)
            if not done:
                sys.exit(f"FAIL {fkey}: neither {old!r} nor {new!r} found")
            continue
        if len(hits) != count:
            sys.exit(f"FAIL {fkey}: {old!r} in {len(hits)} strings, expected {count}")
        _strings(docs[fkey], lambda s: s.replace(old, new))
        log.append(f"{fkey}: '{old}' → '{new}' ({count})")

def tape(s, log):
    a = s["audio"]
    assert len(a["cues"]) == len(CUES) and len(s["transcript"]) == len(STAMPS)
    for c, (st, en) in zip(a["cues"], CUES):
        c["start"], c["end"] = st, en
    for e, stamp in zip(s["transcript"], STAMPS):
        e["time"] = stamp
    a["gate_time"] = GATE
    known = [h for h in a["hidden_sounds"] if h.get("known")][0]
    known.update(DOOR)
    hidden = [h for h in a["hidden_sounds"] if not h.get("known")][0]
    hidden.update(CLICK)
    log.append("첫 테이프 시간표: 152초 → 82초 (줄 사이 정적 6~14초 → 1~2초), 게이트 02:00 → 01:00, 문소리 00:58 → 00:29, 딸깍 소리 01:42 → 00:49")

# ------------------------------------------------------------------ 2-4. items the player uses
def _hot(g, room, hid):
    for h in g["rooms"][room]["hotspots"]:
        if h["id"] == hid: return h
    return None

def items(g, log):
    g["items"]["house_key"] = {"en": "Front door key", "ko": "현관 열쇠", "icon": "keys",
                               "desc_en": "Beth's key, from under the mat. Cold as the porch.",
                               "desc_ko": "베스가 매트 밑에 두고 간 열쇠. 현관만큼 차갑다."}
    ext = g["rooms"]["ext"]
    door = _hot(g, "ext", "door_front")
    door["do"] = [
        {"if": "door_opened", "then": [{"sfx": "door_open"}, {"go": "hall"}]},
        {"if": "item:house_key", "then": [
            {"sfx": "key_lock"}, {"take": "house_key"}, {"flag": "door_opened"}, {"sfx": "door_open_slow", "db": -4.0},
            say("look", "The lock is stiff, then it gives. The door swings in on a dark hall and the smell of shut rooms.",
                "자물쇠가 뻑뻑하게 버티다가 돌아간다. 문이 안쪽으로 열린다. 어두운 복도, 오래 닫혀 있던 방 냄새.")]},
        {"if": "key_found", "then": [{"sfx": "locked"},
            say("narr", "Locked. I have the key from under the mat.", "잠겨 있다. 매트 밑에서 찾은 열쇠가 있다.")]},
        {"else": [{"sfx": "locked"},
            say("narr", "Locked. Beth wrote that she'd left the key under the mat.", "잠겨 있다. 베스는 열쇠를 매트 밑에 두었다고 했다.")]},
    ]
    if _hot(g, "ext", "mat") is None:
        ext["hotspots"].insert(ext["hotspots"].index(door) + 1, {"id": "mat"})
    mat = _hot(g, "ext", "mat")
    mat.update({"label_en": "Doormat", "label_ko": "현관 매트", "rect": [452, 566, 172, 40], "do": [
        {"if": "key_found", "then": [
            say("look", "WELCOME, in letters worn almost smooth. Nobody here has meant it in years.",
                "WELCOME. 글자가 거의 닳아 매끈해졌다. 이 집에서 그 말을 진심으로 한 사람은 몇 년째 없다.")]},
        {"else": [{"closeup": "cu_c01_key_mat"},
            say("look", "Under the corner of the mat, a brass key, cold to the touch. The mat says WELCOME in letters worn almost smooth. Nobody here has meant it in years.",
                "매트 귀퉁이 밑에 놋쇠 열쇠. 만져 보니 차갑다. 매트에는 WELCOME이라고 적혀 있는데, 글자가 거의 닳아 매끈해졌다. 이 집에서 그 말을 진심으로 한 사람은 몇 년째 없다."),
            {"give": "house_key"}, {"flag": "key_found"}]},
    ]})
    g["objectives"]["obj_enter"]["hints"] = [
        ["The front door is locked. Beth left a key.", "현관문은 잠겨 있다. 베스가 열쇠를 두고 갔다."],
        ["Look under the doormat.", "현관 매트 밑을 봐."],
        ["Click the key in the inventory to pick it up, then click the front door. Click the door again to go in.",
         "소지품에서 열쇠를 클릭해 들고 현관문을 클릭. 문을 한 번 더 클릭하면 들어간다."],
        ["Dana's box is in the living room, off the hall.", "다나의 상자는 복도 옆 거실에 있다."]]
    log.append("현관: 매트 핫스팟 추가, 열쇠를 직접 들고 문에 써야 열림, 들어가는 건 한 번 더 클릭 (자동으로 열리고 넘어가던 것 제거)")

    # 3. Rose's recorder: found in the attic, used on Dana's deck downstairs
    tin = _hot(g, "attic", "tin_sewing")
    steps = tin["do"][1]["else"]
    steps[:] = [st for st in steps if "restore" not in st and st.get("seq") != "rose_speaks"]
    if not any(st.get("objective") == "obj_r3" for st in steps):
        steps.append(say("narr", "Dana's deck downstairs has a speed wheel and a hiss filter. That's where I'll do it.",
                         "아래층 다나의 덱에는 속도 휠과 히스 필터가 있다. 거기서 하자."))
        steps.append({"objective": "obj_r3"})
    g["objectives"]["obj_r3"] = {"en": "Restore Rose's tape on Dana's deck.", "ko": "다나의 덱으로 로즈의 테이프를 복원한다.", "hints": [
        ["Rose's recorder can play it, but the tape is warped. Dana's deck has a speed wheel and a hiss filter.",
         "로즈의 녹음기로 틀 수는 있지만 테이프가 늘어졌다. 다나의 덱에는 속도 휠과 히스 필터가 있다."],
        ["Downstairs, in the living room: Dana's box and deck.", "아래층 거실, 다나의 상자와 덱."],
        ["Click the recorder in the inventory to pick it up, then click Dana's box and deck.", "소지품에서 녹음기를 클릭해 들고, 다나의 상자와 덱을 클릭."]]}
    desk = _hot(g, "living", "coffee_table_desk")
    if not any(st.get("if") == "item:recorder" for st in desk["do"]):
        desk["do"].insert(0, {"if": "item:recorder", "then": [
            {"sfx": "deck_button"},
            say("narr", "I run Rose's recorder into Dana's deck. The recorder plays; the deck's speed wheel and hiss filter do the rest.",
                "로즈의 녹음기를 다나의 덱에 물린다. 재생은 녹음기로 하고, 속도 휠과 히스 필터는 덱 것을 쓴다."),
            {"take": "recorder"}, {"restore": "r3"}, {"seq": "rose_speaks"}]})
    log.append("다락방 녹음기: 찾자마자 복원이 시작되던 것을, 녹음기를 들고 거실의 다나 덱에 써야 시작되도록 변경 (목표 obj_r3 추가)")

    # 4. Pete's copy against the originals in the MEDICAL cabinet
    cab = _hot(g, "study", "cabinet_medical")
    d = cab["do"]
    if not any(st.get("if") == "item:forged_copy" for st in d):
        assert d[-1] == {"puzzle": "p6"}, d[-1]
        d.pop()
        d[1]["then"].append(say("narr", "The originals are here. I'll lay Pete's copy next to them.", "원본은 여기 있다. 피트의 사본을 옆에 놓고 비교해 보자."))
        d.append({"if": "item:forged_copy", "then": [{"puzzle": "p6"}]})
        d.append({"else": [say("look", "The ROSE folder: the clinic letter and the clipping. To compare, I need Pete's copy out next to them.",
                               "로즈(ROSE) 폴더: 클리닉 편지와 신문 스크랩. 비교하려면 피트의 사본을 꺼내 옆에 놓아야 한다.")]})
    hints = g["objectives"]["obj_cabinet"]["hints"]
    if len(hints) == 2:
        hints.append(["Pick up Pete's copy in the inventory and click the cabinet.", "소지품에서 피트의 사본을 들고 캐비닛을 클릭."])
    log.append("서재 캐비닛: 첫 클릭은 폴더만 열고, 피트의 사본을 들고 캐비닛에 써야 비교(P6)가 시작되도록 변경")

def main():
    docs = {k: json.load(open(os.path.join(ROOT, v), encoding="utf-8")) for k, v in FILES.items()}
    log = []
    tape(docs["slice01"], log)
    texts(docs, log)
    items(docs["game"], log)
    for k, v in FILES.items():
        with open(os.path.join(ROOT, v), "w", encoding="utf-8") as f:
            json.dump(docs[k], f, ensure_ascii=False, indent=1)
    for line in log: print("-", line)

if __name__ == "__main__":
    main()
