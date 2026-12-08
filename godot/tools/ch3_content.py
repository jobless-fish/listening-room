# Chapter 3: The Frame. exec'd by build_content.py (shares its helpers: L, N, X, F, rooms, seq, items, objectives, evidence).
# Canon text: script/03_chapter3_the_frame.md, script_ko/03_chapter3_the_frame.md.

seq["ch2_close"] = [
  {"black": True}, {"wait": 0.8},
]
seq["ch3_start"] = [
  {"card": "card_ch3"}, F("ch3_started"), {"go": "study"},
]

# ---------------------------------------------------------------- study (S08, Saturday morning)
rooms["study"] = {
  "art": "s08_study_day", "ambient": "house", "fx": ["dust_light"],
  "title_en": "The study, Saturday", "title_ko": "서재, 토요일",
  "enter_once": [
    X("Saturday. A thin gray daylight. The study is the warmest room in the house, because it faces east.",
      "토요일. 옅은 회색 햇빛. 서재는 동향이라 집에서 가장 따뜻한 방이다."),
    X("A heavy oak desk. A black Royal typewriter under a cloth cover. A filing cabinet, drawers labeled MEDICAL, TAXES, HOUSE. A wall calendar for October 1991, turned to the right month.",
      "묵직한 오크 책상. 천 덮개를 씌운 검은색 로열(Royal) 타자기. 서류 캐비닛, 서랍에는 의료(MEDICAL), 세금(TAXES), 집(HOUSE)이라고 붙어 있다. 올바른 달로 넘겨진 1991년 10월 벽걸이 달력."),
    N("A man who kept things in order. Medical, taxes, house. A man who believed what was put in front of him, in order, and never asked who put it there.",
      "물건을 질서 있게 보관하던 사람. 의료, 세금, 집. 눈앞에 놓인 것을 질서 있게 믿고, 누가 그걸 놓았는지는 묻지 않던 사람."),
    N("I brought the copy from Dana's box. The record Pete printed from. A photocopy of a photocopy, and the word pregnant next to Rose's name.",
      "다나의 상자에서 그 사본을 가져왔다. 피트가 기사를 쓴 바로 그 기록. 복사본의 복사본, 그리고 로즈의 이름 옆에 적힌 '임신'이라는 단어."),
    {"give": "forged_copy"}, {"objective": "obj_cabinet"}],
  "hotspots": [
    {"id": "window_study_e", "label_en": "East window", "label_ko": "동쪽 창",
     "do": [X("The blinds are half open. The only warm thing in the house comes in through them, in slices.",
              "블라인드가 반쯤 열려 있다. 이 집에서 유일하게 따뜻한 것이 그 틈으로, 조각조각 들어온다.")]},
    {"id": "cabinet_medical", "label_en": "Filing cabinet: MEDICAL", "label_ko": "서류 캐비닛: 의료",
     "do": [
       {"if": "k1_forgery", "then": [{"sfx": "drawer"},
          X("ROSE. The 1989 letter and the clipping, back in their folder. Everything in order. That was always the trouble.",
            "로즈(ROSE). 1989년 편지와 신문 스크랩이 다시 폴더 안에 있다. 모든 게 질서 정연하다. 늘 그게 문제였다.")]},
       {"if": "!cabinet_open", "then": [{"sfx": "drawer"},
          X("Folders for Richard, Anne, Rose, Lily. In ROSE there is a single letter on printed letterhead, and a folded clipping.",
            "리처드, 앤, 로즈, 릴리의 폴더. 로즈(ROSE) 폴더에는 인쇄된 레터헤드가 있는 편지 한 통과 접힌 신문 스크랩이 들어 있다."),
          X("The letter is from the Ridgeway Women's Clinic, 1989. The signature at the bottom is in blue ink.",
            "편지는 1989년 리지웨이 여성 클리닉에서 온 것이다. 맨 아래 서명은 파란 잉크다."),
          {"evidence": "ev_genuine"}, {"evidence": "ev_closing"}, F("cabinet_open")]},
       {"puzzle": "p6"}]},
    {"id": "typewriter", "label_en": "Typewriter", "label_ko": "타자기",
     "do": [
       {"if": "lawyer_read&!ch3_done", "then": [{"seq": "ch3_end"}]},
       {"if": "k1b_typewriter", "then": [X("Same machine. This machine.", "같은 기계다. 바로 이 기계.")]},
       {"if": "k1_forgery", "then": [{"puzzle": "p7"}]},
       {"else": [{"sfx": "cloth"},
          X("A black Royal under a cloth. There's a sheet in the roller. Blank.", "천을 덮어 둔 검은 로열. 롤러에 종이 한 장이 끼워져 있다. 비어 있다."),
          N("Paper first. Then the machine.", "서류가 먼저다. 기계는 그다음.")]}]},
    {"id": "drawer_locked", "label_en": "Locked drawer", "label_ko": "잠긴 서랍",
     "do": [{"sfx": "locked"}, X("Locked. A small key, I'd think.", "잠겨 있다. 작은 열쇠가 필요할 것 같다."),
            X("A small brass lock, too small for the cabinet's key.", "작은 황동 자물쇠. 캐비닛 열쇠로 열기엔 너무 작다.")]},
    {"id": "calendar_study", "label_en": "Calendar", "label_ko": "달력",
     "do": [X("October 1991. Nothing written on it. Richard kept his dates somewhere else, or nowhere.",
              "1991년 10월. 아무것도 적혀 있지 않다. 리처드는 날짜를 다른 데 적어 두었거나, 아무 데도 적지 않았다."),
            N("Nobody turned it to November. Somebody stopped this house the way you stop a clock.",
              "아무도 11월로 넘기지 않았다. 누군가 시계를 멈추듯 이 집을 멈춰 세웠다.")]},
    {"id": "chair_richard", "label_en": "Richard's chair", "label_ko": "리처드의 의자",
     "do": [X("A wingback, turned to the window. The leather has kept the shape of the man who sat in it.",
              "창 쪽으로 돌려놓은 윙백 의자. 가죽이 거기 앉던 남자의 모양을 아직 기억하고 있다.")]},
    {"id": "bookshelf", "label_en": "Bookshelf", "label_ko": "책장",
     "do": [X("County law, boat engines, a shelf of westerns read soft. On the top shelf, a row of ledgers, one per year, 1983 to 1991.",
              "카운티 법령집, 보트 엔진 책, 하도 읽어 물러진 서부 소설 한 칸. 맨 윗칸에 해마다 한 권씩, 1983년부터 1991년까지의 장부."),
            N("1991 is thinner than the others. He stopped in October.", "1991년 장부만 다른 것들보다 얇다. 10월에서 멈췄다.")]},
  ],
  "exits": [{"id": "back", "rect": [0, 730, 1056, 62], "label_en": "Back to the hall", "label_ko": "복도로", "cursor": "back",
             "do": [{"sfx": "door_open"}, {"go": "hall"}]}],
}

# ---------------------------------------------------------------- kitchen (S11)
rooms["kitchen"] = {
  "art": "s11_kitchen", "ambient": "house", "fx": ["dust_light"],
  "title_en": "The kitchen", "title_ko": "부엌",
  "enter_once": [X("Tile to the ceiling, a window over the sink, a drawer somebody didn't quite shut.",
                   "천장까지 올라간 타일, 개수대 위의 창, 누군가 끝까지 닫지 않은 서랍.")],
  "hotspots": [
    {"id": "kitchen_drawer", "label_en": "Kitchen drawer", "label_ko": "부엌 서랍",
     "do": [
       {"if": "receipt_found", "then": [X("Rubber bands, string, matches. The drawer every house has.", "고무줄, 끈, 성냥. 어느 집에나 있는 서랍.")]},
       {"else": [{"sfx": "drawer"},
          X("Rubber bands, a ball of string, matches from the Lakeview Motor Inn. Under them, a curled thermal receipt.",
            "고무줄, 끈 뭉치, 레이크뷰 모터 인 성냥. 그 밑에 말려 있는 감열지 영수증."),
          {"paper": "d_copy_receipt"}, {"evidence": "ev_copy_receipt"}, F("receipt_found"),
          N("Thursday, October twenty-fourth. Two days before the argument with Richard, and two days before the lake.",
            "10월 24일 목요일. 리처드와 말다툼을 벌이기 이틀 전이자, 호수에 가기 이틀 전."),
          {"seq": "ch3_check"}]}]},
    {"id": "bourbon", "label_en": "Bourbon", "label_ko": "버번",
     "do": [{"if": "ch3_done", "then": [{"sfx": "ice"}, N("One. For Richard, who isn't using it.", "한 잔. 이제 쓸 일이 없는 리처드 몫으로.")]},
            {"else": [X("Richard's bourbon. A third left. Nobody poured it out, and nobody finished it.",
                        "리처드의 버번. 삼분의 일쯤 남았다. 아무도 쏟아 버리지 않았고, 아무도 비우지 않았다."),
                      N("Not yet.", "아직은 아니다.")]}]},
    {"id": "pill_bottle", "label_en": "Pill bottle", "label_ko": "약병",
     "do": [X("A pharmacy bottle on its side. HALE, H. Diazepam, 5 mg. Three tablets on the counter, as if somebody counted them out and then didn't take them.",
              "옆으로 쓰러진 약국 약병. HALE, H. 디아제팜 5mg. 조리대 위에 알약 세 개. 누가 세어 꺼내 놓고는 먹지 않은 것처럼."),
            N("Eight years on a kitchen counter. Somebody comes here and doesn't throw anything away.",
              "부엌 조리대 위에서 팔 년. 누군가 이곳에 오면서도 아무것도 버리지 않는다.")]},
    {"id": "moka_pot", "label_en": "Coffee pot", "label_ko": "커피포트",
     "do": [X("A stovetop coffee pot. The grounds inside have gone to stone.", "가스레인지용 커피포트. 안의 커피 찌꺼기는 돌처럼 굳었다.")]},
    {"id": "fridge", "label_en": "Refrigerator", "label_ko": "냉장고",
     "do": [X("A note under a magnet, in a tidy hand: Bread. Stamps. Call Carol re: bus.",
              "자석 밑에 단정한 글씨의 쪽지: 빵. 우표. 캐롤에게 버스 건으로 전화."),
            N("Carol. The aunt. The bus. She wrote it down like groceries.", "캐롤. 이모. 버스. 장 볼 목록처럼 적어 두었다.")]},
    {"id": "window_kitchen", "label_en": "Window", "label_ko": "창",
     "do": [X("The lake, gray on gray. You can't see the dock from here. Somebody chose that.", "회색 위의 회색, 호수. 여기서는 선착장이 보이지 않는다. 누군가 그렇게 골랐다.")]},
  ],
  "exits": [{"id": "back", "rect": [0, 730, 1056, 62], "label_en": "Back to the living room", "label_ko": "거실로", "cursor": "back",
             "do": [{"sfx": "door_open"}, {"go": "living"}]}],
}

# ---------------------------------------------------------------- flow
seq["ch3_check"] = [
  {"if": "k1b_typewriter&receipt_found&!ch3_knew", "then": [{"seq": "ch3_know"}]},
  {"if": "ch3_knew", "then": []},
  {"if": "k1b_typewriter", "then": [{"objective": "obj_kitchen"}]},
  {"if": "k1_forgery", "then": [{"objective": "obj_typewriter"}]},
]
seq["ch3_know"] = [  # 3.4
  {"wait": 0.8},
  {"claim": ["K1", "The forgery was made Oct 24: typed on Richard's Royal, copied at Mill Street Copy, 4:12 PM.",
             "위조는 10월 24일에 이루어졌다: 리처드의 로열로 타자, 오후 4시 12분 밀 스트리트 복사점에서 복사."]},
  {"verify": "K1"},
  {"question": ["Q3", "Rose circled Oct 18 and starred Oct 23. On Oct 25 she hid the recorder. What happened on the 18th?",
                "로즈는 10월 18일에 동그라미, 23일에 별표를 했다. 25일에는 녹음기를 숨겼다. 18일에 무슨 일이 있었나?"]},
  {"question": ["Q4", "Rose: \"There was a car on the road, in October.\"", "로즈: \"10월에 길에 차가 있었어.\""]},
  N("She had something on somebody. And the fastest way to shut a woman up in a town like this is to put the word pregnant next to her name. Nobody believes the knocked-up girl. Nobody even lets her finish a sentence.",
    "로즈는 누군가의 약점을 쥐고 있었다. 이런 동네에서 여자 입을 막는 가장 빠른 방법은 그 여자 이름 옆에 '임신'이라고 적어 두는 거다. 배 불러 온 여자애 말은 아무도 믿지 않는다. 문장을 끝까지 말하게 두지도 않는다."),
  F("ch3_knew"), {"objective": "obj_dana_tab"},
]
seq["lawyer_tab"] = [  # 3.5
  {"sfx": "box"},
  X("A tab at the back of Dana's box that I'd taken for a divider. It isn't. WHITCOMB & PRYOR, in her handwriting.",
    "다나의 상자 맨 뒤, 칸막이인 줄 알았던 탭. 아니다. 그녀의 글씨로 휘트컴 앤드 프라이어(WHITCOMB & PRYOR)."),
  {"paper": "d_lawyer_letter"}, {"evidence": "ev_lawyer"},
  N("\"Mrs. Hale has suffered enough.\" Nobody has said she hasn't. They bill by the hour for sentences like that.",
    "\"헤일 부인은 이미 충분히 고통받았습니다.\" 그렇지 않다고 말한 사람은 아무도 없다. 저런 문장은 시간당으로 청구된다."),
  N("Dana stopped in ninety-six. Now I know what stopped her. I want to look at that machine one more time.",
    "다나는 96년에 멈췄다. 이제 무엇이 그녀를 멈추게 했는지 안다. 그 기계를 한 번 더 보고 싶다."),
  F("lawyer_read"), {"objective": "obj_ch3_end"},
]
seq["ch3_end"] = [  # 3.6
  {"cold": 0.6}, {"sfx": "breath_cold"}, {"wait": 0.6},
  {"ghostline": {"text": "she did not know"}},
  N("I don't know who typed that. I'm going to assume it was not a person. I'm also going to have a drink. Richard left his bourbon in the kitchen, and Richard isn't using it.",
    "저걸 누가 쳤는지 모르겠다. 사람이 아니었다고 생각하기로 하겠다. 그리고 한잔하기로 하겠다. 리처드가 부엌에 버번을 두고 갔고, 리처드는 이제 그걸 쓸 일이 없다."),
  {"cold": 0.0}, F("ch3_done"),
  {"seq": "dream_1"},
]

# ---------------------------------------------------------------- papers (typeset images, godot/assets/docs)
papers = {
  "d_copy_receipt": {"title_en": "Thermal receipt, kitchen drawer", "title_ko": "감열지 영수증, 부엌 서랍",
                     "ko": "밀 스트리트 복사점 (MILL STREET COPY)\n1991년 10월 24일 오후 4:12\n3부  개당 .10  .30\n감사합니다!"},
  "d_lawyer_letter": {"title_en": "Letter, Dana's box", "title_ko": "편지, 다나의 상자",
                      "ko": "휘트컴 앤드 프라이어 (WHITCOMB & PRYOR), 변호사 사무소\n1996년 11월 18일\n다나 오르티스 귀하:\n당사는 헬렌 헤일 부인을 대리합니다. 귀하가 부인의 가족에 관한 자료를 방송하려 한다는 사실이 당사에 알려졌습니다. 헤일 부인의 불법 행위를 암시하는 모든 방송은 명예훼손으로 다루어질 것입니다. 헤일 부인은 이미 충분히 고통받았습니다.\nA. 휘트컴"},
}

# ---------------------------------------------------------------- puzzles
puzzles = {
 "p6": {"kind": "forgery",
  "docs": [
    {"id": "d_forged", "en": "The record (copy, Dana's box)", "ko": "기록 (사본, 다나의 상자)"},
    {"id": "d_genuine", "en": "Clinic letter, 1989 (cabinet)", "ko": "클리닉 편지, 1989 (캐비닛)"},
    {"id": "d_clinic_closing", "en": "County Courier, May 29, 1990", "ko": "카운티 쿠리어, 1990년 5월 29일"}],
  "fields": {
    "d_forged:patient": ["Patient: Rose A. Marlow", "환자: 로즈 A. 말로"],
    "d_forged:visit_date": ["Date of visit: October 9, 1991", "진료일: 1991년 10월 9일"],
    "d_forged:findings": ["Findings: positive. 8 weeks.", "소견: 양성. 임신 8주."],
    "d_forged:signature": ["Signature, R. Alden", "서명, R. 앨든"],
    "d_forged:physician": ["Physician: R. Alden, M.D.", "담당의: R. 앨든"],
    "d_forged:copy_border": ["The letterhead", "레터헤드"],
    "d_genuine:date": ["March 14, 1989", "1989년 3월 14일"],
    "d_genuine:salutation": ["Dear Mr. Marlow", "말로 씨께"],
    "d_genuine:body": ["\"nothing to report\"", "\"특이 사항 없음\""],
    "d_genuine:signature": ["Signature, R. Alden (blue ink)", "서명, R. 앨든 (파란 잉크)"],
    "d_genuine:address": ["214 Mill Street, Suite B", "밀 스트리트 214번지, B호"],
    "d_clinic_closing:dateline": ["Courier, May 29, 1990", "쿠리어, 1990년 5월 29일"],
    "d_clinic_closing:headline": ["\"Clinic to Close June 30\"", "\"클리닉, 6월 30일 폐업\""],
    "d_clinic_closing:closing_date": ["\"...will close its doors on June 30.\"", "\"...6월 30일 문을 닫는다.\""]},
  "links": [
    {"id": "A1", "a": "d_forged:visit_date", "b": "d_clinic_closing:closing_date",
     "en": "The clinic closed June 30, 1990. The visit is dated October 9, 1991. Sixteen months after the doors shut.",
     "ko": "클리닉은 1990년 6월 30일에 폐업했다. 진료일은 1991년 10월 9일. 문을 닫고 열여섯 달 뒤다.",
     "short_en": "A visit to a clinic that had closed", "short_ko": "폐업한 클리닉의 진료"},
    {"id": "A2", "a": "d_forged:signature", "b": "d_genuine:signature",
     "en": "The same signature, down to the same skip in the R. Nobody signs their name the same way twice.",
     "ko": "똑같은 서명이다. R의 잉크 끊김까지 같다. 누구도 자기 이름을 두 번 똑같이 쓰지 못한다.",
     "short_en": "A signature traced, ink skip and all", "short_ko": "잉크 끊김까지 베낀 서명"}],
  "inspect": [
    {"id": "A3", "f": "d_forged:copy_border",
     "en": "A faint gray rectangle around the letterhead. The edge of a real letterhead, cut out and pasted down before it went on the copier.",
     "ko": "레터헤드 둘레의 옅은 회색 직사각형. 진짜 레터헤드를 오려 붙이고 복사기에 올린 가장자리 자국이다.",
     "short_en": "A letterhead pasted onto the page", "short_ko": "종이에 붙여 넣은 레터헤드"}],
  "need": 3,
  "near": {  # pairs that are close but not it
    "d_forged:physician|d_genuine:signature": ["Typed name against a signed one. Look at the ink, not the type.", "타자로 친 이름과 손으로 쓴 이름. 활자 말고 잉크를 봐."],
    "d_forged:visit_date|d_genuine:date": ["Two years apart. That alone proves nothing.", "두 해 차이. 그것만으론 아무것도 증명하지 못한다."],
    "d_forged:visit_date|d_clinic_closing:dateline": ["That's the day the paper ran. When did the doors close?", "그건 신문이 나온 날이다. 문은 언제 닫았지?"],
    "d_forged:visit_date|d_clinic_closing:headline": ["Close. Read the line under it.", "거의 다 왔다. 그 아래 줄을 읽어 봐."]},
  "wrong": [["Those two don't argue with each other.", "그 둘은 서로 어긋나지 않는다."],
            ["Nothing. Pick two things that can't both be true.", "아무것도 없다. 둘 다 참일 수는 없는 두 가지를 골라."],
            ["No.", "아니다."]],
  "inspect_wrong": [["Typing on paper. Nothing odd about it by itself.", "종이 위의 타자. 그 자체로는 이상할 게 없다."]],
  "hints": [["Compare the forged record with what the clinic really sent.", "위조된 기록을 클리닉이 실제로 보낸 것과 비교해 봐."],
            ["Check the dates against the closing notice.", "날짜를 폐업 공지와 대조해 봐."],
            ["Two signatures. Are they alike in a way real ones aren't?", "서명이 두 개야. 진짜 서명에는 없는 방식으로 닮지 않았어?"],
            ["Look at the edges of the copy, not just the words. Select one thing and INSPECT it.", "글자만 보지 말고 사본의 가장자리를 봐. 하나만 골라 조사해."]],
  "ui": {
    "en": {"title": "P6 · THE PAPER", "sub": "Pick two things that can't both be true and LINK them. Pick one odd thing and INSPECT it.",
           "slot_a": "first: pick a line", "slot_b": "second: pick another", "link": "LINK", "inspect": "INSPECT", "clear": "CLEAR",
           "close": "PUT IT DOWN", "hint": "HINT", "found": "ANOMALIES", "of": "%d / %d", "lens": "the lens follows the cursor",
           "same_doc": "Same page. Compare across pages.", "done": "Enough. It's a forgery."},
    "ko": {"title": "P6 · 그 서류", "sub": "둘 다 참일 수 없는 두 줄을 골라 연결하고, 수상한 한 곳은 하나만 골라 조사한다.",
           "slot_a": "첫째: 한 줄을 고른다", "slot_b": "둘째: 다른 줄을 고른다", "link": "연결", "inspect": "조사", "clear": "지우기",
           "close": "내려놓기", "hint": "힌트", "found": "이상 징후", "of": "%d / %d", "lens": "돋보기가 커서를 따라간다",
           "same_doc": "같은 종이다. 다른 종이와 비교해.", "done": "충분하다. 위조다."}},
  "solve": [
    N("A clinic that had been closed for sixteen months. A signature traced from a letter in this very cabinet. Somebody pasted a real letterhead onto a page and typed the rest. Cheap work. It only had to fool one man for one afternoon.",
      "열여섯 달 전에 문을 닫은 클리닉. 바로 이 캐비닛에 있던 편지에서 본뜬 서명. 누군가 진짜 레터헤드를 종이에 붙이고 나머지를 타자로 쳤다. 싸구려 솜씨다. 남자 하나를 오후 한나절만 속이면 됐으니까."),
    F("k1_forgery"), {"evidence": "ev_forgery"}, {"verify": "C3"},
    N("Pete said Helen handed him a photocopy. A photocopy of a copy. He never asked to see the original because there was no original. Nobody asks a grieving mother for the original. She counted on that.",
      "피트는 헬렌이 복사본을 건넸다고 했다. 사본의 사본. 그는 원본을 보자고 한 적이 없다. 원본이 없었으니까. 슬픔에 잠긴 어머니에게 원본을 달라는 사람은 없다. 그녀는 바로 그걸 계산에 넣었다."),
    N("And the typing. Every e on that page is clogged shut. There's a typewriter on this desk.",
      "그리고 타자. 그 종이의 e는 하나같이 구멍이 막혀 있다. 이 책상 위에 타자기가 있다."),
    {"seq": "ch3_check"}]},
 "p7": {"kind": "typewriter",
  "tests": ["The quick brown fox jumps over the lazy dog.", "Pack my box with five dozen liquor jugs.", "How quickly daft jumping zebras vex."],
  "defects": {"e": ["Worn e: the loop is filled in.", "닳은 e: 고리가 메워져 있다."],
              "r": ["Jumping r: it sits a hair above the line.", "튀는 r: 기준선보다 머리카락 한 올만큼 위에 앉아 있다."],
              "g": ["Broken g: the tail is missing.", "부러진 g: 꼬리가 없다."]},
  "need": 3,
  "ui": {
    "en": {"title": "P7 · THE MACHINE", "pick": "Type a test line on the Royal:", "sub": "Click a letter on your test sheet, then the same letter on the record. Find what's wrong with this machine, three times.",
           "test": "TEST SHEET (just now)", "record": "THE RECORD (1991)", "found": "MATCHES", "close": "PUT IT DOWN", "hint": "HINT",
           "same_ok": "Same letter. Nothing wrong with it on either sheet.", "diff": "Different letters. Compare like with like.",
           "first": "Pick a letter on your test sheet first.", "again": "Already in the notebook."},
    "ko": {"title": "P7 · 그 기계", "pick": "로열로 시험 문장을 친다:", "sub": "시험 종이에서 글자 하나를 누르고, 기록에서 같은 글자를 누른다. 이 기계의 이상한 점을 세 번 찾아라.",
           "test": "시험 종이 (방금)", "record": "기록 (1991)", "found": "일치", "close": "내려놓기", "hint": "힌트",
           "same_ok": "같은 글자다. 두 종이 모두 멀쩡하다.", "diff": "다른 글자다. 같은 글자끼리 비교해.",
           "first": "먼저 시험 종이에서 글자를 고른다.", "again": "이미 수첩에 있다."}},
  "hints": [["Start with the most common letter in English.", "영어에서 가장 흔한 글자부터."],
            ["Look at the e. Is there a hole in it?", "e를 봐. 가운데 구멍이 있나?"],
            ["Look at where each letter sits on the line. And at the tails that hang below it.", "글자가 줄 위 어디에 앉아 있는지 봐. 그리고 줄 아래로 늘어지는 꼬리도."]],
  "solve": [
    {"sfx": "typewriter_ding"}, X("Same machine. This machine.", "같은 기계다. 바로 이 기계."),
    F("k1b_typewriter"), {"evidence": "ev_typewriter"},
    N("I wanted it to be someone else's typewriter. It's Richard's, in Richard's study. Somebody sat at this desk and typed the word pregnant next to Rose's name: eight weeks, a dead clinic, a traced signature. That's not a document. That's a gun, aimed at the one man whose word mattered, so he'd stop listening to his own daughter.",
      "다른 누군가의 타자기이길 바랐다. 그런데 리처드의 타자기, 리처드의 서재에 있다. 누군가 이 책상에 앉아 로즈의 이름 옆에 '임신'이라는 단어를 타자로 쳐 넣었다. 8주, 문 닫은 클리닉, 베낀 서명. 이건 서류가 아니다. 총이다. 말이 통하는 단 한 남자를 겨눈 총. 그가 자기 딸 말을 더는 듣지 않도록."),
    {"seq": "ch3_check"}]},
}

items.update({
  "forged_copy": {"en": "The clinic record (copy)", "ko": "클리닉 기록 (사본)", "icon": "forged_copy",
                  "desc_en": "Pete's photocopy. Compare it against the originals.", "desc_ko": "피트가 받은 복사본. 원본들과 대조해 볼 것."},
})
objectives.update({
  "obj_cabinet": {"en": "Find what the clinic really sent.", "ko": "클리닉이 실제로 보낸 것을 찾는다.",
                  "hints": [["Richard filed everything. MEDICAL.", "리처드는 뭐든 철해 두었다. 의료(MEDICAL)."],
                            ["The filing cabinet, right side of the room.", "방 오른쪽의 서류 캐비닛."]]},
  "obj_typewriter": {"en": "Test the typewriter.", "ko": "타자기를 시험한다.",
                     "hints": [["The Royal on the desk, under the cloth.", "책상 위, 천 밑의 로열."]]},
  "obj_kitchen": {"en": "When was it copied? Look around the house.", "ko": "언제 복사했을까? 집 안을 둘러본다.",
                  "hints": [["Receipts end up in one drawer in every house.", "영수증은 어느 집에서나 한 서랍에 모인다."],
                            ["The kitchen is off the living room.", "부엌은 거실 옆이다."]]},
  "obj_dana_tab": {"en": "Dana stopped in 1996. Find out why.", "ko": "다나는 1996년에 멈췄다. 이유를 찾는다.",
                   "hints": [["Her box, in the living room. Look at the back.", "거실의 그녀 상자. 맨 뒤를 봐."]]},
  "obj_ch3_end": {"en": "The typewriter, one more time.", "ko": "타자기를, 한 번 더.",
                  "hints": [["The study.", "서재."]]},
})
evidence.update({
  "ev_genuine": ["Clinic letter, Mar 14 1989: 'nothing to report', signed R. Alden in blue ink", "클리닉 편지, 1989년 3월 14일: '특이 사항 없음', R. 앨든 파란 잉크 서명"],
  "ev_closing": ["County Courier, May 29 1990: the Ridgeway clinic closes June 30, 1990", "카운티 쿠리어, 1990년 5월 29일: 리지웨이 클리닉 1990년 6월 30일 폐업"],
  "ev_forgery": ["K1: the clinic record is forged (dead clinic, traced signature, pasted letterhead)", "K1: 클리닉 기록은 위조다 (폐업한 클리닉, 베낀 서명, 붙여 넣은 레터헤드)"],
  "ev_typewriter": ["K1b: typed on the Royal in Richard's study (worn e, jumping r, broken g)", "K1b: 리처드 서재의 로열로 타자됨 (닳은 e, 튀는 r, 부러진 g)"],
  "ev_copy_receipt": ["Mill Street Copy, Oct 24 1991, 4:12 PM: three copies", "밀 스트리트 복사점, 1991년 10월 24일 오후 4:12: 3부"],
  "ev_lawyer": ["Whitcomb & Pryor for Helen Hale, Nov 18 1996: 'Mrs. Hale has suffered enough.'", "휘트컴 앤드 프라이어 (헬렌 헤일 대리), 1996년 11월 18일: '헤일 부인은 이미 충분히 고통받았습니다.'"],
})
