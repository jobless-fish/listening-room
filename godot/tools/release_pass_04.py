# Release pass 4: what a public 1.0 needs, plus the fixes from the last read-through.
#  A. The end card names who made the game and points at the full credits on the title screen.
#  B. A read-through as a 14-year-old who has never played a puzzle game: plain Korean for the words that
#     stop a young reader (potluck, rafter, moonrise, punch, hatch, letterhead, deck...), puzzle text that
#     says what to look at, and objectives that name the thing to click.
#  C. Story read-through: the coroner's ruling, what the producer can know when, "she did not know",
#     why Rose got into Jace's car, the epilogue before the house changes hands, and smaller slips.
# Every step sets values, so running it twice changes nothing.
# Run from godot/:  python3 -I tools/release_pass_04.py
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
GAME = os.path.join(ROOT, "data", "game.json")
SLICE = os.path.join(ROOT, "data", "slice01.json")

def load(p):
    return json.load(open(p, encoding="utf-8"))

def at(root, path):
    """root['a'][3]['b'] from 'a[3].b'."""
    cur = root
    for part in re.findall(r"[^.\[\]]+|\[\d+\]", path):
        cur = cur[int(part[1:-1])] if part.startswith("[") else cur[part]
    return cur

def line(root, path, en=None, ko=None):
    """Set the text of a say step (or of any {en, ko} dict) at path."""
    n = at(root, path)
    if "say" in n:
        n = n["say"]
    if en is not None:
        n["en"] = en
    if ko is not None:
        n["ko"] = ko

def sub_in(root, path, key, old, new):
    """Replace a piece of one string, once; does nothing when it is already done."""
    n = at(root, path)
    if "say" in n and key in ("en", "ko"):
        n = n["say"]
    if new in n[key]:
        return
    assert old in n[key], (path, key, old)
    n[key] = n[key].replace(old, new, 1)

def say(who, en, ko):
    return {"say": {"who": who, "en": en, "ko": ko}}

def _strings(o):
    """Every string in the tree with a setter, so Korean words can be swapped wherever they turn up."""
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                yield v, (lambda val, o=o, k=k: o.__setitem__(k, val))
            else:
                yield from _strings(v)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                yield v, (lambda val, o=o, i=i: o.__setitem__(i, val))
            else:
                yield from _strings(v)

HANGUL = re.compile(r"[\uac00-\ud7a3]")

def ko_everywhere(root, old, new):
    """Swap a Korean phrase in every Korean string. English never contains Hangul, so it is left alone."""
    n = 0
    for s, put in list(_strings(root)):
        if HANGUL.search(s) and old in s and new not in s:
            put(s.replace(old, new)); n += 1
    return n

def insert_once(seq, index, step, key_text):
    """Insert a step unless a step with that text is already in the list."""
    if any(key_text in json.dumps(x, ensure_ascii=False) for x in seq):
        return
    seq.insert(index, step)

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

# ================================================================== B. a young reader
def pass_b(g, slc):
    R, S, O = g["rooms"], g["sequences"], g["objectives"]
    # --- objectives that name the thing to click
    O["obj_pete"]["en"] = "Call Pete Lund, who wrote the story. Dana's box should have his number."
    O["obj_pete"]["ko"] = "기사를 쓴 피트 룬드에게 전화한다. 번호는 다나의 상자에 있을 거다."
    O["obj_kitchen"]["en"] = "When and where was it copied? Check the kitchen drawer."
    O["obj_kitchen"]["ko"] = "언제, 어디서 복사했을까? 부엌 서랍을 뒤져 본다."
    O["obj_kitchen"]["hints"][1] = ["The kitchen is off the living room. It's open now.", "부엌은 거실 옆이다. 이제 들어갈 수 있다."]
    O["obj_edit"]["en"] = "In the living room, sit at Dana's box and deck. Cut the broadcast."
    O["obj_edit"]["ko"] = "거실, 다나의 상자와 테이프 덱 앞에 앉아 방송을 편집한다."
    hs = O["obj_study"]["hints"]
    if len(hs) < 2:
        hs.append(["Click the study door and choose to spend the night here.", "서재 문을 누르고 '여기서 밤을 보낸다'를 고르면 밤이 지나간다."])
    # restore (P4): words a young player knows
    rh = O["obj_restore"]["hints"]
    rh[0] = ["The wobble speeds up and slows down. Chase it with the mouse wheel.", "흔들림이 빨라졌다 느려졌다 해. 마우스 휠로 쫓아가 봐."]
    rh[1] = ["Too little noise cut and the words stay buried. Too much and they go dull. Find the middle.", "잡음을 너무 조금 줄이면 말이 묻히고, 너무 많이 줄이면 먹먹해져. 가운데쯤을 찾아."]
    rh[2] = [rh[2][0], "'잡음 줄이기'를 가운데보다 조금 오른쪽에 둬. 선명도가 빨간 선을 넘을 때까지. 그다음엔 속도만 조금씩 움직여서, 바늘이 초록 칸에 머무는 동안 아래 막대가 다 차게 해. 구간은 셋이야."]
    line(R, "living.hotspots[0].do[0].then[1]", ko="로즈의 녹음기를 다나의 테이프 덱(재생기)에 연결한다. 재생은 녹음기로 하고, 속도 바퀴와 잡음 필터는 덱 것을 쓴다.")
    line(R, "attic.hotspots[2].do[1].else[9]", ko="아래층 다나의 테이프 덱에는 속도 바퀴와 잡음 필터가 있다. 거기서 하자.")
    # the hall phone says where the number is
    ph = R["hall"]["hotspots"][7]["do"]
    if not any(st.get("if") == "c1_verified&!got_pete_card" for st in ph):
        ph.insert(2, {"if": "c1_verified&!got_pete_card", "then": [{"sfx": "phone_lift"}, say("look",
            "I need to call Pete Lund. I don't have his number. Dana would have written it down somewhere. Her box first.",
            "피트 룬드에게 걸어야 한다. 그런데 번호를 모른다. 다나라면 어딘가 적어 뒀을 거다. 그녀의 상자부터.")]})
    # the note on Dana's box: say the box opens again, and move the objective on
    then = R["living"]["hotspots"][0]["do"][8]["then"]
    if not any(st.get("objective") == "obj_desk" for st in then):
        then.append({"objective": "obj_desk"})
        then.append(say("narr", "Tape one first. Open the box again.", "테이프 1번부터. 상자를 한 번 더 열자."))
    # ch2: "not yet" says where to come back to
    line(S, "ch2_close[1].choice.options[1].do[0]",
         en="Not yet. The house isn't done with me, and I'm not done with it. When I'm ready, I'll come back to the study door.",
         ko="아직은 아니다. 이 집도 나도, 아직 볼일이 남았다. 준비되면 서재 문 앞으로 돌아오자.")
    # P5: a wrong pairing doesn't mean the line is useless; times are 24-hour
    g["bills"]["d_phone_bill"]["wrong"]["say"]["en"] = "This line can't confirm that claim. Think back to the date and time Rose gave."
    g["bills"]["d_phone_bill"]["wrong"]["say"]["ko"] = "이 줄로는 이 주장을 확인할 수 없다. 로즈가 말한 날짜와 시각을 다시 떠올려 보자."
    sk = g["bills"]["d_phone_bill"]["sub_ko"]
    if "24시간제" not in sk:
        g["bills"]["d_phone_bill"]["sub_ko"] = sk + "   ※ 시각은 24시간제 (19:10 = 저녁 7시 10분)"
    # P6: what a letterhead is, and why two identical signatures are the giveaway
    p6 = g["puzzles"]["p6"]
    p6["fields"]["d_forged:copy_border"] = ["The letterhead (the clinic's name at the top)", "맨 위 클리닉 이름 칸(레터헤드)"]
    p6["inspect"][0]["ko"] = "클리닉 이름이 인쇄된 맨 윗부분 둘레에 옅은 회색 네모 자국이 있다. 진짜 편지에서 이 부분만 오려 붙인 뒤 복사기에 올리면 이런 가장자리 자국이 남는다."
    p6["inspect"][0]["short_ko"] = "오려 붙인 클리닉 이름 칸"
    p6["hints"][2] = ["Two signatures. A real hand never signs exactly the same way twice. If two signatures four years apart match line for line, someone traced one.",
                      "서명이 두 개야. 사람이 손으로 하는 서명은 매번 조금씩 달라. 4년이나 떨어진 두 서명이 선 하나까지 똑같다면? 누군가 대고 베낀 거야.", "A2"]
    p6["hints"][3] = ["Look at the edges of the copy, not just the words: the clinic's name at the top. See the square mark around it? Select it and INSPECT.",
                      "글자만 보지 말고 사본 맨 위, 클리닉 이름 칸의 가장자리를 봐. 네모난 자국이 보이지? 그걸 골라 조사해.", "A3"]
    p6["hints"][6] = ["Select the letterhead (the clinic's name at the top of the copy) and INSPECT it.", "사본 맨 위 '클리닉 이름 칸(레터헤드)'을 골라 조사해.", "A3"]
    sub_in(p6, "solve[0]", "ko", "진짜 레터헤드를 종이에 붙이고", "진짜 편지에서 클리닉 이름 칸을 오려 종이에 붙이고")
    sub_in(R, "study.hotspots[1].do[1].then[1]", "ko", "인쇄된 레터헤드가 있는 편지 한 통", "클리닉 이름이 인쇄된 편지지에 쓴 편지 한 통")
    g["evidence"]["ev_forgery"][1] = g["evidence"]["ev_forgery"][1].replace("붙여 넣은 레터헤드", "오려 붙인 클리닉 이름 칸")
    # P7: the last hint names r and g; the defects are called the same thing everywhere
    g["puzzles"]["p7"]["hints"][2] = ["The other two are r and g. The r sits a little high; the g has lost its tail and looks like a q.",
                                      "남은 둘은 r과 g야. r은 다른 글자보다 살짝 떠 있고, g는 아래 꼬리가 잘려 q처럼 보여."]
    g["evidence"]["ev_typewriter"] = ["K1b: typed on the Royal in Richard's study (clogged e, raised r, tailless g)",
                                      "K1b: 리처드 서재의 로열 타자기로 침 (구멍이 막힌 e, 위로 뜬 r, 꼬리가 잘린 g)"]
    # P8: one way of writing the time
    cards = g["timelines"]["p8"]["cards"]
    cards[1]["en"] = "The 21:15 to Dayton leaves, Rose's seat empty"
    cards[1]["ko"] = "21:15 데이턴행 버스 출발, 로즈 자리는 빈 채"
    cards[2]["en"] = "Helen leaves the church supper · 21:30 (half past nine)"
    cards[2]["ko"] = "헬렌이 교회 저녁 모임을 떠남 · 21:30 (밤 9시 반)"
    cards[3]["en"] = "Helen reaches the lake · 21:30 + a 12-minute drive"
    cards[3]["ko"] = "헬렌이 호수에 도착 · 21:30 + 차로 12분"
    cards[4]["en"] = "The moon rises · 20:05 (8:05 p.m.)"
    cards[4]["ko"] = "달이 뜸 · 20:05 (저녁 8시 5분)"
    # P12: the recorder can still go on the desk; the goal says to save the hardest evidence
    iv = g["interview"]
    insert_once(iv["opening"]["a_reply"], len(iv["opening"]["a_reply"]), say("narr",
        "Her eyes go to my pocket. Nobody tells the real story to a recorder they can't see.",
        "그녀의 눈이 내 주머니 쪽으로 간다. 녹음기가 어디 있는지도 모르는 상대에게 진짜 이야기를 할 사람은 없다."), "Her eyes go to my pocket")
    iv["recorder_late"] = {"en": "Take the recorder out and set it on the desk.", "ko": "녹음기를 꺼내 책상 위에 올려 둔다.",
                           "lines": [say("look", "She notices.", "그녀가 알아차린다."), {"wait": 0.6}, say("helen", "Thank you.", "고마워요.")]}
    g["goals"]["p12"] = ["GOAL: get Helen to tell what happened that night, in her own words. Put things to her one at a time. Save the hardest evidence until she has opened up; push too hard and she stops talking.",
                         "목표: 헬렌이 그날 밤 일을 자기 입으로 말하게 한다. 말과 증거를 하나씩 내민다. 가장 아픈 증거는 그녀가 마음을 연 뒤에. 너무 몰아붙이면 입을 닫는다."]
    # P13: why the bus ticket matters; the goal says what a complete reel is
    seg = g["broadcast"]["segments"][4]
    seg["note_en"] = "Helen meant to put Rose on a bus. The bill, the depot, the stub. Leave it out and Helen is just a monster."
    seg["note_ko"] = "헬렌은 로즈를 버스에 태워 보내려 했다. 통화 내역서, 터미널, 표 쪼가리. 이게 빠지면 헬렌은 그냥 괴물이 된다."
    g["goals"]["p13"] = ["GOAL: build the 24 minutes that go out. Click a segment to put it on the reel, again to take it off. Using only verified (✓) material, tell what happened that night from start to finish. Then AIR IT.",
                         "목표: 내보낼 24분을 짠다. 세그먼트(방송 조각)를 누르면 릴에 오르고, 다시 누르면 내려온다. 확인된(✓) 것만으로, 그날 밤에 무슨 일이 있었는지 처음부터 끝까지 설명되게. 다 되면 '방송한다'."]
    line(g["broadcast"], "intro[0]", ko="26분. 그중 2분은 방송국 안내와 뉴스 몫이다. 세그먼트(방송 조각)는 최대 6개. 릴(방송용 테이프)에 무엇을 올리느냐가 곧 내 주장이 된다.")
    line(g["broadcast"], "intro[1]",
         en="The station lawyer flagged the boathouse tape. Rose secretly recorded people who didn't know. After this fall's court ruling, just airing a secretly recorded conversation can get you sued. If it goes on the reel, I say on air how it was recorded.",
         ko="방송국 변호사가 보트하우스 테이프에 경고를 붙였다. 로즈는 자기가 녹음되는 줄 모르는 사람들을 몰래 녹음했다. 올가을 법원 판결대로라면, 몰래 녹음된 대화를 방송하기만 해도 소송을 당할 수 있다. 릴에 올린다면, 어떻게 녹음된 건지 방송에서 밝혀야 한다.")
    # endings other than the full one say how to try again
    for name, idx_after in (("end_tidy", "The deck clicks off. The room is still cold."), ("end_voices", "The deck clicks off.")):
        seq = S[name]
        i = next(k for k, st in enumerate(seq) if st.get("say", {}).get("en") == idx_after)
        insert_once(seq, i + 1, say("look", "There is another ending. Choose Chapter 5 under CHAPTERS on the title screen to cut the broadcast again.",
                                    "다른 결말도 있다. 타이틀 화면의 '장 선택'에서 5장을 고르면 방송을 다시 짤 수 있다."), "There is another ending")
    # the family tree: Jace is younger than Rose
    g["people"][4]["role_en"] = "Helen's son. 19 in 1991. Rose's younger stepbrother, Lily's older one."
    g["people"][4]["role_ko"] = "헬렌의 아들. 1991년 19살. 로즈에게는 의붓남동생, 릴리에게는 의붓오빠."
    g["people"][3]["role_ko"] = "리처드의 조카. 리처드 대신 집 일을 처리할 권한(위임장)이 있다."
    # --- words: first-time glosses and plain swaps (Korean only)
    line(g["tapes"], "dana2.lines[1]", ko="그날 밤 헬렌은 교회 저녁 모임에 있었어요. 다들 음식을 한 가지씩 싸 오는 모임이요. 확실해요. 고구마 요리가 나온 그 모임이었거든요. 와인을 두 잔 마셨고, 두 번째 잔이랑 같이 알약을 하나 삼켰어요. 교회에선 절대 안 마시는 사람인데.")
    for old, new in (("캐서롤", "고구마 요리"), ("교회 포틀럭", "교회 저녁 모임"), ("포틀럭 모임", "교회 저녁 모임"), ("포틀럭", "교회 저녁 모임"),
                     ("서까래", "천장 기둥"), ("월출 시각", "달 뜨는 시각"), ("월출 오후", "달 뜸 오후"),
                     ("천장 해치와 끈 고리", "천장 다락문과 거기 달린 끈 고리"), ("해치에는 긴 물건이 필요해", "다락문 끈에는 긴 물건이 필요해"), ("해치", "다락문"),
                     ("다나의 덱", "다나의 테이프 덱"), ("다나의 상자와 덱", "다나의 상자와 테이프 덱"),
                     ("속도 휠과 히스 필터", "속도 바퀴와 잡음 필터"), ("보안관보", "보안관 대원"), ("카운티 직인", "카운티 도장"), ("먹지 사본들", "먹지로 뜬 복사본들"),
                     ("헤드라이트 어셈블리", "헤드라이트 통째 교체"), ("앞 펜더", "앞 펜더(바퀴 덮개)"), ("흰색 에스코트에", "흰색 에스코트 승용차에")):
        ko_everywhere(g, old, new)
    for old, new in (("고구마 요리이 ", "고구마 요리가 "), ("고구마 요리을 ", "고구마 요리를 "), ("다락문가 ", "다락문이 "), ("다락문를 ", "다락문을 "),
                     ("천장 기둥가 ", "천장 기둥이 "), ("천장 기둥를 ", "천장 기둥을 ")):   # particles after a swapped word
        ko_everywhere(g, old, new)
    line(R, "dock.hotspots[2].do[0].then[0]", ko="그날 달이 뜬 시각은 저녁 8시 5분. 헬렌이 왔을 땐 달이 이미 나무 위에서 그녀의 얼굴을 비추고 있었다. 헬렌은 그 달빛 속에 2시간을 서 있었다.")
    R["boathouse"]["hotspots"][3]["label_ko"] = "연감 한 장 (해·달 뜨는 시각표)"
    sub_in(R, "boathouse.enter_once[0]", "ko", "갈색으로 바래고 말려 올라간 연감 한 장.", "갈색으로 바래고 말려 올라간 연감 한 장. 해와 달이 뜨는 시각이 날마다 적힌 책에서 뜯어낸 것이다.")
    # the bus ticket's punch
    g["papers"]["d_bus_stub"]["ko"] = g["papers"]["d_bus_stub"]["ko"].replace("운전사 펀치 칸: 비어 있음.", "운전사 확인 칸(탈 때 구멍을 뚫는 곳): 비어 있음.")
    sub_in(R, "boathouse.hotspots[0].do[6]", "ko", "펀치도 찍히지 않은 채.", "운전사가 구멍을 뚫어 준 자국도 없이.")
    g["evidence"]["ev_bus_stub"][1] = g["evidence"]["ev_bus_stub"][1].replace("펀치 없음.", "탑승 구멍 없음.")
    sub_in(g["links"], "p10.slots[0].solved[0]", "ko", "펀치도 없이,", "탑승 구멍도 없이,")
    # first mentions
    sub_in(S, "opening[9]", "ko", "카운티의 설명은", "카운티(미국의 군) 당국의 설명은")
    slc["docs"][1]["blocks"][3]["text_ko"] = "보안관(이 지역의 경찰) 관계자들은 이번 사망 사건을 비극이라고 했다."
    c0 = slc["contradictions"][0]
    if "밤 11시 40분" not in c0["resolution_text_ko"]:
        c0["resolution_text_ko"] = c0["resolution_text_ko"].replace("23:40에 신고한", "23:40(밤 11시 40분)에 신고한", 1)
    sub_in(R, "kitchen.hotspots[0].do[1].else[1]", "ko", "말려 있는 감열지 영수증.", "말려 있는 감열지 영수증. 열로 글씨를 찍는 종이라, 시간이 지나면 글씨가 바랜다.")
    sub_in(R, "study.hotspots[3].do[1].then[13]", "ko", "월터 켐프의 부고 기사다.", "월터 켐프의 부고(사망 소식) 기사다.")
    sub_in(R, "hall.hotspots[0].do[2].else[1]", "ko", "낡은 베이지색 자동응답기.", "낡은 베이지색 자동응답기. 아무도 안 받으면 걸려 온 메시지를 녹음해 두는 기계다.")
    sub_in(R, "lily.enter_once[0]", "ko", "협탁 위에 워크맨이 있고", "협탁 위에 워크맨(휴대용 카세트 플레이어)이 있고")
    lt = g["papers"]["d_lawyer_letter"]
    if "요약:" not in lt["ko"]:
        lt["ko"] = lt["ko"] + "\n[빨간 접수인: 1996년 10월 21일 접수, WKRL 보도국]\n\n(요약: 헬렌 쪽 변호사가 '방송하면 고소하겠다'고 경고하는 편지.)"
    # slice01: the MARK button is labelled in Korean too
    slc["ui"]["ko"]["guide_listen"] = slc["ui"]["ko"]["guide_listen"].replace("그 순간 MARK를 누르세요", "그 순간 '● 표시' 버튼을 누르세요")
    slc["ui"]["ko"]["hints_listen"][2] = "00:49쯤에 '● 표시' 버튼을 누르세요. 딸깍 소리, 그리고 물소리."

# ================================================================== C. the story holds together
def pass_c(g, slc):
    R, S, T = g["rooms"], g["sequences"], g["tapes"]
    # 1. the coroner ruled it a suicide; that is what the forged record was for
    line(T, "dana2.lines[6]",
         en="Two more things, for the record. The coroner's notes, which I'm not supposed to have: Rose's wristwatch stopped at four minutes past nine. Water does that, sooner or later. And no autopsy on either girl. The coroner signed on the Sunday: drowning, presumed suicide. Attached: one photocopied clinic record.",
         ko="기록 삼아 두 가지 더. 원래 내가 갖고 있으면 안 되는 검시관(죽음의 원인을 조사하는 공무원) 메모인데, 로즈의 손목시계가 9시 4분에 멈춰 있었다고 한다. 물이 들어가면 시계는 언젠가 멈춘다. 그리고 두 아이 모두 부검(시신을 조사하는 일)은 없었다. 검시관은 일요일에 서명했다. 익사, 자살 추정. 첨부 서류는 클리닉 기록 사본 한 장.")
    # 2. right after R3 the producer can't know the room number or the bill yet
    line(T, "r3.after[2]",
         en="A wife on the phone to a husband who's somewhere with a bottle. Half the marriages in this county have had that call. If it's on paper anywhere, it's a time and a number of minutes. Paper doesn't keep the voice. This tape has it.",
         ko="어딘가에서 술병을 끼고 있는 남편에게 아내가 전화를 건다. 이 카운티 부부의 절반은 그런 통화를 해 봤을 거다. 기록에 남는다 해도 시각과 통화 시간뿐이다. 목소리는 남지 않는다. 그 목소리가 이 테이프에 있다.")
    # 3. the typed line is said in Korean, and 4. answered at P10: Rose got in the car for the bus
    line(S, "ch3_end[4]",
         en="I was alone in the room, and the typewriter typed a line: she did not know. Who didn't, and what, it doesn't say. Let's say it wasn't a person. I need a drink. Richard's bourbon is still in the kitchen; he's been in a nursing home since his stroke in ninety-seven, so he won't miss it.",
         ko="방에는 나 혼자였는데, 타자기가 저절로 한 줄을 쳤다. she did not know. 그녀는 몰랐다. 누가, 무엇을. 사람이 친 건 아니었다고 해 두자. 술이 필요하다. 부엌에 리처드의 버번이 남아 있다. 리처드는 97년에 뇌졸중으로 쓰러져 요양원에 있으니, 찾을 일은 없다.")
    line(g["links"], "p10.slots[0].solved[1]",
         en="'I'll take care of it tonight. She'll be gone by morning.' Helen was telling Richard she was putting Rose on a bus. Rose heard a threat. It was a bus ticket. Behind that door, Rose hadn't heard about the ticket yet. I think of the line on the typewriter. She did not know. Rose didn't.",
         ko="'그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 헬렌은 로즈를 버스에 태워 보내겠다고 리처드에게 말하는 중이었다. 로즈는 그 말을 협박으로 들었지만, 실은 버스표 이야기였다. 문 너머의 로즈는 그때 아직 표 얘기를 듣지 못했다. 타자기가 친 그 한 줄이 떠오른다. 그녀는 몰랐다. 몰랐던 건 로즈였다.")
    line(g["interview"], "talk[4].lines[0]",
         en="It was meant to be Dayton. Carol's. I told Rose just before I left for church. She put her coat on without a word. She'd have been angry for a year and then she'd have gone back to school. That's all I wanted.",
         ko="데이턴으로 가게 돼 있었어요. 캐럴네로요. 로즈한텐 교회 가기 직전에야 말했어요. 그 애는 대꾸도 없이 코트를 입더군요. 1년쯤 화를 냈겠지만, 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요.")
    # 5. Dana's tape is from 1996: three years, not seven
    line(T, "night1.lines[4]",
         en="Forty-nine seconds. Dana's tape had a click and water at forty-nine seconds too. The same second, three years apart.",
         ko="49초. 다나의 테이프에도 49초에 딸깍 소리와 물소리가 있었다. 3년을 사이에 두고, 같은 초에.")
    # 6. the knock: which door is told by the sign, not by the recorder; the dock is visited after dark
    line(T, "night1.lines[9]",
         en="Eighty-eight minutes in: close to three in the morning. Three knocks, upstairs. Only one door in this house asks you to knock.",
         ko="88분 지점. 새벽 3시 가까이다. 위층에서 노크 세 번. 이 집에서 노크해 달라고 적어 둔 문은 하나뿐이다.")
    line(S, "ch4_start[5]",
         en="Saturday afternoon. Two things on the tape I made last night. Rose, backwards, at forty-nine seconds: look in the boathouse. And close to three in the morning, three knocks upstairs.",
         ko="토요일 오후. 어젯밤 녹음한 테이프에 두 가지가 남아 있었다. 49초에 거꾸로 숨은 로즈의 목소리: 보트하우스 안을 봐. 그리고 새벽 3시 가까이, 위층에서 노크 세 번.")
    line(S, "ch4_start[6]",
         en="The door that says LILY: KNOCK. The boathouse can wait. I'll knock back first.",
         ko="'릴리: 노크할 것'이라고 적힌 그 문이다. 보트하우스는 그다음이다. 먼저 그 노크에 답한다.")
    line(R, "dock.enter_once[0]",
         en="Outside. The sun's already down. The cold is different out here, wet. The path runs down past an empty garage to the boathouse and the dock.",
         ko="바깥. 해는 벌써 졌다. 이곳의 추위는 다르다, 축축하다. 길은 텅 빈 차고를 지나 보트하우스와 선착장으로 이어진다.")
    # 7. the epilogue is Monday morning, before the house changes hands
    line(S, "end_full[20]",
         en="The lake house, Monday morning, before the crew's truck. Beth, in a sweater, is closing the shutters from outside. She doesn't come in.",
         ko="호숫가 집, 월요일 아침. 업체 트럭이 오기 전. 스웨터 차림의 베스가 바깥에서 덧문을 닫고 있다. 안으로는 들어오지 않는다.")
    line(S, "end_full[25]",
         en="I stand in the study with the recorder. Grey morning light in the window. The tape begins to play on its own.",
         ko="나는 녹음기를 들고 서재에 서 있다. 창에는 흐린 아침 빛. 테이프가 저절로 재생되기 시작한다.")
    R["epilogue"]["title_en"] = "Monday morning"
    R["epilogue"]["title_ko"] = "월요일 아침"
    line(S, "end_tidy[20]", en="The lake house, Monday morning. The tape comes on by itself. Static.", ko="호숫가 집, 월요일 아침. 테이프가 저절로 켜진다. 잡음.")
    line(S, "end_voices[11]", en="The lake house, Monday morning. The deck clicks. Static. A last line, almost clear.", ko="호숫가 집, 월요일 아침. 덱이 딸깍한다. 잡음. 마지막 한 줄, 거의 선명하게.")
    # 8. the prologue already showed the letter; what is new here is the client
    line(S, "lawyer_tab[5]",
         en="I'd seen the letter in the station file. What I didn't have was the client: Helen Hale. I want to look at that machine one more time.",
         ko="다나를 멈춰 세운 편지는 방송국 서류철에서 이미 봤다. 몰랐던 건 의뢰인이다. 헬렌 헤일. 그 기계를 한 번 더 보고 싶다.")
    g["objectives"]["obj_dana_tab"]["en"] = "The letter that stopped Dana. Find out who was behind it."
    g["objectives"]["obj_dana_tab"]["ko"] = "다나를 멈춰 세운 편지. 누가 보냈는지 찾는다."
    # 9. Dana's note says she recorded the house at night (the night tapes rest on it)
    doc = R["living"]["hotspots"][0]["do"][8]["then"][1]["doc"]
    if "every night" not in doc["en"]:
        doc["en"] = doc["en"].replace("\n— D.O.", "\nIf you spend a night here, leave a recorder running in the living room. I did, every night.\n— D.O.")
        doc["ko"] = doc["ko"].replace("\n— D.O.", "\n여기서 밤을 보내게 되면, 거실에 녹음기를 켜 두세요. 저는 매일 밤 그렇게 했어요.\n— D.O.")
    # 10. Beth's call says what she is later said to have said; 11. names that read as other words
    line(S, "prologue[33]",
         en="Because on Monday it's gone. My uncle's in a home; he doesn't know what day it is. There's only me, and I haven't been inside that house since ninety-one. The power's off, I think. Mr. Voss, who does the lawn, keeps an eye on it. I'll leave the key under the mat. You've got the weekend.",
         ko="월요일이면 없어지니까요. 삼촌은 요양원에 계시고, 오늘이 무슨 요일인지도 모르세요. 정리할 사람은 저밖에 없는데, 전 91년 이후로 그 집엔 안 들어가요. 전기는 끊겼을 거예요. 잔디 깎는 보스 씨가 가끔 들여다봐 주고요. 열쇠는 매트 밑에 둘게요. 주말 동안은 마음대로 쓰세요.")
    sub_in(S, "opening[8]", "ko", "베스 말로는 1991년", "베스 얘기로는 1991년")
    line(S, "prologue[28]", ko="안녕하세요. 리처드 말로의 조카 베스예요. 레이크 로드에 있는 말로 씨 댁이요. 요즘 다큐멘터리는 그쪽이 만든다고 들어서요.")
    # 12. room titles that don't fit every time of day
    R["ext"]["title_en"], R["ext"]["title_ko"] = "Lake Road", "레이크 로드"
    R["study"]["title_en"], R["study"]["title_ko"] = "The study", "서재"
    # 13. P11 doesn't borrow Helen's own words from the interview
    line(g["links"], "p11.slots[3].solved[0]",
         en="The obituary ran on the twenty-second. The receipt is dated the twenty-first. She paid cash before his name was ever in the paper. She already knew what the car had hit.",
         ko="부고는 22일에 실렸다. 영수증은 21일자. 그녀는 신문에 이름이 나기도 전에 현금을 냈다. 무엇을 쳤는지 이미 알고 있었다는 뜻이다.")
    # 14. no fight was ever heard; Richard saw the paper and left
    line(R, "kitchen.hotspots[0].do[1].else[5]",
         en="Thursday, October twenty-fourth. The day the paper was copied. Two days later Richard saw it and walked out, and that same night, the lake.",
         ko="10월 24일 목요일. 그 서류를 복사한 날이다. 이틀 뒤 리처드는 그 서류를 보고 집을 나갔고, 같은 날 밤 자매가 호수에 들어갔다.")
    # 15. Jace's number came from Dana, not Beth
    line(g["broadcast"], "name.pre[0]",
         en="Before I decide, I call the last number Dana had for Jace. A woman says he doesn't live there anymore. I leave my name.",
         ko="결정하기 전에, 다나의 메모에 적혀 있던 제이스의 마지막 번호로 전화를 건다. 어떤 여자가 그는 더 이상 거기 살지 않는다고 한다. 내 이름을 남긴다.")
    # 16. the first night is on the sofa now
    line(S, "air[5]", en="On my first night in that house, I wrote the ending before I read the file.",
         ko="그 집에서 보낸 첫날 밤, 나는 파일을 읽기도 전에 결말을 써 두었다.")
    # 17. Helen doesn't decide the producer is a man
    line(g["interview"], "no_admission[2]", en="You've had enough of me for one night. Most people do.",
         ko="오늘 밤은 저를 이 정도 상대하신 걸로 충분하겠죠. 다들 대개 그쯤에서 질려요.")
    # 18. Rose was twenty-one
    line(S, "prologue[8]", en="(A car door, far off. Two voices by the water, too far away to make out. One of them is a young woman's.)",
         ko="(멀리서 차 문 닫히는 소리. 물가에서 두 사람의 목소리. 너무 멀어 알아들을 수 없다. 하나는 젊은 여자의 목소리다.)")
    line(S, "p11_check[0].then[5]",
         en="A man on a bicycle, thrown into the ditch and left there. A white car with a broken headlight. Three days later, a woman paid four hundred and twelve dollars in cash to fix it. And a young woman with a tape recorder on the boathouse dock, who knew.",
         ko="도랑에 처박힌 채 버려진, 자전거를 탄 남자. 헤드라이트가 깨진 흰색 자동차. 사흘 뒤, 한 여자가 그것을 고치려고 현금으로 412달러를 냈다. 그리고 보트하우스 선착장에서 녹음기를 든 젊은 여자, 그 사실을 알고 있던 로즈.")
    # 19. the 1991 story never printed the clinic paper; no echo of the opening
    line(S, "prologue[20]", en="The County Courier, Thursday, October 31, 1991. A FAMILY'S GRIEF. A short piece. After that, nobody asked.",
         ko="지역 신문 《카운티 쿠리어》, 1991년 10월 31일 목요일. 「한 가족의 슬픔」. 기사는 짧았다. 그 뒤로는 아무도 묻지 않았다.")
    line(S, "prologue[37]",
         en="Two sisters drowned in 1991. The paper called it grief and shame. Five years later Dana started asking again, and a law firm wrote to make her stop.",
         ko="1991년에 자매가 호수에서 죽었다. 신문은 슬픔과 수치심이라 했다. 5년 뒤 다나가 다시 묻기 시작하자, 법률 사무소가 편지를 보내 그녀를 멈춰 세웠다.")
    # 20. the note's narration doesn't repeat the prologue
    line(R, "living.hotspots[0].do[8].then[2]",
         en="Dana Ortiz. I'd heard her work; she was good. The station file has one word, SHELVED, and a letter. Whether she backed off because she was smart or because she was scared, I can't tell yet.",
         ko="다나 오르티스. 그녀의 방송을 들어 본 적이 있는데, 실력이 좋았다. 서류철엔 '보류'라는 말과 편지 한 통뿐이었다. 현명하게 물러난 건지 겁을 먹은 건지, 지금으로선 알 수 없다.")
    # 21. the voices were recorded; nobody listened
    line(S, "prologue[39]",
         en="Pete Lund wrote it up first. Dana was the second. I'll be the third. My job is finding the voices nobody listened to and putting them on the air. If there's one left in that house, on Monday it goes to the dump.",
         ko="처음 쓴 건 피트 룬드였고, 다나가 두 번째였다. 나는 세 번째다. 아무도 들어 주지 않은 목소리를 찾아 방송에 내보내는 게 내 일이다. 그 집에 그런 목소리가 하나라도 남아 있다면, 월요일엔 쓰레기장으로 간다.")
    # 23. the paper did print Helen's clearing, small
    g["people"][0]["notes"][2]["en"] = "Helen was cleared in three weeks. The paper ran it on page nine, three inches."
    g["people"][0]["notes"][2]["ko"] = "헬렌은 3주 만에 혐의를 벗었다. 신문은 그걸 9면에 3인치로 실었다."
    # 24. notes open only once their evidence is in hand
    g["people"][1]["notes"][4]["if"] = "ev:ev_typewriter&ev:ev_copy_receipt"
    g["people"][12]["notes"][0]["en"] = "Killed on his bicycle on County Road 9, Friday night, Oct 18, 1991. The driver was never found."
    g["people"][12]["notes"][0]["ko"] = "1991년 10월 18일 금요일 밤, 카운티 로드 9번에서 자전거를 타다 숨졌다. 운전자는 잡히지 않았다."
    # 25. why Dana had the Kemp report: one line in the sheriff's log
    line(R, "study.hotspots[3].do[1].then[15]",
         en="Dana's copy of the sheriff's log had a line about County Road 9. If she followed it, the Walter Kemp report is in her box, under the tray I didn't lift.",
         ko="다나의 보안관 일지 사본에 카운티 로드 9번이 한 줄 있었다. 다나가 그 줄을 따라갔다면, 월터 켐프 사건의 보고서도 상자 안, 내가 들어 올리지 않은 칸 밑에 있을 거다.")
    line(R, "living.hotspots[0].do[1].then[5]",
         en="Dana got as far as the hit-and-run report on County Road 9. Probably because of one line in that night's log: 22:05, noise complaint, County Road 9. She had the road, but not the car. I have the car: the white one on the repair bill in the drawer.",
         ko="다나는 카운티 로드 9번 뺑소니 보고서까지는 손에 넣었다. 그날 밤 일지의 '22:05 소음 신고, 카운티 로드 9번' 한 줄 때문이었을 거다. 하지만 어느 차였는지는 몰랐다. 그 차는 내가 안다. 서랍 속 수리 영수증의 흰 차다.")
    # 26. say where "the sheriff on Monday" comes from
    line(g["interview"], "evidence[5].lines[8]",
         en="Rose's corkboard said 'Bring the tape. Monday.' That wasn't about a class. She was taking it to the sheriff.",
         ko="로즈의 코르크 보드에 '테이프 가져갈 것. 월요일'이라고 적혀 있었습니다. 과제 얘기가 아니었죠. 보안관에게 가져갈 생각이었습니다.")
    # 27. small slips
    S["ch3_know"][4]["question"][2] = "로즈: \"10월에 길에서 차 사고가 있었어.\""
    R["lily"]["hotspots"][1]["do"][0]["then"][8]["claim"][2] = "릴리가 불빛을 보았을 때 복도 시계가 9시를 쳤다. (~21:00)"
    line(g["timelines"], "p8.cards[0].miss", ko="9시 4분. 다나가 검시관 메모에서 읽었다.")
    line(T, "r3.sections[0][0]", ko="10월 26일. 저녁 7시 10분. 나는 복도에 있어. 내 방 열쇠를 뺏겼어.")
    # 28. a reason to leave the answering machine for later
    line(R, "hall.hotspots[0].do[2].else[2]",
         en="Beth wanted these kept. It's an eight-year-old cassette; plug it in carelessly and it could chew the tape. When I have a reason to hear it, I'll do it carefully.",
         ko="베스가 지우지 말라고 붙여 둔 메시지들이다. 8년 묵은 카세트다. 무턱대고 전원을 넣었다가 테이프가 씹히면 끝이다. 들을 이유가 분명해지면 그때 조심해서 꽂자.")
    # 29. Dana came back once, in the spring of '97 (her tape 2 is from April '97)
    line(S, "prologue[31]",
         en="There's a box in the living room. Tapes and papers. Dana Ortiz, who worked for your station. She left it in ninety-six, came back once the next spring, and never came for it after that.",
         ko="거실에 상자가 하나 있어요. 테이프랑 서류요. 96년부터 그쪽 방송국 일로 드나들던 다나 오르티스라는 분이 두고 간 거예요. 이듬해 봄에 한 번 더 왔다 가더니, 그 뒤론 연락이 없었어요.")

# ================================================================== main
if __name__ == "__main__":
    game = load(GAME); slc = load(SLICE)
    for name in ("pass_a", "pass_b", "pass_c", "pass_d"):
        if name in globals():
            globals()[name](game, slc)
    dump(GAME, game)
    dump(SLICE, slc)
    print("release pass 4 applied")
