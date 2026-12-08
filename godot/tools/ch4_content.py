# Chapter 4: Lily and the Water. exec'd by build_content.py (shares rooms, seq, tapes, items, objectives, evidence, papers, L/N/X/F).
# Places: Lily's room (s07), the hall (answering machine), outside -> the dock (s10_dock_night) -> the boathouse (s10).
# Puzzles: P9 boathouse search, P10 "take care of it" (link), P8 time and light (timeline).

def LG(en, ko, g=0.3, flash="", counter=None):
    d = {"who": "lily_ghost", "en": en, "ko": ko, "g": g, "flash": flash}
    if counter is not None: d["counter"] = counter
    return d

objectives.update({
  "obj_lily":     {"en": "Knock on Lily's door.", "ko": "릴리의 방문을 두드린다."},
  "obj_lake":     {"en": "Go down to the lake: the boathouse.", "ko": "호수로 내려간다: 보트하우스."},
  "obj_ch4":      {"en": "Three things to check: the answering machine, Dana's box, the timeline.", "ko": "확인할 것 셋: 자동응답기, 다나의 상자, 타임라인."},
  "obj_ch4_end":  {"en": "Sit down at the deck. It's night.", "ko": "데크 앞에 앉는다. 밤이다."},
})

evidence.update({
  "ev_lily_sketch": ["Lily's sketch, Oct 19: a car by the boathouse, front crumpled, one headlight dark. 'Jace's car? Ask him.'", "릴리의 스케치, 10월 19일: 보트하우스 옆 차, 앞이 찌그러지고 헤드라이트 하나가 꺼짐. '제이스의 차? 물어볼 것.'"],
  "ev_walkman":     ["Lily's Walkman tape: the hall clock struck nine; Mom stood on the dock; the moon on her face.", "릴리의 워크맨 테이프: 홀 시계가 아홉 시를 침; 엄마가 선착장에 서 있었음; 얼굴에 달빛."],
  "ev_keys":        ["Jace's key ring: a small brass drawer key, two car keys, a bottle opener.", "제이스의 열쇠고리: 작은 황동 서랍 열쇠, 자동차 열쇠 둘, 병따개."],
  "ev_bus_stub":    ["Bus ticket: R. Marlow, Sat Oct 26, 9:15 PM to Dayton. Unpunched. In Jace's pocket.", "버스 승차권: R. 말로, 10월 26일 토 오후 9:15, 데이턴행. 펀치 없음. 제이스의 주머니 속."],
  "ev_r2":          ["Micro-cassette 'Oct 18', hidden in Rose's tackle box.", "마이크로카세트 '10월 18일', 로즈의 낚시 도구함에 숨겨져 있었음."],
  "ev_almanac":     ["Almanac, Sat Oct 26: moonrise 10:50 PM.", "연감, 10월 26일 토: 월출 오후 10:50."],
  "ev_r2_content":  ["R2, Oct 18, 23:35: Jace, drunk, 'I hit something. On Nine.' Helen: 'Not one word.'", "R2, 10월 18일 23:35: 취한 제이스, '뭘 쳤어요. 9번 도로에서.' 헬렌: '한마디도 하지 마.'"],
  "ev_r2_nine":     ["R2, 01:30: Jace on the phone: 'I hit something. On Nine.'", "R2, 01:30: 전화하는 제이스: '뭘 쳤어요. 9번 도로에서.'"],
  "ev_machine_bus": ["Answering machine, Oct 26, 5:55 PM: the depot confirms a paid seat for R. Marlow on the 9:15. Her son collected the ticket.", "자동응답기, 10월 26일 오후 5:55: 버스 회사가 R. 말로의 9:15 좌석(결제 완료)을 확인. 표는 아들이 찾아감."],
  "ev_bill_bus":    ["Phone bill, Oct 26, 16:48: two minutes to Lakeshore Bus Lines.", "전화 요금 청구서, 10월 26일 16:48: 레이크쇼어 버스에 2분 통화."],
  "ev_richard_motel": ["Answering machine, 5:40 PM: Richard at the Lakeview, room 14, most of a bottle down.", "자동응답기, 오후 5:40: 레이크뷰 14호실의 리처드, 술병을 거의 비움."],
  "ev_pete_call":   ["Answering machine, Sun 10:15 AM: Pete Lund, 'whenever you're ready to talk.'", "자동응답기, 일 오전 10:15: 피트 룬드, '이야기할 준비가 되면 언제든.'"],
  "ev_okafor":      ["Dana's tape 2 (Apr '97): Mrs. Okafor, Helen left the potluck at 9:30.", "다나의 테이프 2 (97년 4월): 오카포 부인, 헬렌은 9시 반에 포틀럭을 떠났다."],
  "ev_take_care_resolved": ["'Take care of it tonight' meant the 9:15 bus. Rose heard a threat. It was a ticket.", "'오늘 밤에 알아서 할게요'는 9:15 버스를 뜻했다. 로즈는 협박으로 들었다. 그건 승차권이었다."],
  "ev_watch":       ["Coroner's notes (Dana's copy): Rose's wristwatch stopped at 21:04.", "검시관 메모 (다나의 사본): 로즈의 손목시계가 21:04에 멈춤."],
  "ev_depot_noshow": ["Depot: the 9:15 to Dayton left on time with one paid seat empty.", "터미널: 데이턴행 9:15 버스는 결제된 좌석 하나를 비운 채 제시간에 출발."],
  "ev_lily_last":   ["Lily's last page, Oct 26: Jace\'s car at the boathouse at night, under the door lamp; two figures on the dock, one in a canvas jacket. Unfinished.", "릴리의 마지막 장, 10월 26일: 밤, 문 등 아래 보트하우스의 제이스 차; 선착장 위 두 사람, 한 명은 캔버스 재킷. 미완성."],
  "ev_timeline":    ["Timeline: Rose's watch stops 21:04; the 9:15 leaves without her; Helen at the lake ~21:42; call 23:40. Nearly two hours.", "타임라인: 로즈의 시계 21:04에 멈춤; 9:15 버스는 그녀 없이 출발; 헬렌 도착 ~21:42; 신고 23:40. 거의 두 시간."],
})

items.update({
  "desk_key": {"en": "Small brass key (Jace's ring)", "ko": "작은 황동 열쇠 (제이스의 열쇠고리)", "icon": "keys",
               "desc_en": "A drawer key on Jace's ring. Not for any door.", "desc_ko": "제이스의 열쇠고리에 달린 서랍 열쇠. 문 열쇠는 아니다."},
})

papers.update({
  "d_bus_stub": {"title_en": "Bus ticket, Jace's jacket", "title_ko": "버스 승차권, 제이스의 재킷",
                 "ko": "레이크쇼어 버스 (LAKESHORE BUS LINES)\n승객: R. 말로\n출발: 10월 26일 토요일 오후 9:15\n출발지: 리지웨이 터미널\n행선지: 오하이오주 데이턴\n요금: $38.50 지불\n\n차장 펀치 칸: 비어 있음."},
  "d_almanac": {"title_en": "Almanac page, boathouse beam", "title_ko": "연감 한 장, 보트하우스 서까래",
                "ko": "1991년 10월  (농부의 연감, 북부 호수판)\n\n토 26일: 일몰 오후 5:52. 월출 오후 10:50. 그믐으로 가는 달.\n일 27일: 일몰 5:51. 월출 오후 11:41.\n\n\"늦게 뜨는 달은 이미 나간 사람들을 위한 등불이다.\""},
})

# ---------------------------------------------------------------- tapes
tapes["lily_mix"] = {"counter_start": 220, "lines": [
  LG("She didn't say a word. She never said a word.", "엄마는 한마디도 안 했어. 엄마는 한 번도 말을 안 했어.", 0.35, "H05_window_lights", 220),
  LG("I was at the window. The hall clock had just struck nine when I saw the lights go down to the water.", "난 창가에 있었어. 홀 시계가 막 아홉 시를 쳤을 때, 불빛이 물가로 내려가는 게 보였어.", 0.25, "H05_window_lights", 232),
  LG("Rose went in. Then I went in. It was so cold it burned. Then it didn't.", "로즈가 들어갔어. 그다음에 나도 들어갔어. 너무 차가워서 데는 것 같았어. 그러다 아무렇지 않아졌어.", 0.45, "H06_under_the_moon", 248),
  LG("Mom stood on the dock. She stood there so long.", "엄마는 선착장에 서 있었어. 아주 오랫동안 서 있었어.", 0.40, "H07_helen_on_the_dock", 260),
  LG("The moon was on her face. She didn't move.", "달빛이 엄마 얼굴에 내려앉았어. 엄마는 꼼짝도 안 했어.", 0.50, "H07_helen_on_the_dock", 272),
  LG("I wasn't scared. I kept thinking, someone has to tell it right.", "난 무섭지 않았어. 계속 생각했어, 누군가는 이걸 제대로 말해야 한다고.", 0.30, "", 285),
]}

def T(t, who, en, ko, g=0.05, **kw):
    d = {"t": t, "who": who, "en": en, "ko": ko, "g": g}; d.update(kw); return d
def CUE(t, en, ko, sfx=None, db=-8.0):
    d = {"t": t, "cue_en": en, "cue_ko": ko}
    if sfx: d["sfx"] = sfx; d["db"] = db
    return d

tapes["r2"] = {"art": "micro_r2", "label_en": "R2 · Oct 18 · boathouse", "label_ko": "R2 · 10월 18일 · 보트하우스", "kind": "micro", "lines": [
  T("00:00", "rose", "Sounds of the Lake at Night. Friday, October eighteenth. Eleven thirty-five. The loons are quiet.", "밤 호수의 소리. 10월 18일 금요일. 열한 시 삼십오 분. 아비새들이 조용하네요.", 0.05),
  CUE("00:20", "water, wind, a distant truck", "물소리, 바람, 멀리서 지나가는 트럭", "click_water", -10.0),
  CUE("00:48", "a car, fast, then slowing; gravel; the engine cut", "차 한 대, 빠르게 오다가 속도를 줄인다; 자갈; 엔진이 꺼진다", "gravel", -6.0),
  T("00:57", "rose", "Somebody's...", "누가...", 0.10),
  T("01:05", "jace", "Oh f[censor]uc[/censor]k. Oh f[censor]uc[/censor]k. Okay.", "씨[censor]발[/censor]. 씨[censor]발[/censor]. 괜찮아.", 0.30),
  CUE("01:15", "a spigot, running water, a bucket; a stiff brush on metal, hard and fast", "수도꼭지, 흐르는 물, 양동이; 뻣뻣한 솔로 금속을 세게, 빠르게 문지르는 소리", "drawer_stuck", -10.0),
  T("01:30", "jace", "Mom. Mom, it's me. I... I hit something. On Nine. I think it was a person. There's hair in the... Mom, there's hair in the grille.", "엄마. 엄마, 나예요. 내가... 내가 뭘 쳤어요. 9번 도로에서. 사람인 것 같아요. 머리카락이... 엄마, 그릴에 머리카락이 끼어 있어요.", 0.45),
  T("01:48", "jace", "I'm at the boathouse. Okay. Okay.", "보트하우스에 있어요. 알았어요. 알았어요.", 0.45),
  CUE("02:20", "a car door; footsteps on the boards", "차 문; 판자 위의 발소리", "car_door", -6.0),
  T("02:28", "helen", "Give me the keys.", "열쇠 이리 줘.", 0.25),
  T("02:32", "jace", "Mom...", "엄마...", 0.45),
  T("02:36", "helen", "Not one word. Not to your sister, not to Richard, not to anyone. Do you understand me? Then stop crying and hold the f[censor]ucki[/censor]ng hose.", "한마디도 하지 마. 네 누나한테도, 리처드한테도, 누구한테도. 알아들었니? 그럼 그만 질질 짜고 그 좆[censor]같[/censor]은 호스나 잡아.", 0.25),
  T("02:50", "jace", "I didn't see him.", "못 봤어요, 그 사람을.", 0.50),
  T("02:55", "rose", "Jesus Christ.", "맙소사, 하느님.", 0.30),
  CUE("03:02", "the tape stops", "테이프가 멈춘다", "deck_button", -6.0),
]}

tapes["machine"] = {"art": "micro_machine", "label_en": "Answering machine · 3 messages", "label_ko": "자동응답기 · 메시지 3개", "kind": "machine", "lines": [
  T("1", "machine", "Saturday. October twenty-six. Five forty p.m.", "토요일. 10월 26일. 오후 5시 40분.", 0.0, sfx="counter_tick", db=-8.0),
  T("1", "richard", "Helen, it's me. I'm at the Lakeview. Room fourteen. I've had... I've had most of a bottle. Call me when she's... Christ. Call me.", "헬렌, 나야. 레이크뷰에 있어. 14호실. 나... 한 병 거의 다 비웠어. 그 애가... 맙소사. 전화해.", 0.15),
  T("2", "machine", "Saturday. Five fifty-five p.m.", "토요일. 오후 5시 55분.", 0.0, sfx="counter_tick", db=-8.0),
  T("2", "depot", "Mrs. Hale, this is Lakeshore Bus Lines confirming one seat tonight, nine-fifteen departure, passenger R. Marlow. The fare's paid, and your son collected the ticket at the counter this afternoon.", "헤일 부인, 레이크쇼어 버스입니다. 오늘 밤 아홉 시 십오 분 출발, 승객 R. 말로 앞으로 좌석 하나 예약 확인드립니다. 요금은 결제됐고, 표는 오늘 오후 아드님이 창구에서 찾아가셨습니다.", 0.20),
  T("3", "machine", "Sunday. October twenty-seven. Ten fifteen a.m.", "일요일. 10월 27일. 오전 10시 15분.", 0.0, sfx="counter_tick", db=-8.0),
  T("3", "pete", "Mrs. Hale, Pete Lund at the Courier. I heard. God, I'm sorry. Call me whenever you can. Whenever you're ready to talk. I'm home tonight.", "헤일 부인, 쿠리어의 피트 룬드입니다. 소식 들었습니다. 세상에, 정말 안타깝습니다. 가능할 때 연락 주세요. 이야기하실 준비가 되면 언제든지요. 오늘 밤은 집에 있습니다.", 0.10),
  T("—", "machine", "End of messages.", "메시지 끝.", 0.0, sfx="deck_button", db=-6.0),
]}

tapes["dana2"] = {"art": "cassette_dana2", "label_en": "TAPE 2: OKAFOR (APRIL '97)", "label_ko": "테이프 2: 오카포 (97년 4월)", "kind": "cassette", "lines": [
  T("00:00", "dana", "Tape two. Mrs. Okafor, at the church hall.", "테이프 두 번째. 오카포 부인, 교회 회관에서.", 0.05),
  T("00:10", "okafor", "Helen was at the potluck that night. I'm sure because it was the one with the sweet potatoes. She had two glasses of wine and took a pill with the second. She never drank at church.", "그날 밤 헬렌은 포틀럭 모임에 있었어요. 확실한 건, 고구마 요리가 나온 그 모임이었거든요. 와인을 두 잔 마셨고, 두 번째 잔이랑 같이 알약을 하나 삼켰어요. 교회에선 절대 안 마시는 사람인데.", 0.10),
  T("00:28", "okafor", "She left at nine-thirty. I remember because the casserole was still warm and she took none home.", "아홉 시 반에 나갔어요. 기억나는 건, 캐서롤이 아직 따뜻했는데 하나도 안 싸 갔거든요.", 0.15),
  T("00:45", "dana", "And you saw her again that night?", "그리고 그날 밤에 다시 보셨나요?", 0.05),
  T("00:50", "okafor", "No. The next day. She looked like someone who'd been standing in the cold.", "아니요. 다음 날요. 추운 데 서 있던 사람 같은 모습이었어요.", 0.20),
  CUE("01:02", "Dana, off-mic, writing: 'church hall to Lake Rd, 12 min (drove it)'", "마이크 밖에서 다나가 적는 소리: '교회 회관에서 레이크 로드까지 12분 (직접 운전해 봄)'", "paper", -8.0),
  T("01:15", "dana", "Two more things, for the record. The coroner's notes, which I'm not supposed to have: Rose's wristwatch stopped at four minutes past nine. Water does that.", "기록을 위해 두 가지 더. 내가 갖고 있으면 안 되는 검시관 메모: 로즈의 손목시계는 9시 4분에 멈춰 있었다. 물이 그렇게 만든다.", 0.05),
  T("01:32", "dana", "And the depot. The nine-fifteen to Dayton left on time, with one paid seat empty.", "그리고 터미널. 데이턴행 9시 15분 버스는 제시간에 떠났다. 결제된 좌석 하나를 빈 채로.", 0.05),
]}

# ---------------------------------------------------------------- P10 link: "take care of it"
links = {}
links["p10"] = {
  "title_en": "P10 · C2: \"Helen sent Rose to the lake.\" What did \"take care of it\" mean?",
  "title_ko": "P10 · C2: \"헬렌이 로즈를 호수로 보냈다.\" '알아서 할게요'는 무슨 뜻이었나?",
  "intro": [N("Rose heard 'I'll take care of it tonight' through a door and made it a threat. Three things in this house say what it was. Pin them to the question.",
              "로즈는 문 너머로 '오늘 밤에 내가 알아서 할게요'를 듣고 그걸 협박으로 만들었다. 이 집의 세 가지가 그게 뭐였는지 말해 준다. 질문에 꽂아 보자.")],
  "slots": [
    {"prompt_en": "C2 · 'I'll take care of it tonight. She'll be gone by morning.' Three sources.", "prompt_ko": "C2 · '오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 출처 셋.",
     "need": ["ev_bill_bus", "ev_machine_bus", "ev_bus_stub"],
     "solved": [N("Four forty-eight, two minutes to the bus line. Five fifty-five, the depot confirms a paid seat for R. Marlow, and that Jace picked up the ticket. And the ticket itself, unpunched, in her stepbrother's pocket.",
                  "4시 48분, 버스 회사에 2분. 5시 55분, 터미널이 R. 말로의 결제된 좌석을 확인하고, 표는 제이스가 찾아갔다고 한다. 그리고 승차권 그 자체, 펀치도 없이, 의붓오빠의 주머니 속에."),
                N("'Take care of it tonight. She'll be gone by morning.' Helen was telling Richard she had put Rose on a bus. Rose heard a threat. It was a ticket.",
                  "'오늘 밤에 알아서 할게요. 아침이면 그 애는 가고 없을 거예요.' 헬렌은 리처드에게 로즈를 버스에 태웠다고 말하는 중이었다. 로즈는 그걸 협박으로 들었다. 그건 승차권이었다."),
                N("It doesn't make Helen innocent. It makes Rose wrong about one sentence, and that's all it makes her.",
                  "그렇다고 헬렌이 결백해지는 건 아니다. 로즈가 한 문장에 대해 틀렸다는 것뿐이고, 그게 전부다.")]},
  ],
  "pool": ["ev_bill_bus", "ev_machine_bus", "ev_bus_stub", "ev_take_care", "ev_phone_motel", "ev_richard_motel", "ev_pete_call", "ev_walkman", "ev_keys", "ev_recorder"],
  "wrong": N("That doesn't answer what 'take care of it' meant.", "그것으로는 '알아서 할게요'가 무슨 뜻이었는지 설명되지 않는다."),
  "hint": [X("What did Helen do at 16:48 that day?", "그날 16:48에 헬렌은 무엇을 했나?"),
           X("The machine's tape has a message from the bus line.", "자동응답기 테이프에 버스 회사에서 온 메시지가 있다."),
           X("Rose's ticket is somewhere it shouldn't be.", "로즈의 승차권은 있어서는 안 될 곳에 있다.")],
}

# ---------------------------------------------------------------- P8 timeline
timelines = {}
def TC(id, en, ko, lo, hi, miss_en, miss_ko):
    return {"id": id, "en": en, "ko": ko, "lo": lo, "hi": hi, "miss": N(miss_en, miss_ko)}
timelines["p8"] = {
  "title_en": "P8 · Time and light · Saturday, October 26, 1991", "title_ko": "P8 · 시간과 빛 · 1991년 10월 26일 토요일",
  "t0": 20.5, "t1": 24.0,
  "intro": [N("Lily's tape says Mom stood on the dock. A dead girl's tape isn't evidence. A coroner, a bus depot, a church, an almanac and a sheriff each wrote down a time. Put those on the tape.",
              "릴리의 테이프는 엄마가 선착장에 서 있었다고 한다. 죽은 아이의 테이프는 증거가 아니다. 검시관, 버스 터미널, 교회, 연감, 보안관이 각자 시각을 적어 두었다. 그것들을 테이프 위에 올려 보자.")],
  "cards": [
    TC("watch", "Coroner: Rose's wristwatch stopped", "검시관: 로즈의 손목시계가 멈춤", 21.0, 21.15,
       "Dana read it off the coroner's notes. Four minutes past.", "다나가 검시관 메모에서 읽었다. 4분 지나서."),
    TC("bus", "Depot: the 9:15 leaves, one seat empty", "터미널: 9:15 버스 출발, 한 자리 빔", 21.2, 21.3,
       "The bus left on time. Rose wasn't on it.", "버스는 제시간에 떠났다. 로즈는 거기 없었다."),
    TC("potluck", "Okafor: Helen leaves the church potluck", "오카포: 헬렌이 교회 포틀럭을 떠남", 21.45, 21.55,
       "Mrs. Okafor remembered the casserole. And the half hour.", "오카포 부인은 캐서롤을 기억했다. 그리고 반 시간도."),
    TC("arrive", "Helen reaches the lake (Dana drove it: 12 minutes)", "헬렌이 호수에 도착 (다나가 직접 운전: 12분)", 21.65, 21.75,
       "Start from when she left the church, then add the drive.", "교회를 떠난 시각에서 시작해, 운전 시간을 더하자."),
    TC("moonrise", "Almanac: moonrise", "연감: 월출", 22.8, 22.9,
       "The almanac page on the beam has it to the minute.", "서까래의 연감 한 장에 분 단위까지 나와 있다."),
    TC("call", "Sheriff's log: call received", "보안관 일지: 신고 접수", 23.62, 23.72,
       "Dana's copy of the sheriff's log. Not 'dawn'.", "다나가 복사해 둔 보안관 일지. '새벽'이 아니다."),
  ],
  "questions": [
    {"en": "C4: \"Helen was on the dock when Rose and Lily went in.\"", "ko": "C4: \"로즈와 릴리가 물에 들어갈 때 헬렌은 선착장에 있었다.\"",
     "options": [{"en": "True: Lily's tape says so.", "ko": "참이다: 릴리의 테이프가 그렇게 말한다."},
                 {"en": "False: Rose's watch stopped at 9:04; Helen couldn't reach the lake before 9:42.", "ko": "거짓이다: 로즈의 시계는 9시 4분에 멈췄고, 헬렌은 9시 42분 전엔 호수에 올 수 없었다.", "ok": True},
                 {"en": "Can't tell from this.", "ko": "이것만으론 알 수 없다."}],
     "wrong": N("Look at the tape again. Where is the watch, and where is Helen?", "테이프를 다시 보자. 시계는 어디고, 헬렌은 어디 있나?")},
    {"en": "Helen reached the lake. When did she call?", "ko": "헬렌은 호수에 도착했다. 신고는 언제 했나?",
     "options": [{"en": "Within minutes.", "ko": "몇 분 안에."},
                 {"en": "Nearly two hours later: about 9:42 to 11:40.", "ko": "거의 두 시간 뒤: 9시 42분쯤부터 11시 40분까지.", "ok": True},
                 {"en": "At dawn, as Pete wrote.", "ko": "피트가 쓴 대로, 새벽에."}],
     "wrong": N("Her arrival is on the tape. So is the call.", "그녀의 도착이 테이프 위에 있다. 신고도.")},
  ],
  "solved": [N("Not there when they went in. There when it was over. And then she stood on the dock for nearly two hours, with her stepdaughters in the reeds, and nobody was alive to tell her what to do.",
               "그들이 들어갈 때는 거기 없었다. 모든 게 끝난 뒤에 거기 있었다. 그리고 그녀는 의붓딸들을 갈대 사이에 둔 채 거의 두 시간을 선착장에 서 있었고, 무엇을 해야 할지 말해 줄 사람은 아무도 살아 있지 않았다."),
             N("Lily's tape says the moon was on her face. The almanac says that couldn't happen before ten-fifty. A dead girl and a calendar agree. That isn't proof; the two hours are.",
               "릴리의 테이프는 엄마 얼굴에 달빛이 있었다고 한다. 연감은 그게 10시 50분 전엔 불가능하다고 한다. 죽은 아이와 달력이 일치한다. 그건 증거가 아니다. 증거는 그 두 시간이다."),
             N("That's a different crime, and a more human one. I'm not sure it's better.", "그건 다른 종류의 범죄이고, 더 인간적인 범죄다. 그게 더 나은 건지는 잘 모르겠다.")],
  "hint": [X("When did Rose's watch stop? When did the bus leave without her?", "로즈의 시계는 언제 멈췄나? 버스는 언제 그녀 없이 떠났나?"),
           X("When did Helen leave the potluck? How long is the drive?", "헬렌은 포틀럭을 언제 떠났나? 운전은 얼마나 걸리나?"),
           X("Count from her arrival to the sheriff's log.", "그녀의 도착부터 보안관 일지까지 세어 보자.")],
}

# ---------------------------------------------------------------- rooms
# the landing: Lily's door opens in chapter 4
for h in rooms["landing"]["hotspots"]:
    if h["id"] == "door_lily":
        h["do"] = [{"if": "ch4_started", "then": [{"sfx": "knock"}, {"wait": 1.2},
                     {"if": "!lily_opened", "then": [X("I knock. No answer. The door opens anyway, an inch, on its own weight.", "노크한다. 대답이 없다. 그래도 문이 제 무게로 한 뼘 열린다."), F("lily_opened"), {"cold": 0.3}]},
                     {"sfx": "door_open_slow"}, {"go": "lily"}]},
                   {"else": h["do"]}]

rooms["lily"] = {
  "art": "s07_lily_room", "ambient": "house_upstairs", "fx": ["dust_light"],
  "title_en": "Lily's room", "title_ko": "릴리의 방",
  "exits": [{"id": "back", "rect": [0, 730, 1056, 62], "label_en": "Back to the landing", "label_ko": "복도로", "cursor": "back", "do": [{"cold": 0.0}, {"go": "landing"}]}],
  "enter_once": [X("A neat room. A window onto the lake. A shelf of sketchbooks. A Walkman on the nightstand, a cassette in it, a label in blue pen: LILY: SUMMER MIX.",
                   "깔끔한 방. 호수가 내다보이는 창. 스케치북이 꽂힌 선반. 협탁 위에 워크맨이 있고, 안에 카세트가 들어 있다. 파란 펜으로 쓴 라벨: 릴리: 여름 믹스 (LILY: SUMMER MIX)."),
                 N("Rose wrote it down. Lily noticed things.", "로즈는 그걸 적어 두었다. 릴리는 눈여겨보았다.")],
  "hotspots": [
    {"id": "shelf_sketchbooks", "label_en": "Sketchbooks", "label_ko": "스케치북",
     "do": [{"if": "!ev:ev_lily_sketch", "then": [{"closeup": "cu_c09_lily_sketch"},
              X("Pencil drawings of the lake from the window, at different hours, in different weather. One is dated in the corner: Oct 19. A car parked by the boathouse in morning light. The front end is crumpled; one headlight is dark. Below it, small: Jace's car? Ask him.",
                "창가에서 본 호수를 연필로 그린 그림들. 시간대도, 날씨도 제각각이다. 한 장의 구석에 날짜: 10월 19일. 아침 햇빛 속 보트하우스 옆에 세워진 차. 앞부분이 찌그러져 있고, 헤드라이트 하나가 꺼져 있다. 그 아래 작은 글씨로: 제이스의 차? 물어볼 것."),
              N("Rose saw the night. Lily drew the morning.", "로즈는 밤을 보았다. 릴리는 아침을 그렸다."), {"evidence": "ev_lily_sketch"},
              X("The last page is dated October 26. Barely started: the boathouse at night, the lamp over the door lit, the car with one new headlight, and two figures on the dock. One of them is in a canvas jacket. The pencil runs off the edge of the page.",
                "마지막 장의 날짜는 10월 26일. 막 그리기 시작한 그림: 밤, 문 위 등이 켜진 보트하우스, 헤드라이트 하나만 새것인 차, 그리고 선착장 위의 두 사람. 한 명은 캔버스 재킷을 입었다. 연필 선이 종이 끝 밖으로 미끄러져 나간다."),
              N("She was drawing when she saw them. Then she stopped drawing.", "그녀는 그들을 보면서 그리고 있었다. 그러다 그리기를 멈췄다."),
              {"evidence": "ev_lily_last"},
              {"claim": ["C8", "Jace drove Rose to the boathouse, not the depot. (A drawing. Needs more.)", "제이스는 로즈를 터미널이 아니라 보트하우스로 데려갔다. (그림 한 장. 더 필요.)"]}]},
            {"else": [X("The lake, forty times. She drew the same view until it told her something.", "호수, 마흔 번. 그녀는 같은 풍경이 뭔가를 말해 줄 때까지 그렸다.")]}]},
    {"id": "walkman", "label_en": "Walkman", "label_ko": "워크맨",
     "do": [{"if": "!walkman_heard", "then": [{"closeup": "cu_c10_walkman"},
              X("Headphones on. Three songs of 1991 in a muffled mix. The third song bleeds into a gap of hiss, then a younger voice.",
                "헤드폰을 쓴다. 1991년의 노래 세 곡이 먹먹한 믹스로 흐른다. 세 번째 노래가 지직거리는 공백 속으로 번지더니, 어린 목소리가 들린다."),
              {"ghost": "lily_mix"}, F("walkman_heard"),
              N("Lily says her mother stood on the dock while they went into the water. If that's true, it's the worst thing I've heard, and I have sat across the table from men who did worse with their hands.",
                "릴리는 두 사람이 물에 들어가는 동안 어머니가 선착장에 서 있었다고 말한다. 그게 사실이라면, 내가 들어본 것 중 가장 끔찍한 일이다. 손으로 그보다 더한 짓을 한 남자들과 한 테이블에 앉아 본 나로서도."),
              N("\"If that's true.\"", "\"그게 사실이라면.\""),
              {"evidence": "ev_walkman"},
              {"claim": ["C4", "Helen was on the dock when Rose and Lily went in. (Unverified.)", "로즈와 릴리가 물에 들어갈 때 헬렌은 선착장에 있었다. (미확인.)"]},
              {"claim": ["C5", "The hall clock struck nine when Lily saw the lights go down. (~21:00)", "릴리가 불빛을 보았을 때 홀 시계가 아홉 시를 쳤다. (~21:00)"]},
              {"claim": ["C6", "The moon was on Helen's face. (Check the moon.)", "달빛이 헬렌의 얼굴에 내려앉았다. (달을 확인할 것.)"]},
              {"objective": "obj_lake"}]},
            {"else": [X("The tape has run out. I don't turn it over.", "테이프가 끝까지 돌았다. 뒤집지 않는다.")]}]},
    {"id": "nightstand", "label_en": "Nightstand", "label_ko": "협탁",
     "do": [X("A lamp, a glass ring on the wood, a library book two hundred and ninety-eight months overdue.", "스탠드, 나무에 남은 컵 자국, 이백구십팔 달 연체된 도서관 책.")]},
    {"id": "door_sign", "label_en": "LILY: KNOCK", "label_ko": "릴리: 노크할 것",
     "do": [X("The sign, from this side. The tape has gone brown. She wanted people to knock. Nobody does, now; they just stand outside.",
              "안쪽에서 본 표지판. 테이프가 갈색으로 변했다. 그녀는 사람들이 노크해 주길 바랐다. 이제 아무도 노크하지 않는다. 그저 문밖에 서 있을 뿐.")]},
  ]}

# outside, by the front door: the hall gets a way out in chapter 4
rooms["hall"].setdefault("exits", []).append(
  {"id": "front_door", "rect": [0, 730, 1056, 62], "label_en": "Outside", "label_ko": "밖으로", "cursor": "back",
   "do": [{"if": "ch4_started", "then": [{"sfx": "door_open"}, {"go": "ext"}]},
          {"else": [N("Outside is the rain and the car. I'm not leaving yet.", "밖은 비와 차뿐이다. 아직 떠나지 않는다.")]}]})
for h in rooms["ext"]["hotspots"]:
    if h["id"] == "path_outbuildings":
        h["do"] = [{"if": "ch4_started", "then": [{"sfx": "gravel"}, {"go": "dock"}]}, {"else": h["do"]}]

rooms["dock"] = {
  "art": "s10_dock_night", "ambient": "eerie_wind", "fx": [],
  "title_en": "The dock", "title_ko": "선착장",
  "exits": [{"id": "back", "rect": [0, 740, 420, 52], "label_en": "Up to the house", "label_ko": "집으로", "cursor": "back", "do": [{"sfx": "gravel"}, {"go": "ext"}]}],
  "enter_once": [X("Outside. The cold is different out here, wet. The path runs down past an empty garage to the boathouse and the dock.",
                   "바깥. 이곳의 추위는 다르다, 축축하다. 길은 텅 빈 차고를 지나 보트하우스와 선착장으로 이어진다."),
                 N("This is where they went in. I can't make it look like anything but a dock.", "여기가 그들이 들어간 곳이다. 아무리 봐도 그냥 선착장이다.")],
  "hotspots": [
    {"id": "door_boathouse", "label_en": "Boathouse", "label_ko": "보트하우스", "cursor": "go", "do": [{"sfx": "door_open_slow"}, {"go": "boathouse"}]},
    {"id": "rope", "label_en": "Mooring rope", "label_ko": "계류 밧줄",
     "do": [X("A mooring rope, coiled the way somebody coils rope when they have to do something with their hands.", "계류 밧줄. 손으로 뭐라도 해야 할 때 사람들이 감는 식으로 감겨 있다.")]},
    {"id": "moon", "label_en": "The moon", "label_ko": "달",
     "do": [{"if": "k2_arrival", "then": [N("Moonrise, ten fifty. She stood here until it was high enough to see her by.", "월출, 열 시 오십 분. 그녀는 달이 그녀를 비출 만큼 높이 뜰 때까지 여기 서 있었다.")]},
            {"else": [N("The moon. Lily said it was on her mother's face. The moon keeps a timetable; somebody will have printed it.", "달. 릴리는 그게 엄마 얼굴에 있었다고 했다. 달은 시간표대로 움직인다. 누군가 그걸 인쇄해 두었을 거다.")]}]},
    {"id": "reeds", "label_en": "Reeds", "label_ko": "갈대",
     "do": [{"cold": 0.5}, {"sfx": "ghostbreath", "db": -10.0}, X("The reeds. I don't go closer.", "갈대. 더 가까이 가지 않는다."), {"cold": 0.0}]},
    {"id": "end", "label_en": "End of the dock", "label_ko": "선착장 끝",
     "do": [X("The end of the dock. Black water, a foot down. Ladder rungs going into it, and none coming out.", "선착장 끝. 한 자 아래 검은 물. 물속으로 내려가는 사다리 가로대, 나오는 가로대는 없다.")]},
  ]}

rooms["boathouse"] = {
  "art": "s10_boathouse", "art_if": [["jacket_searched", "s10_boathouse_jacket_gone"]], "ambient": "eerie_wind", "fx": ["dust_light"],
  "title_en": "Boathouse", "title_ko": "보트하우스",
  "exits": [{"id": "back", "rect": [180, 740, 700, 52], "label_en": "Out to the dock", "label_ko": "선착장으로", "cursor": "back", "do": [{"go": "dock"}]}],
  "enter_once": [X("Two slips, one empty, one with a rowboat turned upside down. A bench. A black bakelite wall phone. A canvas jacket on a wooden hook by the door. A tackle box on the bench. A page from an almanac, brown and curled, pinned to a beam.",
                   "선착 칸이 둘, 하나는 비어 있고 하나에는 뒤집힌 배가 있다. 벤치. 검은 베이클라이트 벽 전화기. 문 옆 나무 갈고리에 걸린 캔버스 재킷. 벤치 위의 낚시 도구함. 서까래에 핀으로 꽂힌, 갈색으로 바래고 말려 올라간 연감 한 장.")],
  "hotspots": [
    {"id": "jacket", "label_en": "Canvas jacket", "label_ko": "캔버스 재킷",
     "do": [{"closeup": "cu_c06_jacket_pockets"},
            X("A young man's jacket. Left pocket: a key ring. A small brass key, two car keys, a bottle opener. Right pocket: a folded piece of paper.",
              "젊은 남자의 재킷. 왼쪽 주머니: 열쇠고리. 작은 황동 열쇠, 자동차 열쇠 둘, 병따개. 오른쪽 주머니: 접힌 종이 한 장."),
            {"give": "desk_key"}, {"evidence": "ev_keys"}, {"paper": "d_bus_stub"}, {"evidence": "ev_bus_stub"},
            N("Rose's ticket. In Jace's pocket. Unpunched. Wherever he drove her that night, it wasn't the depot.", "로즈의 승차권. 제이스의 주머니 속에. 펀치도 찍히지 않은 채. 그날 밤 그가 그녀를 어디로 태워 갔든, 터미널은 아니었다."),
            {"if": "ev:ev_lily_last", "then": [N("Lily drew where it was: here, at night, two figures on the dock.", "릴리는 그곳을 그려 두었다. 여기, 밤, 선착장 위의 두 사람.")]},
            F("jacket_searched"), {"refresh": True}, {"seq": "p9_check"}]},
    {"id": "hook", "label_en": "Empty hook", "label_ko": "빈 갈고리",
     "do": [X("The hook. The jacket is in my bag now; it smelled of engine oil and nothing else.", "갈고리. 재킷은 이제 내 가방에 있다. 엔진 오일 냄새뿐이었다.")]},
    {"id": "tacklebox", "label_en": "Tackle box", "label_ko": "낚시 도구함",
     "do": [{"if": "!ev:ev_r2", "then": [{"closeup": "cu_c07_tackle_box"},
              X("The top tray holds lures. The lowest compartment is labeled in marker: ROSE: DON'T TOUCH. Under a rubber worm, a micro-cassette. The label: Oct 18.",
                "맨 위 트레이에는 루어. 가장 아래 칸엔 매직으로 쓴 라벨: 로즈: 손대지 마 (ROSE: DON'T TOUCH). 고무 벌레 밑에 마이크로카세트. 라벨: 10월 18일."),
              {"evidence": "ev_r2"},
              N("The tape she hid on the water. Smart. She knew they'd toss the house and never think about the lake.", "그녀가 물가에 숨긴 테이프. 영리했다. 사람들이 집은 뒤집어엎어도 호수는 생각도 못 할 거라는 걸 알고 있었다."),
              N("It was dry in the box. Her own recorder takes it. I sit on the bench and press play.", "도구함 안에서 말라 있었다. 그녀의 녹음기에 맞는다. 벤치에 앉아 재생 버튼을 누른다."),
              {"tape": "r2"}, F("r2_heard"), {"evidence": "ev_r2_content"}, {"evidence": "ev_r2_nine"},
              N("A nineteen-year-old, drunk, scrubbing a man's hair out of a grille at midnight, and the man himself somewhere on Nine, in a ditch, with his bicycle folded under him. A mother who came down in her coat, took the keys, and said not one word.",
                "자정에 취한 채 그릴에서 사람 머리카락을 문질러 떼어 내는 열아홉 살, 그리고 그 사람은 9번 도로 어딘가의 도랑에, 구겨진 자전거를 깔고 누워 있다. 코트를 걸치고 내려와 열쇠를 받아 들고, 한마디도 하지 말라고 한 어머니."),
              N("The girl on the tape is the one whose name was on a forged paper a week later.", "테이프 속의 소녀는, 일주일 뒤 위조된 서류에 이름이 올라간 바로 그 사람이다."),
              {"claim": ["C7", "There was a car on the road in October. (Verified on tape. Needs the road: the county report.)", "10월에 도로에 차가 있었다. (테이프로 검증됨. 도로 확인 필요: 카운티 보고서.)"]},
              {"seq": "p9_check"}]},
            {"else": [X("Lures, a rubber worm, and an empty compartment with her name on it.", "루어, 고무 벌레, 그리고 그녀의 이름이 붙은 빈 칸.")]}]},
    {"id": "almanac", "label_en": "Almanac page", "label_ko": "연감 한 장",
     "do": [{"if": "!ev:ev_almanac", "then": [X("Pinned high on the beam. I stand on the bench to unpin it.", "서까래 높이 꽂혀 있다. 벤치에 올라서서 핀을 뽑는다."), {"sfx": "paper"},
              {"paper": "d_almanac"}, {"evidence": "ev_almanac"}, {"seq": "p9_check"}]},
            {"else": [{"paper": "d_almanac"}]}]},
    {"id": "phone", "label_en": "Wall phone", "label_ko": "벽 전화기",
     "do": [X("An extension. The line is dead, but the cord is frayed in two places, like it's been pulled hard and often.", "구내 전화다. 회선은 끊겨 있지만, 코드가 두 군데 닳아 있다. 세게, 그리고 자주 잡아당긴 것처럼."),
            {"if": "r2_heard", "then": [N("Mom, it's me. He called from here.", "엄마, 나예요. 그는 여기서 전화했다.")]}]},
    {"id": "door_dock", "label_en": "To the dock", "label_ko": "선착장으로", "cursor": "go", "do": [{"go": "dock"}]},
  ]}

# the hall answering machine and Dana's box, in chapter 4
for h in rooms["hall"]["hotspots"]:
    if h["id"] == "answering_machine":
        h["do"] = [{"if": "ch4_started&!machine_heard", "then": [
                      {"closeup": "cu_c02_answering_machine_off"},
                      X("The cord is still coiled. I plug it in. A red light comes on. A tiny cassette is inside; it rewinds on its own.",
                        "코드는 아직 말려 있다. 플러그를 꽂는다. 빨간 불이 들어온다. 안에 조그만 카세트가 있다. 저절로 되감긴다."),
                      {"sfx": "click_far"}, {"tape": "machine"}, F("machine_heard"),
                      {"evidence": "ev_richard_motel"}, {"evidence": "ev_machine_bus"}, {"evidence": "ev_pete_call"},
                      N("Five fifty-five, a seat on the nine-fifteen for R. Marlow. I go back to the phone bill. Sixteen forty-eight: two minutes to Lakeshore Bus Lines. I'd circled the motel and walked right past it.",
                        "5시 55분, 9시 15분 버스에 R. 말로의 좌석 하나. 전화 요금 청구서로 돌아간다. 16시 48분: 레이크쇼어 버스에 2분. 모텔 통화에 동그라미를 치고 이건 그냥 지나쳤다."),
                      {"evidence": "ev_bill_bus"}, {"seq": "p10_check"}]},
                   {"if": "machine_heard", "then": [X("The red light, steady. Three messages. Beth was right not to erase them.", "빨간 불, 꾸준히. 메시지 셋. 베스가 지우지 말라고 한 게 옳았다.")]},
                   {"else": h["do"]}]

for h in rooms["living"]["hotspots"]:
    if h["id"] == "coffee_table_desk":
        h["do"] = [{"if": "ch4_started&!okafor_heard", "then": [
                      {"sfx": "box"},
                      X("Dana's box holds a second cassette, under the folders: TAPE 2: OKAFOR (APRIL '97). Dana kept talking to people after she stopped broadcasting.",
                        "다나의 상자 폴더 밑에 두 번째 카세트: 테이프 2: 오카포 (97년 4월). 다나는 방송을 그만둔 뒤에도 사람들과 계속 이야기를 나눴다."),
                      {"tape": "dana2"}, F("okafor_heard"), {"evidence": "ev_okafor"}, {"evidence": "ev_watch"}, {"evidence": "ev_depot_noshow"}, {"seq": "p8_check"}]}] + h["do"]

# ---------------------------------------------------------------- sequences
seq["ch4_start"] = [
  {"black": True}, {"card": "card_ch4"},
  F("ch4_started"), {"go": "landing"},
  N("Saturday afternoon. Grey light, the kind that doesn't come from anywhere. I slept two hours in the living room with my coat on.",
    "토요일 오후. 어디서 오는지 모를 잿빛. 거실에서 코트를 입은 채 두 시간 잤다."),
  N("Last night I knocked on a door in a lake that isn't there. This afternoon there's a real one.", "어젯밤엔 있지도 않은 호수에서 문을 두드렸다. 오늘 오후엔 진짜 문이 있다."),
  {"objective": "obj_lily"},
]
seq["p9_check"] = [
  {"if": "jacket_searched&ev:ev_r2&ev:ev_almanac&!p9_done", "then": [F("p9_done"),
     N("A key, a ticket, a tape and the moon's timetable. All of it out here, on the water, where nobody looks.", "열쇠, 승차권, 테이프, 그리고 달의 시간표. 전부 여기, 아무도 보지 않는 물가에 있었다."),
     {"objective": "obj_ch4"}, {"seq": "p10_check"}, {"seq": "p8_check"}]},
]
seq["p10_check"] = [
  {"if": "machine_heard&ev:ev_bus_stub&!k4_bus", "then": [{"link": "p10"}, F("k4_bus"), {"evidence": "ev_take_care_resolved"}, {"verify": "C2"}, {"seq": "ch4_check"}]},
  {"if": "machine_heard&!ev:ev_bus_stub", "then": [N("A seat on the bus. And no ticket in this house. Somebody had it.", "버스 좌석. 그런데 이 집엔 승차권이 없다. 누군가 갖고 있었다.")]},
]
seq["p8_check"] = [
  {"if": "okafor_heard&walkman_heard&ev:ev_almanac&!k2_arrival", "then": [
     N("Nine, nine-thirty, twelve minutes of road, a moon that rises at ten-fifty, and a call at twenty to midnight. Time to lay them out.",
       "아홉 시, 아홉 시 반, 12분의 길, 열 시 오십 분에 뜨는 달, 그리고 자정 이십 분 전의 신고. 펼쳐 놓을 때다."),
     {"timeline": "p8"}, F("k2_arrival"), {"evidence": "ev_timeline"}, {"verify": "C4"}, {"seq": "ch4_check"}]},
  {"if": "okafor_heard&!ev:ev_almanac", "then": [N("Nine-thirty at the church. I still need the moon.", "교회에서 아홉 시 반. 아직 달이 필요하다.")]},
]
seq["ch4_check"] = [
  {"if": "k4_bus&k2_arrival&r2_heard&!ch4_done", "then": [{"objective": "obj_ch4_end"}, {"seq": "ch4_end"}]},
]
seq["ch4_end"] = [  # 4.7 + the chapter-4 nightmare
  {"wait": 0.8}, {"go": "living"}, {"tint": 0.3},
  N("Night. R2 and the keys on the table. Through the window a pair of headlights crosses the far shore and goes out.",
    "밤. R2와 열쇠가 탁자 위에 있다. 창밖으로 건너편 호숫가를 헤드라이트 한 쌍이 가로질러 가다가 꺼진다."),
  {"sfx": "car_door", "db": -16.0},
  N("Somebody is watching the house. Mr. Voss, I'd guess. Beth said he'd keep an eye. Everybody in a town like this keeps an eye. The question is who they report to, and I think I know.",
    "누군가 이 집을 지켜보고 있다. 보스 씨겠지, 아마. 베스가 지켜봐 주겠다고 했으니까. 이런 동네에선 다들 지켜본다. 문제는 누구에게 보고하느냐인데, 짐작이 간다."),
  N("Tomorrow I have a locked drawer and a county report. And one question I haven't asked anyone, because there isn't anyone to ask.",
    "내일은 잠긴 서랍 하나와 카운티 보고서가 있다. 그리고 아직 아무에게도 묻지 못한 질문 하나. 물어볼 사람이 아무도 없으니까."),
  N("I close my eyes for a minute.", "잠깐 눈을 감는다."),
  {"black": True}, {"amb": "eerie_wind"}, {"cold": 0.8}, {"sfx": "ghostbreath", "db": -4.0}, {"wait": 1.0},
  {"flash": "H06_under_the_moon", "hold": 1.6},
  {"flash": "missing_rose_glitch_{lang}", "hold": 2.6},
  {"say": {"who": "lily_ghost", "en": "Still missing. Still. Still.", "ko": "아직도 실종. 아직도. 아직도."}},
  {"flash": "H07_helen_on_the_dock", "hold": 1.8},
  {"say": {"who": "rose_ghost", "en": "Tell it right. Not loud. Right.", "ko": "제대로 말해. 크게 말고. 제대로."}},
  {"flash": "H08_face_in_the_glass", "hold": 1.2},
  {"cold": 0.0}, {"tint": 0.0}, {"lightning": 0.6},
  F("ch4_done"),
  {"seq": "ch5_start"},
]

# chapter select hook used by game.start_ch4()
