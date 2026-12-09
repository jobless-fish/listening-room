# Story pass 3 (full-play feedback): the player loses track of who is who, can't look back at what was said,
# doesn't know why the producer is there or why anyone sleeps in that house, and the dream doesn't fit.
#  A. The notebook's new pages: people (a family tree filled in as the case goes on), chapter names for the
#     record, and Dana's three desk papers as papers that can be read again.
#  B. Every puzzle says in one line what to do; P8's cards say where each time came from; P11 takes either
#     card with Jace's words on it.
#  C. A prologue: the night in 1991 (sound only), the 1991 headline, then the producer at the station: Beth's
#     call (the house is sold on Monday, Dana's box goes to the dump with it), the lawyer's letter, and the
#     producer as the third to take the case up (after Pete Lund and Dana Ortiz). The opening is rewritten
#     around it, and the family photo in the hall names who is who.
#  D. The night tape replaces the dream: the producer records the empty house overnight, the way Dana did.
#     Every sleep is a decision made on screen; each new day says what the night left on the tape.
# Every step sets values, so running it twice changes nothing.
# Run from godot/:  python3 -I tools/story_pass_03.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
GAME = os.path.join(ROOT, "data", "game.json")
SLICE = os.path.join(ROOT, "data", "slice01.json")

def say(who, en, ko):
    return {"say": {"who": who, "en": en, "ko": ko}}

def load(p):
    return json.load(open(p, encoding="utf-8"))

def dump(p, d):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

# ================================================================== A. notebook
CHAPTER_NAMES = {
    "0": ["PROLOGUE · 1991 / 1999", "프롤로그 · 1991 / 1999"],
    "1": ["1 · TAPE ZERO · Friday night", "1장 · 테이프 제로 · 금요일 밤"],
    "2": ["2 · ROSE · Friday, late", "2장 · 로즈 · 금요일 깊은 밤"],
    "3": ["3 · THE FRAME · Saturday morning", "3장 · 누명 · 토요일 아침"],
    "4": ["4 · LILY AND THE WATER · Saturday", "4장 · 릴리와 물 · 토요일"],
    "5": ["5 · THE HEARING · Sunday", "5장 · 청문 · 일요일"],
}

def note(cond, en, ko):
    return {"if": cond, "en": en, "ko": ko}

PEOPLE = [
    # the family
    {"id": "frank", "x": 120, "y": 125, "en": "Frank Hale", "ko": "프랭크 헤일", "dead": True,
     "role_en": "Helen's first husband. Died 1975.", "role_ko": "헬렌의 첫 남편. 1975년 사망.",
     "if": ["ev:ev_pete_widow", "pete_called", "ch1_done"],
     "notes": [note("", "Fell from a ladder clearing the gutters, 1975. Ruled an accident.", "1975년, 빗물받이를 치우다 사다리에서 떨어졌다. 사고로 결론."),
               note("ch1_done", "Pete Lund's 1976 series, THE WIDOW HALE, hinted Helen did it.", "피트 룬드의 1976년 연재 「과부 헤일」이 헬렌 탓을 넌지시 암시했다."),
               note("ev:ev_pete_widow", "Helen was cleared. The paper never printed that.", "헬렌은 혐의를 벗었다. 신문은 그 사실을 싣지 않았다.")]},
    {"id": "helen", "x": 360, "y": 125, "en": "Helen Hale", "ko": "헬렌 헤일",
     "role_en": "Richard's second wife. The sisters' stepmother.", "role_ko": "리처드의 두 번째 아내. 자매의 계모.",
     "if": [],
     "notes": [note("", "Married Richard in 1983 and kept the name Hale.", "1983년 리처드와 결혼했지만 헤일이라는 성을 그대로 썼다."),
               note("", "Her lawyers stopped Dana's documentary in 1996.", "1996년, 그녀의 변호사가 다나의 다큐멘터리를 멈춰 세웠다."),
               note("ev:ev_dawn_vs_2340", "Told the paper she found the girls 'at dawn'. The sheriff's log has her call at 23:40.", "신문에는 '새벽'에 아이들을 발견했다고 했다. 보안관 일지엔 23:40 신고."),
               note("ev:ev_source_helen", "Pete's 'close family friend', in 1976 and in 1991.", "1976년에도 1991년에도 피트 기사의 '가까운 가족 친구'."),
               note("ev:ev_forgery", "The clinic record was typed on Richard's typewriter, two days before the girls died.", "클리닉 기록은 자매가 죽기 이틀 전, 리처드의 타자기로 친 것이다."),
               note("ev:ev_take_care_resolved", "'I'll take care of it tonight' meant the 9:15 bus out of town for Rose.", "'오늘 밤에 내가 알아서 할게요'는 로즈를 9:15 버스로 보내겠다는 뜻이었다."),
               note("ev:ev_timeline", "Left the church potluck at 9:30; at the lake about 9:42; called the sheriff at 23:40.", "9시 반 교회 포틀럭을 떠남, 9시 42분쯤 호수 도착, 23:40 신고."),
               note("ev:ev_receipt_cash", "Paid cash at Dale's Auto for a headlight and a fender, Oct 21.", "10월 21일, 데일 정비소에 헤드라이트와 펜더 수리비를 현금으로 냈다.")]},
    {"id": "richard", "x": 600, "y": 125, "en": "Richard Marlow", "ko": "리처드 말로",
     "role_en": "Rose and Lily's father.", "role_ko": "로즈와 릴리의 아버지.",
     "if": [],
     "notes": [note("", "Widowed 1981, married Helen 1983. Stroke in '97; in a care home now.", "1981년 사별, 1983년 헬렌과 재혼. 97년 뇌졸중, 지금은 요양원에."),
               note("ev:ev_richard_motel", "On Oct 26 he believed the clinic record and left for the Lakeview Motor Inn with a bottle.", "10월 26일, 클리닉 기록을 믿고 술병을 들고 레이크뷰 모터 인으로 떠났다."),
               note("ev:ev_typewriter", "The forged record was typed on his Royal, in his study.", "위조 기록은 그의 서재, 그의 로열 타자기로 친 것이다.")]},
    {"id": "beth", "x": 840, "y": 125, "en": "Beth", "ko": "베스",
     "role_en": "Richard's niece. Holds his power of attorney.", "role_ko": "리처드의 조카. 그의 위임장을 갖고 있다.",
     "if": [],
     "notes": [note("", "Is selling the house. The buyers take it on Monday; what's left inside goes to the dump.", "이 집을 판다. 월요일에 넘어가고, 안에 남은 건 쓰레기장으로 간다."),
               note("", "Left me the key under the mat and the weekend in the house.", "매트 밑에 열쇠를, 그리고 이 집에서의 주말을 내게 남겼다.")]},
    {"id": "jace", "x": 240, "y": 265, "en": "Jace Hale", "ko": "제이스 헤일",
     "role_en": "Helen's son. 19 in 1991. The sisters' stepbrother.", "role_ko": "헬렌의 아들. 1991년 19살. 자매의 의붓오빠.",
     "if": [],
     "notes": [note("", "Cut off his family after 1991. Nobody knows where he is.", "1991년 이후 가족과 연락을 끊었다. 어디 있는지 아무도 모른다."),
               note("ev:ev_bus_stub", "His jacket was left in the boathouse with Rose's bus ticket in the pocket.", "그의 재킷이 보트하우스에 남아 있었다. 주머니에 로즈의 버스표."),
               note("ev:ev_r2_content", "Oct 18, drunk, on the boathouse phone: 'I hit something. On Nine.'", "10월 18일, 취해서 보트하우스 전화로: '뭘 쳤어요. 9번 도로에서.'"),
               note("ev:ev_lily_last", "Lily drew his car at the boathouse that night, and two people on the dock.", "그 밤 릴리는 보트하우스의 그의 차와, 선착장 위 두 사람을 그렸다.")]},
    {"id": "rose", "x": 520, "y": 265, "en": "Rose Marlow", "ko": "로즈 말로", "dead": True,
     "role_en": "Richard's elder daughter. 21. College paper reporter.", "role_ko": "리처드의 큰딸. 21살. 대학 신문 기자.",
     "if": [],
     "notes": [note("", "Drowned in the lake behind the house with Lily, Saturday Oct 26, 1991.", "1991년 10월 26일 토요일, 릴리와 함께 집 뒤 호수에서 익사."),
               note("", "The county's story: pregnant, ashamed, walked into the lake.", "카운티의 설명: 임신했고, 수치심에 호수로 걸어 들어갔다."),
               note("ev:ev_recorder", "Recorded everything on a micro-cassette recorder. Hid it in her mother's sewing tin.", "마이크로카세트 녹음기로 뭐든 녹음했다. 녹음기는 어머니의 반짇고리 통에 숨겼다."),
               note("ev:ev_forgery", "The clinic record that made her 'pregnant' was forged.", "그녀를 '임신'시킨 클리닉 기록은 위조였다."),
               note("ev:ev_bus_stub", "Had a paid seat on the 9:15 to Dayton that night. Never got on.", "그 밤 9:15 데이턴행 버스에 결제된 좌석이 있었다. 타지 못했다."),
               note("ev:ev_watch", "Her watch stopped at 21:04.", "그녀의 손목시계는 21:04에 멈췄다.")]},
    {"id": "lily", "x": 760, "y": 265, "en": "Lily Marlow", "ko": "릴리 말로", "dead": True,
     "role_en": "Richard's younger daughter. 18.", "role_ko": "리처드의 작은딸. 18살.",
     "if": [],
     "notes": [note("", "Drowned the same night as Rose.", "로즈와 같은 밤에 익사."),
               note("ev:ev_lily_sketch", "Drew everything. On Oct 19 she drew a car with its front smashed: 'Jace's car? Ask.'", "뭐든 그렸다. 10월 19일, 앞이 찌그러진 차를 그리고 '제이스의 차? 물어볼 것'이라 썼다."),
               note("ev:ev_walkman", "Was at her window that night. Her Walkman tape: the hall clock striking nine.", "그 밤 창가에 있었다. 워크맨 테이프: 복도 시계가 9시를 침."),
               note("ev:ev_lily_last", "Her last sketch, unfinished: two people on the dock.", "마지막 스케치, 미완성: 선착장 위의 두 사람.")]},
    # who took the case up
    {"id": "pete", "x": 120, "y": 410, "en": "Pete Lund", "ko": "피트 룬드",
     "role_en": "County Courier reporter, retired. First to write it up.", "role_ko": "카운티 쿠리어 기자, 은퇴. 이 사건을 처음 쓴 사람.",
     "if": [],
     "notes": [note("", "Wrote 'A Family's Grief' (Oct 31, 1991): grief and shame.", "「한 가족의 슬픔」(1991년 10월 31일)을 썼다. 슬픔과 수치심."),
               note("ch1_done", "Also wrote THE WIDOW HALE in 1976.", "1976년에는 「과부 헤일」 연재를 썼다."),
               note("ev:ev_pete_photocopy", "Helen handed him a copy of the clinic record. He never checked it.", "헬렌이 클리닉 기록 복사본을 건넸다. 그는 확인하지 않았다.")]},
    {"id": "dana", "x": 380, "y": 410, "en": "Dana Ortiz", "ko": "다나 오르티스",
     "role_en": "Radio producer. Second. Started a documentary in 1996.", "role_ko": "라디오 프로듀서. 두 번째. 1996년 다큐멘터리를 시작했다.",
     "if": [],
     "notes": [note("", "A lawyer's letter for Helen Hale stopped her. Her box of tapes stayed in the house.", "헬렌 헤일 측 변호사 편지를 받고 멈췄다. 테이프 상자는 이 집에 남았다."),
               note("", "Recorded the house at night. Said something in it was 'still' listening.", "밤마다 이 집을 녹음했다. 집 안의 뭔가가 '아직도' 듣고 있다고 했다."),
               note("okafor_heard", "Went back alone in April '97 to tape Mrs. Okafor.", "97년 4월, 혼자 돌아가 오카포 부인을 녹음했다.")]},
    {"id": "me", "x": 640, "y": 410, "en": "Me", "ko": "나",
     "role_en": "Radio documentary producer. Third. Until Monday.", "role_ko": "라디오 다큐 프로듀서. 세 번째. 월요일까지.",
     "if": [],
     "notes": [note("", "Making THE LISTENING ROOM, a series for a public radio station.", "공영 라디오 시리즈 「더 리스닝 룸」을 만든다."),
               note("", "Here because a lawyer once had to stop a documentary about a suicide.", "자살로 끝난 사건의 다큐를 변호사가 막아야 했던 이유가 궁금해서 왔다."),
               note("", "Rule: check what's written down. Find what isn't.", "원칙: 적힌 것을 확인하고, 적히지 않은 것을 찾는다.")]},
    # others
    {"id": "okafor", "x": 120, "y": 555, "en": "Mrs. Okafor", "ko": "오카포 부인",
     "role_en": "Helen's friend from church.", "role_ko": "헬렌의 교회 친구.",
     "if": ["okafor_heard"],
     "notes": [note("okafor_heard", "Remembers Helen leaving the potluck at 9:30: the casserole was still warm.", "헬렌이 9시 반에 포틀럭을 떠났다고 기억한다. 캐서롤이 아직 따뜻했다.")]},
    {"id": "voss", "x": 360, "y": 555, "en": "Mr. Voss", "ko": "보스 씨",
     "role_en": "Mows the lawn, keeps an eye on the house.", "role_ko": "잔디를 깎고 집을 봐 준다.",
     "if": ["ch4_done"],
     "notes": [note("ch4_done", "Tells somebody whenever a light goes on in the house.", "집에 불이 켜지면 누군가에게 알린다.")]},
    {"id": "walter", "x": 600, "y": 555, "en": "Walter Kemp", "ko": "월터 켐프", "dead": True,
     "role_en": "School janitor, 54.", "role_ko": "학교 관리인, 54살.",
     "if": ["ev:ev_obit"],
     "notes": [note("ev:ev_obit", "Killed on his bicycle on County Road 9, Friday Oct 18, 1991, about 23:15. Unsolved.", "1991년 10월 18일 금요일 23:15쯤, 카운티 로드 9번에서 자전거를 타다 치여 숨졌다. 미해결."),
               note("ev:ev_road", "Hit by the family's white Escort.", "가족의 흰색 에스코트에 치였다.")]},
    {"id": "june", "x": 840, "y": 555, "en": "June Kemp", "ko": "준 켐프",
     "role_en": "Walter's daughter.", "role_ko": "월터의 딸.",
     "if": ["ev:ev_obit"],
     "notes": []},
]
LINKS = [["frank", "helen", "married"], ["helen", "richard", "married"], ["frank", "jace", "child"], ["helen", "jace", "child"],
         ["richard", "rose", "child"], ["richard", "lily", "child"], ["richard", "beth", "kin"],
         ["pete", "dana", "next"], ["dana", "me", "next"], ["walter", "june", "kin"]]
SECTIONS = [{"x": 0, "y": 62, "en": "THE FAMILY", "ko": "가족"},
            {"x": 0, "y": 344, "en": "WHO TOOK THE CASE UP, ONE AFTER ANOTHER", "ko": "이 사건을 다룬 사람들, 차례로"},
            {"x": 0, "y": 490, "en": "AND", "ko": "그 밖의 사람들"}]

def pass_a(game, slc):
    game["chapter_names"] = CHAPTER_NAMES
    game["people"] = PEOPLE
    game["people_links"] = LINKS
    game["people_sections"] = SECTIONS
    # Dana's three desk papers, readable again from the notebook (the Korean shown next to the picture)
    for d in slc["docs"]:
        ko = "\n".join([d.get("title_ko", ""), d.get("subtitle_ko", ""), ""] + [b.get("text_ko", b["text"]) for b in d["blocks"]])
        game["papers"][d["id"]] = {"title_en": "%s · Dana's box" % d["tab_label"], "title_ko": "%s · 다나의 상자" % d["tab_label_ko"], "ko": ko.strip()}

# ================================================================== B. puzzles say what they want
# One line per puzzle, shown on its screen (data["goals"][key] = [en, ko]); P6/P7 carry theirs in the title.
GOALS = {
    "restore": ["GOAL: make Rose's voice clear enough to understand, one section at a time.",
                "목표: 로즈의 목소리가 알아들을 만큼 또렷해지게, 구간마다 맞춘다."],
    "p8": ["GOAL: put six times on the tape of that night. Pick a card, then click its time. Point at a card to see its source.",
           "목표: 그날 밤의 시각 여섯 개를 테이프 위에 놓는다. 카드를 고르고 테이프에서 그 시각을 누른다. 카드에 마우스를 올리면 그 시각의 출처가 보인다."],
    "p10": ["GOAL: pin the three cards that show what Helen's 'it' was. Click a card to pin it; click again to take it back.",
            "목표: 헬렌이 말한 '그 일'이 실제로 무엇이었는지 보여 주는 카드 3장을 꽂는다. 카드를 누르면 열린 질문에 꽂히고, 다시 누르면 빠진다."],
    "p11": ["GOAL: show the car that killed Walter Kemp was this family's. Fill each question's empty pins.",
            "목표: 월터 켐프를 친 차가 이 집 차라는 걸 보인다. 질문마다 빈 핀 수만큼 맞는 카드를 꽂는다."],
    "p12": ["GOAL: get Helen to tell what happened that night, in her own words. Put things to her one at a time; push too hard and she stops talking.",
            "목표: 헬렌이 그날 밤 일을 자기 입으로 말하게 한다. 말과 증거를 하나씩 내민다. 너무 몰아붙이면 입을 닫는다."],
    "p13": ["GOAL: build the 24 minutes that go out. Click a segment to put it on the reel, again to take it off. Verified (✓) segments make the case. Then AIR IT.",
            "목표: 내보낼 24분을 짠다. 세그먼트를 누르면 릴에 오르고, 다시 누르면 내려온다. 사건을 말하는 건 검증된(✓) 세그먼트다. 다 되면 '방송한다'."],
}
P8_CARDS = {   # what each card says, with its time on it, and where the time came from
    "watch": ("Rose's watch stops · 21:04", "로즈의 시계가 멈춤 · 21:04",
              "From: the coroner's notes, Dana's copy (Dana's box).", "출처: 검시관 메모, 다나의 사본 (다나의 상자)"),
    "bus": ("The 9:15 to Dayton leaves, Rose's seat empty · 21:15", "9:15 데이턴행 버스 출발, 로즈 자리는 빈 채 · 21:15",
            "From: the depot's records, in Dana's notes (Dana's box).", "출처: 버스 터미널 기록, 다나의 취재 메모 (다나의 상자)"),
    "potluck": ("Helen leaves the church potluck · half past nine", "헬렌이 교회 포틀럭을 떠남 · 9시 반",
                "From: Mrs. Okafor on Dana's tape 2 (April '97). She remembered the casserole.", "출처: 다나의 테이프 2, 오카포 부인 (97년 4월). 캐서롤 때문에 기억한다."),
    "arrive": ("Helen reaches the lake · 9:30 + a 12-minute drive", "헬렌이 호수에 도착 · 9시 반 + 차로 12분",
               "Work it out: she left the church at 9:30. Dana drove church to lake herself: 12 minutes.", "계산: 교회를 9시 반에 떠났다. 다나가 교회에서 호수까지 직접 운전해 봤다: 12분."),
    "moonrise": ("The moon rises · 8:05 p.m.", "달이 뜸 · 오후 8:05",
                 "From: the almanac page pinned to the boathouse beam.", "출처: 보트하우스 서까래에 꽂힌 연감 한 장"),
    "call": ("Helen's call reaches the sheriff · 23:40", "헬렌의 신고가 보안관에게 접수됨 · 23:40",
             "From: the sheriff's log, page 14 (Dana's box).", "출처: 보안관 일지 14쪽 (다나의 상자)"),
}
P10_INTRO_EN = "Through a door, Rose heard Helen say 'I'll take care of it tonight. She'll be gone by morning,' and took it as a threat. But what Helen did that afternoon is on record: on a phone bill, on the answering machine, and in somebody's pocket."
P10_INTRO_KO = "로즈는 문 너머로 헬렌이 '그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요'라고 하는 걸 듣고 협박이라고 생각했다. 그런데 그날 오후 헬렌이 한 일은 기록에 남아 있다. 전화 요금 청구서에, 자동응답기에, 그리고 누군가의 주머니 속에."

def pass_b(game, slc):
    game["goals"] = GOALS
    # P5: the bill says what it is for
    ui = game["bills"]["d_phone_bill"]["ui"]
    ui["en"]["pick_claim"] = "Check Rose's claims against the bill. Pick a claim."
    ui["ko"]["pick_claim"] = "로즈의 주장이 사실인지 청구서로 확인한다. 주장을 하나 고르세요."
    # P6 / P7: the goal goes in the title
    game["puzzles"]["p6"]["ui"]["en"]["title"] = "P6 · THE PAPER · GOAL: show the clinic record is forged"
    game["puzzles"]["p6"]["ui"]["ko"]["title"] = "P6 · 그 서류 · 목표: 이 클리닉 기록이 위조라는 걸 보인다"
    game["puzzles"]["p7"]["ui"]["en"]["title"] = "P7 · THE MACHINE · GOAL: was the record typed on this Royal?"
    game["puzzles"]["p7"]["ui"]["ko"]["title"] = "P7 · 그 기계 · 목표: 기록이 이 로열로 쳐졌는지 확인한다"
    # P8: every card carries its time and its source
    for c in game["timelines"]["p8"]["cards"]:
        en, ko, src_en, src_ko = P8_CARDS[c["id"]]
        c["en"], c["ko"], c["src_en"], c["src_ko"] = en, ko, src_en, src_ko
    # P10: what the question is, in plain words
    p10 = game["links"]["p10"]
    p10["title_en"] = "P10 · 'I'll take care of it tonight' · what did Helen mean?"
    p10["title_ko"] = "P10 · '그 일은 오늘 밤에 내가 알아서 할게요' · 헬렌은 무슨 뜻으로 말했나?"
    p10["intro"] = [say("narr", P10_INTRO_EN, P10_INTRO_KO)]
    p10["slots"][0]["prompt_en"] = "What Helen actually did that afternoon to 'take care of it'. Three cards."
    p10["slots"][0]["prompt_ko"] = "'그 일'을 위해 그날 오후 헬렌이 실제로 한 일. 카드 3장."
    p10["goal"] = "p10"
    game["evidence"]["ev_receipt_cash"] = ["Dale's receipt, Oct 21: $412.00, paid in full in CASH.", "데일 정비소 영수증, 10월 21일: $412.00, 전액 현금 지불."]
    # P11: either card with Jace's words on it answers the road
    p11 = game["links"]["p11"]
    p11["goal"] = "p11"
    for sl in p11["slots"]:
        if "ev_county_road" in sl["need"]:
            sl["need"] = ["ev_county_road", ["ev_r2_nine", "ev_r2_content"]]

# ================================================================== C. prologue: why this case, why this weekend
def look(en, ko): return say("look", en, ko)
def narr(en, ko): return say("narr", en, ko)
def beth(en, ko): return say("beth", en, ko)

STATION_FILE = {"title_en": "Station files · freelance commission, 1996", "title_ko": "방송국 서류철 · 외부 제작 의뢰, 1996",
    "en": "PROJECT: The Marlow Sisters (working title)\nPRODUCER: Dana Ortiz (freelance)\nSTATUS: SHELVED, Oct. 25, 1996\nREASON: Letter from Whitcomb & Pryor, attorneys. Legal says do not air.\n\nPencilled in the margin, in Dana's hand: They didn't say what was wrong with it. Only that I'd be sorry.",
    "ko": "기획: 말로 자매 (가제)\n제작: 다나 오르티스 (외부 프로듀서)\n상태: 보류, 1996년 10월 25일\n사유: 휘트컴 앤드 프라이어 법률 사무소 서한. 법무팀 의견: 방송 불가.\n\n여백에 연필로, 다나의 글씨: 뭐가 틀렸는지는 말하지 않았다. 후회하게 될 거라고만 했다."}

PROLOGUE = [
    {"flag": "prologue"},
    {"black": True},
    {"amb": "wind"},
    {"stamp": {"en": "Saturday, October 26, 1991 · night · Lake Road", "ko": "1991년 10월 26일 토요일 · 밤 · 레이크 로드"}},
    {"sfx": "wind", "db": -8.0},
    look("(Wind off the lake. Water knocking at the dock posts.)", "(호수에서 부는 바람. 선착장 기둥을 치는 물.)"),
    {"sfx": "car_door", "db": -14.0},
    {"wait": 0.6},
    look("(A car door, far off. Two voices by the water, too far away to make out. One of them is a girl's.)",
         "(멀리서 차 문 닫히는 소리. 물가에서 두 사람의 목소리. 너무 멀어 알아들을 수 없다. 하나는 여자아이 목소리다.)"),
    {"sfx": "click_water", "db": -6.0},
    {"wait": 1.2},
    look("(Then the water. Then nothing, for a long time.)", "(그리고 물소리. 그 뒤로 오랫동안, 아무 소리도 없다.)"),
    {"sfx": "gravel", "db": -12.0},
    {"wait": 0.8},
    look("(An engine, going away fast.)", "(엔진 소리가 빠르게 멀어진다.)"),
    {"wait": 1.4},
    {"sfx": "dial", "db": -8.0},
    look("(Much later, in a kitchen, someone dials a telephone.)", "(한참 뒤, 어느 부엌에서 누군가 전화 다이얼을 돌린다.)"),
    {"wait": 0.6},
    {"paper": "prologue_story"},
    look("The County Courier, Thursday, October 31, 1991. A FAMILY'S GRIEF. Two sisters, the lake, a clinic paper. After that, nobody asked.",
         "카운티 쿠리어, 1991년 10월 31일 목요일. 「한 가족의 슬픔」. 두 자매, 호수, 클리닉 서류 한 장. 그 뒤로는 아무도 묻지 않았다."),
    {"black": True},
    {"amb": "fluorescent"},
    {"stamp": {"en": "Wednesday, November 10, 1999 · afternoon · the radio station", "ko": "1999년 11월 10일 수요일 · 오후 · 라디오 방송국"}},
    {"sfx": "phone_ring", "db": -8.0},
    {"wait": 0.5},
    {"sfx": "phone_lift"},
    narr("Production.", "제작부입니다."),
    beth("Hi. This is Beth, Richard Marlow's niece. The Marlow house, out on Lake Road? They said you're the one who does the documentaries now.",
         "안녕하세요. 리처드 말로의 조카 베스예요. 레이크 로드의 말로 가요. 요즘 다큐멘터리는 그쪽이 만든다고 들어서요."),
    narr("That's me. What can I do for you?", "맞습니다. 무슨 일이시죠?"),
    beth("The house is sold. The buyers take it on Monday, and they want it empty. A crew comes Monday morning, and whatever's left inside goes to the dump.",
         "그 집이 팔렸어요. 월요일에 넘어가는데, 매수인이 빈 집으로 달래요. 월요일 아침에 업체가 와서 안에 남은 건 전부 쓰레기장으로 가요."),
    beth("There's a box in the living room. Tapes and papers. A woman who worked for your station left it there in ninety-six. Dana Ortiz. She never came back for it.",
         "거실에 상자가 하나 있어요. 테이프랑 서류요. 96년에 그쪽 방송국 일을 하던 다나 오르티스라는 분이 두고 갔는데, 끝내 가지러 오지 않았어요."),
    narr("Why call now?", "왜 지금 연락을 주셨어요?"),
    beth("Because on Monday it's gone. My uncle's in a home; he doesn't know what day it is. There's only me, and I won't go in that house. I'll leave the key under the mat. You've got the weekend.",
         "월요일이면 없어지니까요. 삼촌은 요양원에 계시고, 오늘이 무슨 요일인지도 모르세요. 정리할 사람은 저밖에 없는데, 전 그 집엔 안 들어가요. 열쇠는 매트 밑에 둘게요. 주말 동안은 마음대로 쓰세요."),
    {"sfx": "hangup"},
    {"wait": 0.6},
    {"doc": STATION_FILE},
    narr("Two sisters drowned in 1991. The paper called it grief and shame, and everybody agreed. Five years later Dana started asking again, and a law firm wrote to make her stop.",
         "1991년에 자매가 호수에서 죽었다. 신문은 슬픔과 수치심이라 했고, 다들 그 말에 동의했다. 5년 뒤 다나가 다시 묻기 시작하자, 법률 사무소가 편지를 보내 그녀를 멈춰 세웠다."),
    narr("Nobody pays lawyers to protect a suicide. Somebody wanted it to stay one.",
         "자살을 지키려고 변호사를 사는 사람은 없다. 누군가는 그게 계속 자살로 남기를 바랐다."),
    narr("Pete Lund wrote it up first. Dana was the second. I'll be the third. My job is putting voices on the air that nobody else recorded. If there's one left in that house, on Monday it goes to the dump.",
         "처음 쓴 건 피트 룬드였고, 다나가 두 번째였다. 나는 세 번째다. 아무도 녹음하지 않은 목소리를 방송에 내보내는 게 내 일이다. 그 집에 그런 목소리가 하나라도 남아 있다면, 월요일엔 쓰레기장으로 간다."),
    narr("I leave Friday night.", "금요일 밤에 출발한다."),
    {"flag": "prologue_done"},
    {"seq": "opening"},
]

OPENING_1 = ("Field notes. Friday, November twelfth, nineteen ninety-nine, ten p.m. The Marlow house, Lake Road. Closed since the fall of ninety-one, Beth said. She did not say it would be this f[censor]ucki[/censor]ng cold. People who leave you a key never do.",
             "취재 노트. 1999년 11월 12일 금요일, 밤 10시. 레이크 로드의 말로 가(家). 베스 말로는 1991년 가을부터 닫혀 있던 집이다. 이렇게 좆[censor]같[/censor]이 추울 거란 말은 없었다. 열쇠를 남겨 두는 사람들은 늘 그 말을 빼먹는다.")
OPENING_3 = ("On Monday morning the crew comes. Before then: find Dana's box and listen to her tapes. My method is the same as always: check what's written down, then find what isn't.",
             "월요일 아침이면 업체가 온다. 그 전에 다나의 상자를 찾고, 그녀의 테이프를 듣는다. 내 방식은 늘 같다. 기록에 적힌 것을 확인하고, 적히지 않은 것을 찾는다.")
PHOTO_BACK = look("On the back, in pencil, in a careful man's hand: 'First summer at the lake, '83. Rose 13, Lily 10, Jace 11.'",
                  "뒷면에 연필로, 꼼꼼한 남자 글씨: '호숫가의 첫 여름, 83년. 로즈 13살, 릴리 10살, 제이스 11살.'")
PHOTO_NARR = ("Jace. The same boy at the edge of every picture: Helen's son from before, it has to be. Nobody told me this family had a son. In my experience, the one a family leaves out of the story is usually the one it's about.",
              "제이스. 사진마다 가장자리에 같은 소년이 서 있다. 헬렌이 데려온 아들일 거다. 이 집에 아들이 있었다는 얘기는 아무도 하지 않았다. 내 경험상, 집안 얘기에서 다들 빼놓는 사람이 대개 사건의 중심에 있다.")

def _hotspot(game, room, hid):
    for h in game["rooms"][room]["hotspots"]:
        if h["id"] == hid:
            return h
    raise KeyError(hid)

def pass_c(game, slc):
    game["start"] = "prologue"
    game["sequences"]["prologue"] = PROLOGUE
    game["papers"]["prologue_story"] = {"img": "d_story_1991", "file": False,
        "title_en": "The County Courier · October 31, 1991", "title_ko": "카운티 쿠리어 · 1991년 10월 31일",
        "ko": game["papers"]["d_story_1991"]["ko"]}
    op = game["sequences"]["opening"]
    says = [st for st in op if "say" in st]
    says[0]["say"]["en"], says[0]["say"]["ko"] = OPENING_1
    says[2]["say"]["en"], says[2]["say"]["ko"] = OPENING_3
    ph = _hotspot(game, "hall", "photo_family")
    do = [st for st in ph["do"] if not ("say" in st and st["say"]["en"].startswith("On the back")) and st != {"flag": "photo_named"}]
    i = next(k for k, st in enumerate(do) if "say" in st and st["say"]["who"] == "look")
    do.insert(i + 1, PHOTO_BACK)
    for st in do:
        if "say" in st and st["say"]["who"] == "narr":
            st["say"]["en"], st["say"]["ko"] = PHOTO_NARR
    do.append({"flag": "photo_named"})
    ph["do"] = do
    # the notebook: Jace is a name once the photo has given it; the lawyer is Helen's only once the letter is read
    for p in game["people"]:
        if p["id"] == "jace":
            p["if"] = ["photo_named", "ch2_begun"]
        if p["id"] == "dana":
            p["notes"] = [note("", "Freelance producer. Her 1996 documentary for the station was shelved after a letter from Whitcomb & Pryor, attorneys.", "외부 프로듀서. 1996년 방송국 다큐멘터리가 휘트컴 앤드 프라이어 법률 사무소의 편지를 받고 보류됐다."),
                          note("", "Her box of tapes stayed in the house.", "그녀의 테이프 상자는 이 집에 남았다."),
                          note("lawyer_read", "The letter was written for Helen Hale.", "그 편지는 헬렌 헤일을 대리해 쓴 것이었다."),
                          note("ch1_done", "Recorded the house at night. Said something in it was 'still' listening.", "밤마다 이 집을 녹음했다. 집 안의 뭔가가 '아직도' 듣고 있다고 했다."),
                          note("okafor_heard", "Went back alone in April '97 to tape Mrs. Okafor.", "97년 4월, 혼자 돌아가 오카포 부인을 녹음했다.")]
        if p["id"] == "helen":
            for n in p["notes"]:
                if n["en"].startswith("Her lawyers"):
                    n["if"] = "lawyer_read"

# ================================================================== D. the night tape instead of the dream
NIGHT_TAPE = {
    "art": "cassette_black", "kind": "cassette",
    "label_en": "NIGHT 1 · FRI 11/12 · LIVING ROOM", "label_ko": "첫날 밤 · 11월 12일 금 · 거실",
    "lines": [
        {"t": "00:00", "who": "narr", "en": "Friday night, one-fifteen. The Marlow house, the living room. Nobody here but me, and I'm going to sleep.",
         "ko": "금요일 밤, 1시 15분. 말로 가의 거실. 나 말고는 아무도 없고, 나는 이제 잔다."},
        {"t": "00:12", "cue_en": "the furnace ticks; the house settles", "cue_ko": "보일러가 똑딱거린다. 집이 내려앉는 소리", "sfx": "creak", "db": -14.0},
        {"t": "00:30", "cue_en": "my breathing, slow. Asleep.", "cue_ko": "내 숨소리, 느리다. 잠들었다."},
        {"t": "00:49", "cue_en": "a click. Then water, as if poured on a floor.", "cue_ko": "딸깍. 그리고 바닥에 쏟아지는 듯한 물소리.", "sfx": "click_water", "db": -6.0, "g": 0.4},
        {"t": "00:52", "who": "narr", "en": "Forty-nine seconds. Dana's tape had a click and water at forty-nine seconds too. The same second, seven years apart.",
         "ko": "49초. 다나의 테이프에도 49초에 딸깍 소리와 물소리가 있었다. 7년을 사이에 두고, 같은 초에."},
        {"t": "00:58", "who": "narr", "en": "On Dana's tape I only heard it forward. This time I'll run it back.",
         "ko": "다나의 테이프는 앞으로만 들었다. 이번엔 거꾸로 돌려 보자."},
        {"reverse": {
            "at": 49.0, "start": 58.0, "goal": "night",
            "phrase_en": "LOOK IN THE BOATHOUSE", "phrase_ko": "보트하우스 안을 봐",
            "ui": {"en": ["REWIND ×2", "REWIND", "STOP", "PLAY", "FAST ×2"], "ko": ["되감기 ×2", "되감기", "정지", "재생", "빨리 ×2"]},
            "hints": [
                narr("Rewind to forty-nine seconds, where the click and the water are. Then play that part backwards at normal speed. Not fast. Exactly.",
                     "딸깍 소리와 물소리가 있는 49초까지 되감는다. 그리고 그 부분을 거꾸로, 원래 속도 그대로 재생한다. 빨리 말고, 딱 원래 속도로."),
                narr("Fast rewind only scrambles it. The words come clear at plain REWIND, and only close to 00:49.",
                     "빨리 되감으면 글자가 뭉개질 뿐이다. 그냥 '되감기'에서만, 그것도 49초 가까이에서만 글자가 또렷해진다."),
                narr("REWIND ×2 until the counter reads about 00:57. Then plain REWIND, and let it run back through 00:49. If I overshoot, PLAY forward a few seconds and try again.",
                     "카운터가 57초쯤 될 때까지 '되감기 ×2'. 그다음 그냥 '되감기'로 바꿔서 49초를 거꾸로 지나가게 둔다. 지나쳤으면 '재생'으로 몇 초 앞으로 갔다가 다시 해 본다."),
            ],
            "solved": [
                say("rose_ghost", "Look in the boathouse.", "보트하우스 안을 봐."),
                narr("Rose's voice. Backwards, at the exact second of the click and the water. On my tape, not Dana's. In the boathouse.",
                     "로즈의 목소리다. 딸깍 소리와 물소리가 난 바로 그 49초에, 거꾸로 숨어 있었다. 다나의 테이프가 아니라 내 테이프에. 보트하우스 안을 보라고."),
            ]}},
        {"t": "01:10", "cue_en": "the lake, for a long time. Nothing else.", "cue_ko": "호수 소리, 오랫동안. 그 밖엔 아무것도 없다."},
        {"t": "88:40", "cue_en": "three knocks, upstairs", "cue_ko": "노크 세 번, 위층", "sfx": "knock", "db": -10.0, "g": 0.3},
        {"t": "88:52", "who": "narr", "en": "Eighty-eight minutes in: about three in the morning. Three knocks, upstairs, on the door at the end of the landing. That's Lily's door.",
         "ko": "88분 지점. 새벽 3시쯤이다. 위층 층계참 끝 방문에서 노크 세 번. 릴리의 방문이다."},
        {"t": "90:00", "cue_en": "the tape runs out", "cue_ko": "테이프가 끝난다"},
    ]}

def pass_d(game, slc):
    seqs = game["sequences"]
    game["tapes"]["night1"] = NIGHT_TAPE
    game["goals"]["night"] = ["GOAL: play the second at 00:49 backwards, at normal speed (REWIND).",
                              "목표: 00:49의 소리를 거꾸로, 원래 속도로('되감기') 들어 본다."]
    # the study door, Friday after one a.m.: sleeping there is a decision
    seqs["ch2_close"] = [
        narr("The study door is open an inch, and it's past one in the morning. The motel is forty minutes away on roads that are icing over, and on Monday this house belongs to somebody else.",
             "서재 문이 한 뼘 열려 있다. 시계는 새벽 1시를 넘겼다. 모텔까지는 얼어붙는 길로 40분이고, 월요일이면 이 집은 남의 것이 된다."),
        {"choice": {"auto": 0, "options": [
            {"en": "Stay the night. Leave a recorder running in the living room, the way Dana did, and sleep on the sofa.",
             "ko": "여기서 밤을 보낸다. 다나가 그랬듯 거실에 녹음기를 켜 두고, 소파에서 잔다.", "do": [{"seq": "night_1"}]},
            {"en": "Not yet.", "ko": "아직은 아니다.",
             "do": [narr("Not yet. The house isn't done with me, and I'm not done with it.", "아직은 아니다. 이 집도 나도, 아직 볼일이 남았다.")]}]}},
    ]
    seqs["night_1"] = [
        {"sfx": "deck_button"},
        narr("Dana's box has blank tapes. Ninety minutes on the coffee table, record button down. Whatever this house says tonight, I'll have it.",
             "다나의 상자엔 빈 테이프가 있다. 90분짜리를 커피 테이블에 올리고 녹음 버튼을 누른다. 오늘 밤 이 집이 무슨 소리를 내든, 테이프에 남을 것이다."),
        narr("I lie down on the sofa with my coat on.", "코트를 입은 채 소파에 눕는다."),
        {"black": True},
        {"cold": 0.0},
        {"wait": 1.2},
        {"seq": "ch3_start"},
    ]
    door = _hotspot(game, "hall", "door_study")
    door["do"][0]["then"] = [{"seq": "ch2_close"}]
    seqs["ch3_start"] = [
        {"black": True}, {"card": "card_ch3"},
        {"stamp": {"en": "Saturday, November 13 · morning · the study", "ko": "11월 13일 토요일 · 아침 · 서재"}},
        {"flag": "ch3_started"}, {"go": "study"},
        narr("I woke on the sofa at seven, stiff and cold. The recorder ran to the end of the tape: ninety minutes of an empty house. I'll listen to it later. The study first, while it's light.",
             "7시에 소파에서 깼다. 몸이 굳고 춥다. 녹음기는 테이프 끝까지 돌았다. 빈 집의 90분. 듣는 건 나중에 하고, 날이 밝았으니 서재부터 본다."),
    ]
    end = seqs["ch3_end"]
    end = [st for st in end if st != {"seq": "dream_1"} and not ("say" in st and st["say"]["en"].startswith("And I need to hear"))
           and st != {"go": "living"} and st != {"tape": "night1"} and st != {"seq": "ch4_start"}]
    i = next(k for k, st in enumerate(end) if st == {"flag": "ch3_done"})
    end[i:i] = [narr("And I need to hear last night's tape. If something in this house types, maybe it talks too.",
                     "그리고 어젯밤 테이프를 들어야겠다. 이 집의 무언가가 타자를 친다면, 말도 할지 모른다.")]
    end += [{"go": "living"}, {"tape": "night1"}, {"seq": "ch4_start"}]
    seqs["ch3_end"] = end
    seqs.pop("dream_1", None)
    game.pop("dream", None)
    ch4 = seqs["ch4_start"]
    ch4[:] = [st for st in ch4 if "say" not in st and "objective" not in st]
    ch4 += [narr("Saturday afternoon. Two things on the tape I made last night. Rose, backwards, at forty-nine seconds: look in the boathouse. And at three in the morning, three knocks on the door at the end of the landing.",
                 "토요일 오후. 어젯밤 녹음한 테이프에 두 가지가 남아 있었다. 49초에 거꾸로 숨은 로즈의 목소리: 보트하우스 안을 봐. 그리고 새벽 3시, 층계참 끝 방문을 두드리는 소리 세 번."),
            narr("The door that says LILY: KNOCK. The boathouse can wait for better light. I'll knock back.",
                 "'릴리: 노크할 것'이라고 적힌 그 문이다. 보트하우스는 해가 좀 더 나면 가 보자. 먼저 그 노크에 답한다."),
            {"objective": "obj_lily"}]
    # the second night is a decision too, and what it leaves on tape is nothing
    e4 = seqs["ch4_end"]
    for st in e4:
        if "say" in st and st["say"]["en"] == "I close my eyes for a minute.":
            st["say"]["en"] = "Second night. A fresh tape, record button down, the way Dana did it. Then the sofa and the coat. I don't remember falling asleep."
            st["say"]["ko"] = "둘째 날 밤. 새 테이프를 넣고 녹음 버튼을 누른다. 다나가 그랬듯이. 그리고 소파, 그리고 코트. 언제 잠들었는지 기억이 없다."
    c5 = seqs["ch5_start"]
    line = narr("Sunday morning. The second tape ran to the end: ninety minutes of the lake and the furnace, and nothing else. Whatever I saw last night, it isn't on the tape.",
                "일요일 아침. 두 번째 테이프는 끝까지 돌았다. 호수 소리와 보일러 소리 90분, 그 밖엔 아무것도 없다. 어젯밤 내가 본 게 무엇이었든, 테이프엔 남지 않았다.")
    if line not in c5:
        i = next(k for k, st in enumerate(c5) if st == {"go": "study"})
        c5.insert(i + 1, line)
        for st in c5:   # the old first line said 'Sunday morning' too
            if "say" in st and st["say"]["en"].startswith("Sunday morning. Gray light."):
                st["say"]["en"] = st["say"]["en"].replace("Sunday morning. Gray light. ", "Gray light. ")
                st["say"]["ko"] = st["say"]["ko"].replace("일요일 아침. 잿빛 햇살. ", "잿빛 햇살. ")
    # after the desk: going upstairs is following a sound
    for st in seqs["after_desk"]:
        if "say" in st and st["say"]["en"] == "Upstairs.":
            st["say"]["en"], st["say"]["ko"] = "Upstairs. In a house where nobody lives.", "위층이다. 아무도 살지 않는 집인데."
    game["chapter_names"]["3"] = ["3 · THE FRAME · Saturday", "3장 · 누명 · 토요일"]

# ================================================================== main
if __name__ == "__main__":
    game = load(GAME); slc = load(SLICE)
    pass_a(game, slc)
    for name in ("pass_b", "pass_c", "pass_d"):
        if name in globals():
            globals()[name](game, slc)
    dump(GAME, game)
    print("story pass 3 applied")
