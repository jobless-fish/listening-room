# Chapter 5: The Hearing. exec'd by build_content.py after ch4_content.py (shares rooms, seq, tapes, items,
# objectives, evidence, papers, links, L/N/X/F, T/LG from ch4).
# Sunday: the drawer (desk key), Dana's box second layer, P11 the road (link), dusk and Helen,
# P12 the interview, P13 the broadcast edit, three endings, the final tape, credits.

def H(en, ko): return L("helen", en, ko)
def P(en, ko): return L("producer", en, ko)

objectives.update({
  "obj_drawer":   {"en": "Sunday. The small brass key, the locked drawer in the study.", "ko": "일요일. 작은 황동 열쇠, 서재의 잠긴 서랍."},
  "obj_box2":     {"en": "Dana's box: the second layer.", "ko": "다나의 상자: 두 번째 층."},
  "obj_wait":     {"en": "Wait. Someone is coming up the drive.", "ko": "기다린다. 누군가 진입로를 올라오고 있다."},
  "obj_edit":     {"en": "The desk in the living room. Cut the broadcast.", "ko": "거실의 책상. 방송을 편집한다."},
})

evidence.update({
  "ev_receipt_headlight": ["Dale's Auto Body, Oct 21 '91: H. Hale, white '89 Escort, RIGHT headlight assembly, front fender.", "데일 자동차 정비소, 91년 10월 21일: H. 헤일, 흰색 89년식 에스코트, 우측 헤드라이트 어셈블리, 앞 펜더."],
  "ev_receipt_cash":      ["The same receipt: $412.00, PAID IN FULL: CASH.", "같은 영수증: $412.00, 전액 지불 완료: 현금."],
  "ev_obit":              ["County Courier, Oct 22 '91: Walter Kemp, 54, killed on his bicycle on County Road 9. Survived by a daughter, June.", "카운티 쿠리어, 91년 10월 22일: 월터 켐프(54), 카운티 로드 9번에서 자전거를 타다 사망. 유족으로 딸 준."],
  "ev_county_lens":       ["Report #91-1042: fragments of a RIGHT headlight lens, white paint transfer.", "보고서 #91-1042: 우측 헤드라이트 렌즈 파편, 흰색 페인트 흔적."],
  "ev_county_road":       ["Report #91-1042: County Road 9 near Lake Road, Fri Oct 18, about 23:15. Vehicle not identified. Open.", "보고서 #91-1042: 레이크 로드 인근 카운티 로드 9번, 10월 18일 금 약 23:15. 차량 미확인. 미해결."],
  "ev_road":              ["K3 · The road: a white Escort hit Walter Kemp on County Road 9. Helen paid cash to fix it. Rose had it on tape.", "K3 · 도로: 흰색 에스코트가 카운티 로드 9번에서 월터 켐프를 쳤다. 헬렌이 현금으로 수리비를 냈다. 로즈는 그걸 테이프에 담았다."],
  "ev_admission":         ["Helen's statement, on tape, in Richard's chair.", "헬렌의 진술, 테이프에, 리처드의 의자에서."],
})

papers.update({
  "d_body_shop": {"title_en": "Receipt, the locked drawer", "title_ko": "영수증, 잠긴 서랍",
                  "ko": "데일 자동차 정비소 (DALE'S AUTO BODY)\n1991년 10월 21일\n고객: H. HALE\n\n1989 포드 에스코트(흰색)\n  앞 펜더\n  우측 헤드라이트 어셈블리\n  도장 보수\n\n합계: $412.00\n전액 지불 완료: 현금"},
  "d_obit": {"title_en": "Clipping, kept folded", "title_ko": "신문 스크랩, 접힌 채",
             "ko": "카운티 쿠리어 (COUNTY COURIER), 1991년 10월 22일\n\n릿지 초등학교에서 22년간 관리인으로 일해 온 월터 켐프(54세)가 금요일 밤 카운티 로드 9번 도로에서 자전거를 타던 중 사망했다. 보안관 대원들은 운전자에 관한 제보를 구하고 있다.\n\n유족으로는 딸 준이 있다."},
  "d_county_report": {"title_en": "Incident report, Dana's box", "title_ko": "사건 보고서, 다나의 상자",
                      "ko": "카운티 보안관서 사건 보고서 #91-1042\n\n자전거 치사 충돌 사고.\n레이크 로드 인근 카운티 로드 9번 도로.\n1991년 10월 18일 금요일 약 23:15.\n\n피해자: 월터 켐프, 54세.\n수거된 증거: 우측 헤드라이트 렌즈 파편, 흰색 페인트 전이 흔적, 타이어 자국.\n\n차량 신원 미확인.\n상태: 미해결."},
})

# ---------------------------------------------------------------- the drawer (study, Sunday)
for h in rooms["study"]["hotspots"]:
    if h["id"] == "drawer_locked":
        h["do"] = [
          {"if": "drawer_opened", "then": [X("Receipts, a letter opener, a spare ribbon. The clipping folded small enough to forget.", "영수증, 편지 봉투칼, 여분의 리본. 잊어버릴 수 있을 만큼 작게 접힌 스크랩.")]},
          {"if": "item:desk_key", "then": [
             {"sfx": "key_lock"}, {"wait": 0.6}, {"sfx": "drawer"}, {"take": "desk_key"},
             {"closeup": "cu_c14_study_drawer"},
             X("Folded papers. A rubber-banded stack of receipts, a letter opener, a yellowed clipping. Under it all, a spare typewriter ribbon in a paper envelope.",
               "접힌 서류들. 고무줄로 묶인 영수증 뭉치, 편지 봉투칼, 누렇게 바랜 신문 스크랩. 그 모든 것 아래에는 종이봉투에 든 여분의 타자기 리본."),
             N("The drawer she locked, and the jacket her son left behind. Eight years, and nobody ever put the two together. Nobody wanted to.",
               "그녀가 잠가 둔 서랍, 그리고 그녀의 아들이 두고 간 재킷. 8년 동안 누구도 그 둘을 이어 보지 않았다. 아무도 그러고 싶지 않았다."),
             {"paper": "d_body_shop"}, {"evidence": "ev_receipt_headlight"}, {"evidence": "ev_receipt_cash"},
             N("Three days after the eighteenth. A right headlight. Cash.", "18일에서 사흘 뒤. 우측 헤드라이트. 현금."),
             {"paper": "d_obit"}, {"evidence": "ev_obit"},
             N("She kept it. Folded small, under the receipts. You don't keep a stranger.", "그녀는 이걸 간직했다. 작게 접어서, 영수증 밑에. 모르는 사람 기사는 간직하지 않는다."),
             F("drawer_opened"),
             N("Dana had a sheriff's report she never aired. It's in the box, under the tray I didn't lift.", "다나에게는 방송하지 않은 보안관 보고서가 있었다. 상자 안, 내가 들어 올리지 않은 칸 밑에."),
             {"objective": "obj_box2"}, {"seq": "p11_check"}]},
          {"else": [{"sfx": "locked"}, X("Locked. A small brass lock.", "잠겨 있다. 작은 황동 자물쇠.")]},
        ]

for h in rooms["living"]["hotspots"]:
    if h["id"] == "coffee_table_desk":
        h["do"] = [
          {"if": "ch5_started&drawer_opened&!ev:ev_county_road", "then": [
             {"sfx": "box"},
             X("Under the tray of cassettes, a second layer: carbon copies, a county seal, a rubber stamp in purple. OPEN.",
               "카세트 칸 밑에 두 번째 층: 먹지 사본들, 카운티 직인, 보라색 고무도장. 미해결(OPEN)."),
             {"paper": "d_county_report"}, {"evidence": "ev_county_lens"}, {"evidence": "ev_county_road"},
             N("Dana had the road. She had the road and not the car. I have the car.", "다나는 도로를 갖고 있었다. 도로는 있었고 차는 없었다. 나에겐 차가 있다."),
             {"seq": "p11_check"}]},
          {"if": "ch5_started&!drawer_opened", "then": [X("Dana's box. Something heavier under the tray, but the drawer first.", "다나의 상자. 칸 밑에 뭔가 더 무거운 게 있지만, 서랍이 먼저다.")]},
          {"if": "edit_ready&!ending_done", "then": [{"seq": "p13"}]},
        ] + h["do"]

# ---------------------------------------------------------------- P11 the road
links["p11"] = {
  "title_en": "P11 · C7: \"There was a car on the road.\" Which road, which car?",
  "title_ko": "P11 · C7: \"도로에 차가 있었다.\" 어느 도로, 어느 차?",
  "intro": [N("A report with no car. A receipt with no road. A tape with both, if you listen to it like a sheriff.",
              "차가 없는 보고서. 도로가 없는 영수증. 보안관처럼 들으면, 둘 다 있는 테이프 하나.")],
  "slots": [
    {"prompt_en": "The car · what the report found, and what Dale's fixed.", "prompt_ko": "차 · 보고서가 찾은 것, 그리고 데일이 고친 것.",
     "need": ["ev_county_lens", "ev_receipt_headlight"],
     "solved": [N("A right headlight lens in the ditch. A right headlight assembly on Helen's bill. Same week. Same white paint.",
                  "도랑엔 우측 헤드라이트 렌즈. 헬렌의 청구서엔 우측 헤드라이트 어셈블리. 같은 주. 같은 흰 페인트.")]},
    {"prompt_en": "The road · where the report happened, and where Jace said he hit something.", "prompt_ko": "도로 · 보고서의 사고 장소, 그리고 제이스가 뭔가를 쳤다고 한 곳.",
     "need": ["ev_county_road", "ev_r2_nine"],
     "solved": [N("Twenty-three fifteen on County Road 9. Twenty-one minutes later, on the boathouse phone, at one-thirty on Rose's tape, a boy says 'On Nine.'",
                  "카운티 로드 9번, 23시 15분. 그로부터 21분 뒤, 보트하우스 전화로, 로즈의 테이프 1분 30초에서 소년이 말한다. '9번 도로에서.'")]},
    {"prompt_en": "The morning after · who else saw the car?", "prompt_ko": "다음 날 아침 · 그 차를 본 사람이 또 있나?",
     "optional": True, "need": ["ev_lily_sketch"],
     "solved": [N("October nineteenth, by the boathouse: one headlight dark, the front crumpled. Lily drew it and wrote 'ask him'. She never got to.",
                  "10월 19일, 보트하우스 옆: 헤드라이트 하나가 꺼졌고 앞이 찌그러졌다. 릴리는 그걸 그리고 '물어볼 것'이라 썼다. 끝내 묻지 못했다.")]},
    {"prompt_en": "What she knew when she paid.", "prompt_ko": "돈을 낼 때 그녀가 알던 것.",
     "optional": True, "need": ["ev_receipt_cash", "ev_obit"],
     "solved": [N("The obituary ran on the twenty-second. The receipt is dated the twenty-first. She paid cash, and then she read about him over coffee.",
                  "부고는 22일에 실렸다. 영수증은 21일자. 그녀는 현금을 냈고, 그다음에 커피를 마시며 그의 기사를 읽었다.")]},
  ],
  "pool": ["ev_county_lens", "ev_county_road", "ev_receipt_headlight", "ev_receipt_cash", "ev_obit", "ev_r2_nine", "ev_r2_content",
           "ev_lily_sketch", "ev_bus_stub", "ev_keys", "ev_almanac", "ev_timeline"],
  "wrong": N("Those two don't touch. Not yet.", "그 둘은 맞닿지 않는다. 아직은."),
  "hint": [X("What does the county report say about the car?", "카운티 보고서는 그 자동차에 대해 뭐라고 하지?"),
           X("Dale's Auto Body fixed a headlight. Which one, and for whom?", "데일 자동차 정비소가 헤드라이트를 고쳤어. 어느 쪽이고, 누구를 위해서였지?"),
           X("Rose's tape says 'On Nine.' Which road did the report mention?", "로즈의 테이프에서 'On Nine'이라고 해. 보고서에 언급된 도로는 어디지?")],
}

seq["p11_check"] = [
  {"if": "drawer_opened&ev:ev_county_road&!k3_road", "then": [
     {"link": "p11"}, F("k3_road"), {"evidence": "ev_road"}, {"verify": "C7"}, {"closeup": "cu_c15_white_car"},
     N("A man on a bicycle, thrown into the ditch and left there. A white car with a broken headlight. Three days later, a woman paid four hundred and twelve dollars in cash to fix it. And a girl with a tape recorder on the boathouse dock, who knew.",
       "자전거를 탄 남자, 도랑에 처박힌 채 버려진. 헤드라이트가 깨진 흰색 자동차. 사흘 뒤, 한 여자가 그것을 고치려고 현금으로 412달러를 냈다. 그리고 보트하우스 선착장에서 녹음기를 든 소녀, 그 사실을 알고 있던 소녀."),
     N("That's the motive. Not shame. Shame was the cover story. The road.", "이것이 동기다. 수치심이 아니라. 수치심은 덮개였다. 그 도로다."),
     {"seq": "dusk"}]},
]

# ---------------------------------------------------------------- dusk, Helen
seq["dusk"] = [
  {"wait": 0.6}, {"go": "hall"}, {"tint": 0.35}, {"objective": "obj_wait"},
  X("Late afternoon. Gravel. Mr. Voss's truck backs out of the drive; a small wave.", "늦은 오후. 자갈길. 보스 씨의 트럭이 진입로에서 후진해 나간다. 작은 손 인사."),
  {"sfx": "gravel", "db": -10.0}, {"wait": 1.4},
  X("Half an hour later, a different set of headlights. A car door. Steps on the porch.", "삼십 분 뒤, 다른 헤드라이트 불빛. 차 문 소리. 현관 계단을 오르는 발소리."),
  {"sfx": "car_door", "db": -8.0}, {"wait": 0.8}, {"sfx": "footsteps", "db": -10.0}, {"wait": 1.0}, {"sfx": "knock", "db": -4.0},
  X("The knock is polite.", "노크는 정중하다."),
  N("I didn't call her. I didn't write to her lawyer. I think somebody saw a light in this house.", "내가 부른 게 아니다. 그녀의 변호사에게 편지를 쓴 것도 아니다. 누군가 이 집에서 불빛이 새어 나가는 걸 본 거겠지."),
  N("I can let her in, or I can let her stand on the porch. She's stood in the cold before.", "들여보낼 수도 있고, 현관에 세워 둘 수도 있다. 그녀는 전에도 추위 속에 서 있어 본 사람이다."),
  {"choice": {"options": [
     {"en": "Open the door.", "ko": "문을 연다.", "do": [{"sfx": "door_open"}]},
     {"en": "Let her stand there a while.", "ko": "잠시 세워 둔다.", "do": [
        {"wait": 2.0}, {"sfx": "knock", "db": -8.0}, {"wait": 2.5},
        N("A minute. Two. She doesn't knock a third time. She doesn't leave either. I open the door.", "1분. 2분. 그녀는 세 번째로 노크하지 않는다. 떠나지도 않는다. 문을 연다."),
        {"sfx": "door_open"}]}], "auto": 0}},
  {"closeup": "cu_c16_porch_door"},
  X("Helen Hale is in her fifties, in a gray wool coat, hands folded, composed. Good shoes, lipstick put on in the car. Good perfume, and under it something chemical: the pills.",
    "헬렌 헤일은 쉰 살 안팎으로, 회색 모직 코트를 입고 두 손을 모은 채 침착하다. 좋은 구두, 차 안에서 바른 립스틱. 좋은 향수, 그리고 그 밑에 깔린 약품 냄새: 알약이다."),
  X("She does not look at me. She looks past me, at the hall, at the answering machine.", "그녀는 나를 보지 않는다. 내 어깨 너머, 복도와 자동응답기를 본다."),
  H("You've plugged that in.", "저걸 연결해 놓으셨군요."),
  H("I have a lawyer who tells me not to speak to you. I have a conscience that doesn't. May I smoke?", "변호사는 당신과 말하지 말라고 하더군요. 제 양심은 그러지 말라고 하고요. 담배 피워도 될까요?"),
  {"wait": 1.0},
  H("No. Of course not. May I sit?", "아니죠. 물론 안 되겠죠. 앉아도 될까요?"),
  {"sfx": "footsteps", "db": -12.0}, {"go": "study"}, {"tint": 0.55},
  {"closeup": "cu_c17_two_chairs"},
  X("The study. She sits in Richard's chair. She looks at the typewriter for a long moment.", "서재. 그녀는 리처드의 의자에 앉는다. 한참 동안 타자기를 바라본다."),
  {"interview": True},
  {"if": "interview_early", "then": [
     {"sfx": "car_door", "db": -8.0}, {"wait": 1.0},
     X("Her car starts. The headlights sweep across the study window and go out.", "차에 시동이 걸린다. 헤드라이트 불빛이 서재 창을 훑고 지나가 꺼진다.")]},
  {"else": [
     {"sfx": "car_door", "db": -10.0}, {"wait": 1.0},
     X("The car backs out. The headlights sweep across the study window and go out.", "차가 후진해 나간다. 헤드라이트 불빛이 서재 창을 훑고 지나가 꺼진다.")]},
  {"if": "admission_clip", "then": [{"evidence": "ev_admission"}]},
  N("Four days to air. Twenty-six minutes. I go and sit at the desk.", "방송까지 나흘. 26분. 책상에 가서 앉는다."),
  F("edit_ready"), {"objective": "obj_edit"},
]

# ---------------------------------------------------------------- P12 the interview
interview = {
  "intro": [X("The board: everything I have, in the order I found it. The recorder in my hand.", "보드: 내가 가진 전부, 찾은 순서대로. 손에는 녹음기.")],
  "opening": {
    "a": {"en": "\"I'll leave the recorder running.\"", "ko": "\"녹음기는 계속 켜 두겠습니다.\""},
    "b": {"en": "\"I'll put it on the desk where you can see it.\"", "ko": "\"보이시는 책상 위에 올려 두겠습니다.\""},
    "a_reply": [H("Of course you will. You people always do.", "그러시겠죠. 당신들은 늘 그러니까."), {"wait": 0.8}, H("Go on.", "계속하세요.")],
    "b_reply": [X("She notices.", "그녀가 알아차린다."), H("You could have hidden it.", "숨겨 둘 수도 있었을 텐데요."), {"wait": 0.8}, H("Thank you.", "고마워요.")],
  },
  "layer1": [H("Rose was a troubled girl. She got herself pregnant, she was ashamed, and the lake took her. Lily went after her. That is what happened. That is what Pete wrote.",
               "로즈는 문제가 있던 아이였어요. 애를 가졌고, 부끄러워했고, 호수가 그 애를 데려갔죠. 릴리가 뒤따라 갔고요. 그게 일어난 일이에요. 피트가 쓴 것도 그거고요.")],
  "layer2_intro": [H("I have told myself for eight years that I was protecting a family. I had one son and two stepdaughters who didn't want me. I had a husband who believed what was put in front of him, and couldn't do much else by then. Not at the bank, not in bed. I did what a mother does.",
                     "8년 동안 저는 가족을 지키는 거라고 스스로에게 말해 왔어요. 제겐 아들 하나, 그리고 저를 원치 않는 의붓딸 둘이 있었죠. 눈앞에 놓인 것만 믿는 남편이 있었고요. 그 무렵엔 그 밖엔 할 줄 아는 게 별로 없었죠. 은행에서도, 침대에서도. 저는 어미가 하는 일을 한 거예요.")],
  "talk": [
    {"id": "rose", "en": "Ask about Rose.", "ko": "로즈에 대해 묻는다.", "need_open": 0,
     "lines": [H("She was clever. Cleverer than I was comfortable with. She recorded everything. The house was never private. You couldn't pour a drink or have a fight with your husband without it ending up on a cassette.",
                 "영리한 아이였어요. 제가 편하게 느끼기엔 너무 영리했죠. 뭐든 녹음했어요. 그 집엔 사생활이란 게 없었어요. 술 한 잔을 따르거나 남편과 싸우기만 해도 카세트에 남았죠.")]},
    {"id": "jace", "en": "Ask about Jace.", "ko": "제이스에 대해 묻는다.", "need_open": 0,
     "lines": [H("My son is a private man. He lives far away. We do not speak. He sends a card at Christmas with no return address. He drank; I'm told he's stopped. I'm told a lot of things.",
                 "제 아들은 사적인 사람이에요. 멀리 살아요. 우린 이야기를 안 해요. 크리스마스에 보내는 주소 없는 카드 한 장. 술을 마셨죠. 끊었다고 들었어요. 듣는 건 많아요."),
               X("Her hands tighten, once.", "그녀의 두 손이 한 번 꽉 조여진다.")]},
    {"id": "go_on", "en": "Say nothing. Let her go on.", "ko": "아무 말도 하지 않고 계속하게 둔다.", "need_open": 0,
     "lines": [H("People need a story to survive a thing like this. I gave them a simple one. A town will swallow anything simple.",
                 "사람들은 이런 일을 견디려면 이야기가 필요해요. 저는 그들에게 단순한 이야기를 줬죠. 동네는 단순한 거라면 뭐든 삼켜요.")]},
    {"id": "protect", "en": "Ask what she was protecting.", "ko": "무엇을 지키려 했는지 묻는다.", "need_open": 2,
     "lines": [H("I had already lost one husband to a headline. I had read what you people write. Pete Lund had a box ready for me in 1976, the widow, and he kept it in a drawer for fifteen years.",
                 "저는 이미 한 번 남편을 헤드라인에 잃었어요. 당신 같은 사람들이 쓰는 걸 읽어 봤죠. 피트 룬드는 1976년에 저를 위한 상자를 이미 준비해 뒀어요, 미망인이라는 상자를요. 그리고 그걸 15년 동안 서랍에 넣어 뒀죠."),
               H("In seventy-six they had me pushing Frank off that ladder so I could f[censor]uc[/censor]k the fire department in peace. I knew what the next box would be.",
                 "76년엔 제가 소방대 새[censor]끼[/censor]들이랑 마음 놓고 붙어먹으려고 프랭크를 사다리에서 밀었다고들 했죠. 다음 상자가 뭘지 저는 알았어요.")]},
    {"id": "bus", "en": "Ask about the bus.", "ko": "버스에 대해 묻는다.", "need_open": 2,
     "lines": [H("It was meant to be Dayton. Carol's. Rose would have been angry for a year and then she'd have gone back to school. That's all I wanted.",
                 "데이턴으로 가게 돼 있었어요. 캐롤네로요. 로즈는 일 년쯤 화를 냈겠지만 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요."),
               X("She looks at her hands.", "자기 손을 내려다본다."),
               H("I wanted her out of the room where my son could be ruined. Out of the house, out of the county, out of earshot.",
                 "제 아들이 망가질 수도 있는 방에서 그 애를 치우고 싶었어요. 집 밖으로, 카운티 밖으로, 들리지 않는 곳으로.")]},
  ],
  "evidence": [
    {"id": "E1", "en": "The forged clinic record", "ko": "위조된 진료소 기록", "have": "k1_forgery", "gain": 1,
     "lines": [X("She goes quiet. Reads it. Puts it down.", "그녀가 조용해진다. 읽는다. 내려놓는다."),
               H("Where did you find that?", "어디서 찾으셨죠?"),
               P("The clinic closed in June of 1990.", "그 진료소는 1990년 6월에 문을 닫았습니다."),
               H("I know when the clinic closed.", "진료소가 언제 문 닫았는지는 저도 알아요."), {"wait": 0.8},
               H("Anyone could have checked. Nobody did. Do you know why? Because it was a sad story, and nobody checks a sad story. Least of all a man.",
                 "누구든 확인할 수 있었어요. 아무도 안 했죠. 왜인지 아세요? 슬픈 이야기였으니까요. 슬픈 이야기는 아무도 확인하지 않아요. 남자는 더더욱요."),
               H("Show a man his daughter's name next to the word pregnant and he stops reading. Richard read it twice and never once looked at the date.",
                 "남자한테 자기 딸 이름 옆에 '임신'이라는 단어를 보여 주면 거기서 읽기를 멈춰요. 리처드는 그걸 두 번 읽고도 날짜는 한 번도 안 봤어요.")]},
    {"id": "E2", "en": "The typewriter match", "ko": "타자기 일치", "have": "k1b_typewriter", "requires": "E1", "gain": 0,
     "deflect": [H("Typewriters are common.", "타자기는 흔하죠.")],
     "lines": [H("Richard's Royal. He typed his invoices on it.", "리처드의 로열이에요. 그이가 청구서를 이걸로 쳤죠."),
               X("She looks at the machine.", "그녀가 기계를 바라본다."),
               H("I typed it. In this chair. I want you to know I typed it slowly.", "제가 쳤어요. 이 의자에 앉아서요. 천천히 쳤다는 것만은 알아주셨으면 해요.")]},
    {"id": "E3", "en": "\"Dawn\" against 23:40", "ko": "\"새벽\" 대 23:40", "have": "ev:ev_dawn_vs_2340", "requires": "E1", "gain": 1,
     "deflect": [H("I called when I could.", "연락할 수 있을 때 했어요.")],
     "lines": [H("\"At dawn.\" Pete asked me when I found them and I said dawn, because it sounded like waking. Pete liked it. Pete liked anything I gave him.",
                 "\"새벽에요.\" 피트가 제가 그 애들을 언제 발견했냐고 물어서 새벽이라고 했어요. 깨어나는 것처럼 들리니까요. 피트는 그 말을 좋아했어요. 피트는 제가 주는 건 뭐든 좋아했죠."),
               H("I gave him a great deal that week; you'll have worked out what. He wrote \"dawn\".", "그 주에 저는 그 사람한테 많은 걸 줬어요. 뭔지는 짐작하시겠죠. 그 사람은 '새벽'이라고 썼어요."),
               {"wait": 0.8}, H("I called when I could.", "연락할 수 있을 때 했어요.")]},
    {"id": "E6", "en": "The timeline: two hours on the dock", "ko": "시간표: 선착장에서의 두 시간", "have": "k2_arrival", "requires": "E3", "gain": 1,
     "deflect": [H("I don't know what the moon was doing. I wasn't looking at the moon.", "달이 어땠는지는 몰라요. 달을 보고 있지 않았으니까요.")],
     "lines": [P("Rose's watch stopped at four minutes past nine. You left the church at nine-thirty. The sheriff's log has your call at twenty to twelve.", "로즈의 시계는 9시 4분에 멈췄습니다. 당신은 9시 반에 교회를 나섰고요. 보안관 일지에 당신의 신고는 11시 40분입니다."),
               H("...", "..."),
               P("Nearly two hours. And Lily says the moon was on your face.", "거의 두 시간입니다. 그리고 릴리는 달빛이 당신 얼굴에 비치고 있었다고 합니다."),
               H("...Lily said that?", "...릴리가 그렇게 말했나요?"),
               P("On a tape.", "테이프에서요."),
               H("I stood there. I counted the minutes. I thought, if I call, the sheriff comes, and the sheriff asks where Jace is.",
                 "거기 서 있었어요. 분을 세면서요. 전화하면 보안관이 오고, 보안관은 제이스가 어디 있느냐고 물을 거라고 생각했죠."),
               X("She closes her eyes.", "눈을 감는다."),
               H("They were already in the reeds. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over her mouth was full of weed and her lips were blue.",
                 "그 애들은 이미 갈대 사이에 있었어요. 둘 다 엎드린 채로요. 릴리는 아직 로즈의 소매를 한 움큼 쥐고 있었어요. 로즈를 뒤집었더니 입안에 수초가 가득했고 입술이 파랬어요."),
               H("I knew. I knew when I came down the path.", "알았어요. 오솔길을 내려올 때 알았어요."), {"wait": 0.8},
               H("I took one of my pills. Then I stood there till the moon came up, and after.", "약을 하나 먹었어요. 그리고 달이 뜰 때까지, 뜬 뒤에도, 거기 서 있었죠.")]},
    {"id": "E5", "en": "The receipt and the county report", "ko": "영수증과 카운티 보고서", "have": "k3_road", "layer3": True, "gain": 0,
     "lines": [H("Jace had been drinking since four. He came home with that man's hair in the grille. He held the hose. I scrubbed.",
                 "제이스는 오후 네 시부터 마시고 있었어요. 그 남자 머리카락을 그릴에 매단 채 집에 왔어요. 그 애는 호스를 들었고, 문지른 건 저예요."),
               H("Walter Kemp had a daughter. June. I read it in the paper over coffee, every word, the way you read about a stranger.",
                 "월터 켐프에게는 딸이 있었어요. 준. 신문에서 커피를 마시며 한 글자도 빼지 않고 읽었어요, 모르는 사람 이야기를 읽듯이요."),
               {"wait": 0.8},
               H("I paid cash for the fender. Dale asked me no questions. That's what cash is for.", "펜더 값은 현금으로 냈어요. 데일은 아무것도 묻지 않았죠. 현금이란 게 그러라고 있는 거예요.")]},
    {"id": "E4", "en": "Rose's tape from the boathouse (R2)", "ko": "보트하우스에서 녹음된 로즈의 테이프 (R2)", "have": "r2_heard", "layer3": True, "gain": 0,
     "lines": [X("I play the clip. The boy's voice fills the study.", "클립을 재생한다. 소년의 목소리가 서재를 채운다."),
               {"sfx": "deck_button", "db": -6.0},
               L("jace", "Mom. Mom, it's me. I... I hit something. On Nine.", "엄마. 엄마, 나예요. 내가... 내가 뭘 쳤어요. 9번 도로에서."),
               {"sfx": "deck_button", "db": -6.0}, {"wait": 1.2},
               X("She does not move for a long time.", "그녀는 오랫동안 움직이지 않는다."),
               H("That's him. He sounds eleven.", "저 애예요. 열한 살처럼 들리네요."),
               H("I said \"not one word.\" Rose heard it. That's the thing. She heard it. That's the thing I have to carry into the next room.",
                 "제가 \"한마디도 하지 마.\"라고 했죠. 로즈가 그걸 들었어요. 그게 문제예요. 그 애가 들었다는 것. 그게 제가 다음 방으로 짊어지고 가야 할 거예요."),
               P("Rose was going to the sheriff on Monday.", "로즈는 월요일에 보안관에게 갈 예정이었습니다."),
               H("Yes.", "그래요."),
               P("And Lily?", "그럼 릴리는요?"),
               X("Her voice breaks, finally.", "마침내 목소리가 갈라진다."),
               H("Lily was eighteen. She went down the path in her socks.", "릴리는 열여덟이었어요. 양말 바람으로 오솔길을 내려갔죠.")]},
    {"id": "E7", "en": "Lily's last drawing: two figures on the dock", "ko": "릴리의 마지막 그림: 선착장 위의 두 사람", "have": "ev:ev_lily_last", "layer3": True, "gain": 0,
     "lines": [X("She looks at the page for a long time. She doesn't touch it.", "그녀는 그 장을 오래 바라본다. 손대지 않는다."),
               H("He was supposed to drive her to the depot. That's all he had to do. Drive her to the depot.", "그 애는 로즈를 터미널에 데려다주기만 하면 됐어요. 그게 다였어요. 터미널에 데려다주는 것."),
               H("When I came down the path his car was gone. His jacket was on the hook. I didn't ask him.", "오솔길을 내려왔을 때 그 애 차는 없었어요. 재킷은 갈고리에 걸려 있었고요. 저는 묻지 않았어요."),
               {"wait": 0.8},
               H("I have never asked him. Eight years. That's the one question I've kept for myself.", "한 번도 묻지 않았어요. 8년 동안. 그게 제가 저 자신을 위해 남겨 둔 유일한 질문이에요."),
               P("Did he push her?", "그가 밀었습니까?"),
               H("I don't know. I made sure I would never know.", "몰라요. 절대 알 수 없게 제가 만들었어요.")]},
  ],
  "misstep": [{"sfx": "glitch", "db": -14.0}, H("Not like that.", "그렇게 말고요.")],
  "end_early": [H("We're done.", "이만 하죠."),
                X("She stands, buttons her coat.", "그녀가 일어서서 코트 단추를 채운다."),
                H("You'll forgive me. Or you won't, and you'll put that on the radio too.", "양해해 주세요. 아니면 마시든가요. 그것도 라디오에 내보내시겠죠.")],
  "final": {
    "ask": {"en": "▶ Let her ask her question.", "ko": "▶ 그녀가 묻게 둔다."},
    "lines": [H("You'll put me in a box, won't you. The widow. The stepmother. The cold b[censor]itc[/censor]h who f[censor]ucke[/censor]d the reporter. You people always have a box.",
                "저를 상자에 넣으시겠죠, 그렇죠. 미망인. 계모. 기자 새[censor]끼[/censor]랑 붙어먹은, 피도 눈물도 없는 썅[censor]년[/censor]. 당신들은 늘 상자가 있잖아요."),
              H("What will you put on the air?", "방송에는 무엇을 내보내실 건가요?")],
    "options": [
      {"en": "\"Only what I can prove.\"", "ko": "\"제가 증명할 수 있는 것만요.\"", "flag": "reply_proof",
       "lines": [{"wait": 0.6}, H("Good. Then you'll be the first.", "좋아요. 그럼 당신이 처음이겠네요.")]},
      {"en": "\"I don't know yet.\"", "ko": "\"아직 모르겠습니다.\"", "flag": "reply_unknown",
       "lines": [{"wait": 0.6}, H("No. Nobody does, the night before.", "그렇겠죠. 전날 밤엔 아무도 몰라요.")]},
      {"en": "\"What you tell me to.\"", "ko": "\"시키시는 대로요.\"", "flag": "reply_obey",
       "lines": [H("No. That's what I did to Pete.", "아니. 그건 내가 피트에게 한 짓이에요."),
                 X("She looks at me for the first time.", "그녀가 처음으로 나를 바라본다.")]},
    ]},
  "admission": [H("Put it on. All of it. I'm tired of being the widow.", "내보내세요. 전부 다요. 미망인으로 사는 것도 이제 지쳤어요."),
                X("She leans toward the recorder.", "녹음기 쪽으로 몸을 기울인다."),
                H("My name is Helen Hale. I typed a false record about my stepdaughter. I covered for my son. I stood on that dock for two hours. I would like you to say that I said so.",
                  "제 이름은 헬렌 헤일입니다. 저는 의붓딸에 대한 허위 기록을 타자로 쳤습니다. 저는 제 아들을 감쌌습니다. 저는 그 선착장에 두 시간 동안 서 있었습니다. 제가 그렇게 말했다고 전해 주셨으면 합니다.")],
  "no_admission": [H("Turn it off.", "꺼 주세요."), {"wait": 0.6},
                   H("You've had enough of me for one night. Most men do.", "하룻밤에 저를 감당하기엔 이 정도면 충분하죠. 남자들은 대개 그래요.")],
  "goodbye": {
    "lines": [X("She gets up slowly. At the door, she stops.", "그녀가 천천히 일어난다. 문가에서 멈춘다."),
              H("I don't suppose they'll let me hear it before it airs.", "방송 전에 제가 들어 볼 수 있게 해 주지는 않겠죠.")],
    "options": [
      {"en": "\"Yes. I'll play it for you.\"", "ko": "\"네, 들려드리겠습니다.\"", "lines": [H("Then I'll wear a coat.", "그럼 코트를 입고 오죠."), F("promised_helen")]},
      {"en": "\"No.\"", "ko": "\"아니요.\"", "lines": [H("No. Pete never did either.", "그렇죠. 피트도 그런 적 없었어요.")]},
      {"en": "\"I haven't decided.\"", "ko": "\"아직 정하지 못했습니다.\"", "lines": [H("That's the most honest thing anyone has said in this house.", "이 집에서 누가 한 말 중에 제일 정직하네요.")]},
    ]},
}

# ---------------------------------------------------------------- P13 the broadcast
def SEG(id, en, ko, m, need, ver, note_en, note_ko):
    return {"id": id, "en": en, "ko": ko, "min": m, "need": need, "verified": ver, "note_en": note_en, "note_ko": note_ko}
broadcast = {
  "title_en": "P13 · The broadcast · 26 minutes, 24 of them yours", "title_ko": "P13 · 방송 · 26분, 그중 24분이 내 몫",
  "max_min": 24, "max_n": 6,
  "intro": [N("Twenty-six minutes. Two go to the station ID and the news. Six segments at most. What I put on the reel is the case.",
              "26분. 2분은 방송국 안내와 뉴스 몫이다. 세그먼트는 최대 여섯 개. 릴에 올리는 것이 곧 논거다."),
            X("✓ verified · ? unverified · — not found", "✓ 검증됨 · ? 미검증 · — 찾지 못함")],
  "segments": [
    SEG("S1", "The Forged Record", "위조된 기록", 4, "k1_forgery", True, "Clinic closed; typewriter match.", "진료소 폐쇄; 타자기 일치."),
    SEG("S2", "Dawn and 23:40", "새벽과 23:40", 3, "k2_arrival", True, "The coroner's watch, the potluck, the log: two hours on the dock.", "검시관의 시계, 포틀럭, 일지: 선착장에서의 두 시간."),
    SEG("S3", "The Tape from the Boathouse", "보트하우스의 테이프", 4, "r2_heard", True, "Rose's own recording, found in her hiding place.", "로즈 본인의 녹음, 그녀의 은신처에서 발견."),
    SEG("S4", "The Car on County Road 9", "카운티 로드 9번 도로의 자동차", 3, "k3_road", True, "Report, receipt.", "보고서, 영수증."),
    SEG("S5", "The Bus Ticket", "버스 표", 3, "k4_bus", True, "Phone bill, the depot, the stub.", "통화 내역서, 정류장, 표 쪼가리."),
    SEG("S6", "Helen's Statement", "헬렌의 진술", 5, "admission_clip", True, "Only if she said it on tape.", "그녀가 테이프에 말했을 때만."),
    SEG("S7", "The Sisters' Voices", "자매의 목소리", 4, "", False, "The ghost fragments on R3 and the Walkman. Nobody can check them.", "R3와 워크맨의 유령 조각들. 아무도 확인할 수 없다."),
    SEG("S8", "Pete Lund's Call", "피트 룬드의 전화", 4, "pete_called", True, "The confession about 'a close family friend'.", "'가까운 가족의 친구'에 대한 고백."),
  ],
  "hint": [X("Four things have been verified. Which segments are those?", "확인된 것은 네 가지야. 어느 세그먼트들이지?"),
           X("Some of what you heard can't be proved. Leave it out of the argument.", "들은 것 중에는 증명할 수 없는 것도 있어. 그건 논거에서 빼."),
           X("Pick the facts, not the feelings.", "감정이 아니라 사실을 골라.")],
  "name": {"prompt": N("Name the driver on air?", "방송에서 운전자의 이름을 밝히겠습니까?"),
           "a": {"en": "Name Jace Hale", "ko": "제이스 헤일의 이름을 밝힌다"},
           "b": {"en": "Say \"the driver\"", "ko": "\"운전자\"라고 말한다"}},
}

seq["p13"] = [
  {"tint": 0.6},
  N("Night. Every tape I have, in a row on Richard Marlow's coffee table. Dana's deck. A razor blade and splicing tape.",
    "밤. 가진 테이프 전부가 리처드 말로의 커피 테이블 위에 한 줄로. 다나의 덱. 면도날과 편집용 테이프."),
  {"broadcast": True}, F("ending_done"), {"seq": "air"},
]

# ---------------------------------------------------------------- the air, and the endings
rooms["epilogue"] = {"art": "s01_exterior_epilogue", "ambient": "wind", "fx": [], "title_en": "A week later", "title_ko": "일주일 뒤", "hotspots": []}

seq["air"] = [
  {"black": True}, {"amb": "static"}, {"wait": 1.0},
  X("Thursday. A radio studio. A red ON AIR light.", "목요일. 라디오 스튜디오. 붉은 ON AIR 등."),
  {"sfx": "deck_button", "db": -4.0},
  N("On the night I sat at Richard Marlow's desk, I wrote the ending before I read the file.", "리처드 말로의 책상에 앉았던 그날 밤, 나는 파일을 읽기도 전에 결말을 써 두었다."),
  {"wait": 0.6},
  N("That's not true. I wrote it after, and I wrote it three times, and I kept the one I could stand behind.", "그건 사실이 아니다. 읽은 뒤에 썼고, 세 번을 썼고, 내가 책임질 수 있는 하나만 남겼다."),
  {"if": "ending_voices", "then": [{"seq": "end_voices"}]},
  {"if": "ending_full", "then": [{"seq": "end_full"}]},
  {"if": "ending_tidy", "then": [{"seq": "end_tidy"}]},
]

seq["end_full"] = [
  {"sfx": "phone_ring", "db": -6.0}, {"wait": 1.6}, {"sfx": "phone_lift", "db": -8.0},
  X("The phone at the station rings the moment the broadcast ends. A woman's voice.", "방송이 끝나자마자 방송국 전화가 울린다. 한 여자의 목소리."),
  L("june", "I heard the part about the road. I didn't know whether I'd heard right. My father rode that road for thirty years.", "도로 이야기를 들었어요. 제대로 들은 건지 모르겠더군요. 제 아버지는 그 길을 30년 동안 달렸어요."),
  L("june", "They told me it was quick. The deputy said he lay in that ditch till a milk truck saw his reflector at five in the morning. That isn't quick.", "즉사였다고들 했어요. 그런데 보안관보 말로는, 새벽 다섯 시에 우유 트럭이 반사판을 보기 전까지 아버지는 그 도랑에 누워 계셨대요. 그건 즉사가 아니에요."),
  {"wait": 1.0},
  L("june", "Thank you for saying his name.", "아버지의 이름을 불러 주셔서 고맙습니다."),
  {"sfx": "hangup", "db": -10.0},
  {"if": "name_jace", "then": [
     N("By Friday morning the sheriff's office had reopened report 91-1042. On Saturday a man of twenty-seven walked into a sheriff's office in another state and asked to make a statement. Sober, his lawyer said, for the first time in eight years.",
       "금요일 아침이 되자 보안관서는 보고서 91-1042를 재개했다. 토요일, 스물일곱 살의 한 남자가 다른 주의 보안관서로 걸어 들어가 진술하겠다고 했다. 그의 변호사 말로는 8년 만에 처음으로 맨정신이었다고 했다."),
     N("Helen's lawyer filed a letter of protest. It was not answered.", "헬렌의 변호사가 항의 서한을 제출했다. 답은 없었다.")]},
  {"if": "name_driver", "then": [
     N("I didn't name him. The county didn't need me to. The report was open by Friday noon, and the receipt, and the tape, were already on a desk.",
       "나는 그의 이름을 밝히지 않았다. 카운티는 내가 밝힐 필요가 없었다. 보고서는 금요일 정오에 재개되었고, 영수증과 테이프는 이미 책상 위에 있었다."),
     N("Walter Kemp's daughter says a name should have been said. I think she's right. I think I was also right. I've stopped trying to decide which of those is the one I can live with.",
       "월터 켐프의 딸은 이름이 불렸어야 했다고 말한다. 그녀가 옳다고 생각한다. 내가 옳았다고도 생각한다. 그 둘 중 어느 쪽이 내가 감당하며 살 수 있는 쪽인지 정하려는 건 그만두었다.")]},
  {"if": "aired_S6", "then": [
     N("I played it for Helen the night before it ran. She listened to the whole thing with her coat on. When it ended she said, \"That's me. That is, exactly, me.\" She did not ask me to take anything out.",
       "방송 전날 밤 헬렌에게 들려주었다. 그녀는 코트를 입은 채 처음부터 끝까지 다 들었다. 끝나자 그녀는 말했다. \"저예요. 정확히, 저예요.\" 그녀는 아무것도 빼 달라고 하지 않았다.")]},
  {"if": "reply_obey", "then": [
     N("I told her I'd put on what she told me to. I didn't. I still think about the look she gave me.", "그녀가 시키는 대로 내보내겠다고 말했다. 그러지 않았다. 그때 그녀가 내게 보낸 눈빛이 아직도 생각난다.")]},
  {"black": True}, {"card": "ending_full_truth"},
  {"go": "epilogue"}, {"music": "", "fade": 2.0},
  X("The lake house, a week later. Beth, in a sweater, is closing the shutters.", "호숫가 집, 일주일 뒤. 스웨터 차림의 베스가 덧문을 닫고 있다."),
  {"sfx": "creak", "db": -10.0}, {"wait": 1.0},
  {"go": "study"}, {"tint": 0.25},
  X("I stand in the study with the recorder. The last of the afternoon in the window. The tape begins to play on its own.", "나는 녹음기를 들고 서재에 서 있다. 창에는 오후의 마지막 빛. 테이프가 저절로 재생되기 시작한다."),
  {"sfx": "deck_button", "db": -8.0},
  {"ghost": "final_full"},
  X("The temperature returns to normal. The deck clicks off by itself. The room is just a room.", "온도가 정상으로 돌아온다. 덱이 저절로 딸깍 하고 꺼진다. 방은 이제 그저 방일 뿐이다."),
  {"cold": 0.0}, {"tint": 0.0},
  {"seq": "credits"},
]

seq["end_tidy"] = [
  X("The broadcast is clean. It lacks one thing.", "방송은 깔끔하다. 한 가지가 빠져 있다."),
  {"sfx": "phone_ring", "db": -6.0}, {"wait": 1.6}, {"sfx": "phone_lift", "db": -8.0},
  L("pete", "It's good. It's very good.", "좋았어요. 아주 좋았어요."), {"wait": 1.0},
  L("pete", "It's missing the road. Isn't it.", "도로가 빠졌더군요. 그렇죠."),
  {"sfx": "hangup", "db": -10.0},
  N("Helen's lawyer never wrote. There was nothing to write about. The county closed the file for the second time.", "헬렌의 변호사는 끝내 편지를 보내지 않았다. 쓸 거리가 없었으니까. 카운티는 두 번째로 파일을 덮었다."),
  N("I told myself I'd done what I could with what I could prove. That is what everyone says, in the drawers where they keep the boxes, usually with a drink in their hand.",
    "내가 증명할 수 있는 것으로 할 수 있는 만큼은 했다고 스스로에게 말했다. 상자들을 보관하는 서랍 속에서 사람들은 다들 그렇게 말한다. 대개 손에 술잔을 든 채로."),
  {"black": True}, {"card": "ending_tidy_story"},
  {"go": "study"}, {"tint": 0.5}, {"cold": 0.6},
  X("The lake house. The tape comes on by itself. Static.", "호숫가 집. 테이프가 저절로 켜진다. 잡음."),
  {"ghost": "final_tidy"},
  X("The deck clicks off. The room is still cold.", "덱이 딸깍 하고 꺼진다. 방은 여전히 차갑다."),
  {"cold": 0.0}, {"tint": 0.0},
  {"seq": "credits"},
]

seq["end_voices"] = [
  X("The broadcast ends. The phones do not ring.", "방송이 끝난다. 전화는 울리지 않는다."),
  {"wait": 1.2}, {"sfx": "paper", "db": -8.0},
  X("The next day the station gets a letter from Whitcomb & Pryor, the same lawyers who wrote to Dana: \"The material includes an unattributed, unverifiable recording purporting to be the voices of two deceased young women.\" The series is pulled.",
    "다음 날 방송국에 휘트콤 & 프라이어 법률사무소에서 편지가 온다. 다나에게 편지를 썼던 그 변호사다. \"해당 자료에는 출처 불명이며 검증 불가능한, 사망한 두 젊은 여성의 목소리라고 주장되는 녹음이 포함되어 있습니다.\" 시리즈는 중단된다."),
  N("I put the girls' voices on the air. They never asked me to. Lily said it out loud: someone has to tell it right.", "나는 그 애들의 목소리를 방송에 내보냈다. 그 애들은 그러라고 한 적이 없다. 릴리가 소리 내어 말했다. 누군가는 제대로 전해야 해."),
  N("Right isn't loud. It's checked.", "제대로라는 건 크게 말하는 게 아니다. 확인하는 것이다."),
  {"black": True}, {"card": "ending_voices"},
  {"go": "study"}, {"tint": 0.5}, {"cold": 0.4},
  X("The lake house. The deck clicks. Static. A last line, almost clear.", "호숫가 집. 덱이 딸깍한다. 잡음. 마지막 한 줄, 거의 선명하게."),
  {"ghost": "final_voices"},
  X("The deck clicks off.", "덱이 딸깍 하고 꺼진다."),
  {"cold": 0.0}, {"tint": 0.0},
  {"seq": "credits"},
]

tapes["final_full"] = {"counter_start": 300, "lines": [
  {"who": "rose_ghost", "en": "Thank you for listening.", "ko": "들어 줘서 고마워.", "g": 0.0, "flash": "", "counter": 300},
  {"who": "lily_ghost", "en": "You told it right.", "ko": "제대로 전했어.", "g": 0.0, "flash": "", "counter": 306},
]}
tapes["final_tidy"] = {"counter_start": 300, "lines": [
  {"who": "rose_ghost", "en": "—ank you for— —ening.", "ko": "—들어 줘서 고— —마워.", "g": 0.8, "flash": "", "counter": 300},
  {"who": "lily_ghost", "en": "—ou —old it—", "ko": "—제대로 —전했—", "g": 0.8, "flash": "", "counter": 306},
]}
tapes["final_voices"] = {"counter_start": 300, "lines": [
  {"who": "lily_ghost", "en": "—you didn't have to use us—", "ko": "—우리를 쓸 필요는 없었는데—", "g": 0.35, "flash": "", "counter": 300},
]}

seq["credits"] = [
  {"black": True}, {"music": "lakehouse_midnight", "db": -10.0, "fade": 3.0},
  {"end": {"en": "THE LISTENING ROOM\n\nWhat's written down. What isn't.\n\n(end of game)",
           "ko": "더 리스닝 룸\n\n적힌 것. 적히지 않은 것.\n\n(게임 끝)"}},
]

# ---------------------------------------------------------------- chapter 5 start
seq["ch5_start"] = [
  {"black": True}, {"card": "card_ch5"},
  F("ch5_started"), {"go": "study"},
  N("Sunday morning. Gray light. The brass key from Jace's jacket is in my pocket, and the study has one lock I haven't opened.",
    "일요일 아침. 잿빛 햇살. 제이스의 재킷에서 나온 황동 열쇠가 주머니에 있고, 서재에는 아직 열지 않은 자물쇠가 하나 있다."),
  {"objective": "obj_drawer"},
]
