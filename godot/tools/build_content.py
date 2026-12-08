# Builds data/game.json: rooms, hotspots, sequences for the playable Chapter 1 + Chapter 2.
# Text is canon from script/ and script_ko/. Run: python3 -I tools/build_content.py  (from godot/)
# NOTE (Dec 2026): data/game.json has since been edited in place (number style, transitions, the
# dialogue passes in tools/dialogue_pass_*.py ...). Re-running this script would undo those edits:
# treat game.json as the source of truth, or port the edits here first.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def L(who, en, ko): return {"say": {"who": who, "en": en, "ko": ko}}
def N(en, ko): return L("narr", en, ko)
def X(en, ko): return L("look", en, ko)          # examine text: subtitle only, quiet voice
def F(flag): return {"flag": flag}

rooms = {}
seq = {}

# ---------------------------------------------------------------- exterior
rooms["ext"] = {
  "art": "s01_exterior_dusk", "ambient": "rain", "fx": ["rain", "dust_light"],
  "title_en": "Lake Road, dusk", "title_ko": "레이크 로드, 해질녘",
  "enter_once": [{"wait": 2.5}, {"lightning": 1.0}],
  "hotspots": [
    {"id": "door_front", "label_en": "Front door", "label_ko": "현관문", "cursor": "go",
     "do": [
       {"if": "!door_opened", "then": [
         {"closeup": "cu_c01_key_mat"},
         X("A brass key, cold to the touch. The mat says WELCOME in letters worn almost smooth. Nobody here has meant it in years.",
           "놋쇠 열쇠. 만져 보니 차갑다. 매트에는 WELCOME이라고 적혀 있는데, 글자가 거의 닳아 매끈해졌다. 이 집에서 그 말을 진심으로 한 사람은 몇 년째 없다."),
         {"sfx": "key_lock"}, F("door_opened"), {"sfx": "door_open"}, {"go": "hall"}]},
       {"else": [{"sfx": "door_open"}, {"go": "hall"}]}]},
    {"id": "window_study", "label_en": "Lit window", "label_ko": "불 켜진 창",
     "do": [N("A light in the study window. Beth said the power was off. Somebody's been paying the bill.",
              "서재 창에 불빛. 베스는 전기가 끊겼다고 했다. 누군가 요금을 내 왔다는 얘기다.")]},
    {"id": "mailbox", "label_en": "Mailbox", "label_ko": "우편함",
     "do": [X("MARLOW, painted over once and still showing through. Empty, except for rust.",
              "MARLOW. 한 번 덧칠했는데도 글자가 비친다. 녹 말고는 비어 있다.")]},
    {"id": "path_outbuildings", "label_en": "Path to the lake", "label_ko": "호수로 가는 길",
     "do": [N("The path runs down past a garage to the boathouse. Not in this weather. Not yet.",
              "길은 차고를 지나 보트하우스까지 내려간다. 이 날씨엔 아니다. 아직은.")]},
  ]}

# ---------------------------------------------------------------- hall
rooms["hall"] = {
  "art": "s02_hall", "ambient": "house", "fx": ["dust_light"],
  "title_en": "The hall", "title_ko": "복도",
  "rect": {"answering_machine": [85, 420, 165, 85], "photo_family": [52, 100, 135, 205],
           "console_drawer": [45, 505, 245, 150], "coat_hooks": [900, 150, 115, 530],
           "stairs": [420, 315, 210, 140], "phone_hall": [292, 395, 70, 60]},
  "enter_once": [N("The hall. Cold in a way the outside wasn't. A clock somewhere that nobody wound.",
                   "복도. 바깥과는 다른 종류의 추위. 아무도 태엽을 감지 않은 시계가 어딘가에 있다.")],
  "hotspots": [
    {"id": "answering_machine", "label_en": "Answering machine", "label_ko": "자동응답기",
     "do": [{"closeup": "cu_c02_answering_machine_off"},
            X("An old beige answering machine. The cord is coiled beside it, unplugged. A label on the base, in a careful hand that must be Beth's: DO NOT ERASE. B.",
              "낡은 베이지색 자동응답기. 전선은 옆에 둘둘 말려 있고, 플러그는 뽑혀 있다. 받침대에 붙은 라벨에는 베스의 글씨가 분명한 단정한 필체로 이렇게 적혀 있다: DO NOT ERASE. B."),
            N("Somebody wanted this kept. Somebody always does. Not tonight. I don't have power to spare.",
              "누군가 이걸 보존하고 싶어 했다. 늘 누군가는 그렇다. 오늘 밤은 아니다. 전기를 낭비할 여유가 없다."),
            F("answering_machine_seen")]},
    {"id": "coat_hooks", "label_en": "Coat hooks", "label_ko": "코트 걸이",
     "do": [{"closeup": "cu_c04_coat_hooks"},
            X("Three hooks. A girl's yellow raincoat, a man's overcoat gone gray with dust, and an empty hook that has a clean circle on the wall behind it.",
              "고리 세 개. 소녀의 노란 레인코트, 먼지로 회색빛이 된 남자의 외투, 그리고 뒤쪽 벽에 깨끗한 원 모양 자국이 남아 있는 빈 고리 하나.")]},
    {"id": "photo_family", "label_en": "Family photograph", "label_ko": "가족 사진",
     "do": [{"closeup": "family_photo"},
            X("Two girls on a dock, about ten and thirteen, squinting, holding fishing rods. Behind them a boy of about eleven stands a little apart, not looking at the camera.",
              "선착장에 선 두 소녀, 열 살쯤과 열세 살쯤, 눈을 찡그리고 낚싯대를 들고 있다. 그 뒤로 열한 살쯤 된 소년이 조금 떨어져 서서 카메라를 보고 있지 않다."),
            N("A boy at the edge of every picture. Nobody told me about a boy. In a family story, the one nobody mentions is usually the one it's about.",
              "모든 사진의 가장자리에 서 있는 소년. 소년이 있다는 얘기는 아무도 해 주지 않았다. 집안 이야기에서 아무도 입에 올리지 않는 사람이, 대개 그 이야기의 주인공이다.")]},
    {"id": "stairs", "label_en": "Stairs", "label_ko": "계단", "cursor": "go",
     "do": [{"if": "!ch1_done", "then": [{"sfx": "creak"},
              X("The third step creaks. A strip of cold air comes down from above.", "세 번째 계단이 삐걱거린다. 위에서 차가운 공기 한 줄기가 내려온다."),
              N("Upstairs later. Tapes first.", "위층은 나중에. 테이프부터.")]},
            {"else": [{"sfx": "stairs"}, {"go": "landing"}]}]},
    {"id": "door_living", "label_en": "Living room", "label_ko": "거실", "cursor": "go",
     "do": [{"sfx": "door_open"}, {"go": "living"}]},
    {"id": "door_study", "label_en": "Study door", "label_ko": "서재 문", "cursor": "go",
     "do": [{"if": "study_ajar&!ch3_started", "then": [{"sfx": "door_open_slow"}, {"cold": 0.0}, {"seq": "ch2_close"}, {"seq": "ch3_start"}]},
            {"if": "ch3_started", "then": [{"sfx": "door_open"}, {"go": "study"}]},
            {"else": [{"sfx": "locked"}, N("Locked. Beth's ring doesn't have this one. Interesting, for a house nobody lives in.",
                                  "잠겨 있다. 베스가 보낸 열쇠 꾸러미엔 이 열쇠가 없다. 아무도 안 사는 집치고는 흥미롭다.")]}]},
    {"id": "console_drawer", "label_en": "Console drawer", "label_ko": "콘솔 서랍",
     "do": [{"if": "c1_verified", "then": [{"sfx": "paper"},
               X("The Lake Telephone bill. 10/26, 19:10, the Lakeview Motor Inn, six minutes.", "레이크 전화회사 청구서. 10/26, 19:10, 레이크뷰 모터 인, 6분.")]},
            {"if": "rose_spoke", "then": [
               {"if": "!bill_found", "then": [{"sfx": "drawer_stuck"}, {"wait": 0.3}, {"sfx": "drawer"},
                  X("Mail, unopened, in a rubber band. On top, the bill from Lake Telephone Co. for October 1991. A kitchen magnet has pinned a yellow slip to it: Pay by 11/10.",
                    "개봉하지 않은 우편물이 고무줄로 묶여 있다. 맨 위에 1991년 10월분 레이크 전화회사 (Lake Telephone Co.) 청구서. 부엌 자석이 노란 쪽지를 청구서에 붙여 놓았다: 11/10까지 납부."),
                  F("bill_found")]},
               {"bill": "d_phone_bill"}, {"seq": "ch2_check"}]},
            {"else": [{"sfx": "drawer_stuck"}, X("The drawer sticks. It moves a finger's width and stops.", "서랍이 뻑뻑하다. 손가락 한 마디만큼 나오다 멈춘다.")]}]},
    {"id": "phone_hall", "label_en": "Hall phone", "label_ko": "복도 전화기",
     "do": [{"if": "pete_called", "then": [{"sfx": "phone_lift"}, X("The dial tone. Nobody else to call tonight.", "발신음. 오늘 밤 더 전화할 사람은 없다.")]},
            {"if": "item:pete_card", "then": [{"call": "pete"}, F("pete_called"), {"take": "pete_card"}, {"seq": "ch2_check"}]},
            {"else": [{"sfx": "phone_lift"}, X("A rotary phone. The line hums. Somebody kept this connected too.",
                                     "다이얼 전화기. 수화기에서 웅 하는 소리가 난다. 이것도 누군가 끊기지 않게 해 두었다.")]}]},
  ]}

# ---------------------------------------------------------------- living room
rooms["living"] = {
  "art": "s03_living_day", "art_if": [["ch1_done", "s03_living_night"]],
  "ambient": "house", "fx": ["dust_light"],
  "title_en": "The living room", "title_ko": "거실",
  "hotspots": [
    {"id": "coffee_table_desk", "label_en": "Dana's box and the deck", "label_ko": "다나의 상자와 데크",
     "do": [
       {"if": "ch3_knew&!lawyer_read", "then": [{"seq": "lawyer_tab"}]},
       {"if": "rose_spoke&!got_pete_card", "then": [{"sfx": "box"},
          X("Under Dana's papers, a business card: PETE LUND, COUNTY COURIER, RETIRED. A number on the back, in pencil.",
            "다나의 서류 밑에 명함 한 장: 피트 룬드, 카운티 쿠리어, 퇴직 (PETE LUND, COUNTY COURIER, RETIRED). 뒷면에 연필로 쓴 전화번호."),
          {"give": "pete_card"}, F("got_pete_card")]},
       {"if": "ch1_done", "then": [N("Dana's box. Her tape is finished. Mine isn't.", "다나의 상자. 그녀의 테이프는 끝났다. 내 건 아니다.")]},
       {"if": "!note_read", "then": [
         {"closeup": "cu_c11_deck_box_note"},
         {"doc": {"title_en": "A note taped to the lid", "title_ko": "뚜껑에 붙은 쪽지",
                  "en": "To whoever picks this up,\nI have left everything I have. It isn't much, and it isn't finished. Listen to tape one before you open the box. The order matters.\nDon't call Whitcomb & Pryor. I did.\n— D.O.",
                  "ko": "이걸 집어 드는 분께,\n제가 가진 건 전부 남겨 두었습니다. 많지도 않고, 끝나지도 않았어요. 상자를 열기 전에 테이프 1번부터 들으세요. 순서가 중요합니다.\n위트컴 앤드 프라이어에는 연락하지 마세요. 저는 했어요.\n— D.O."}},
         N("Dana Ortiz. She started this in ninety-six. I have heard her work. She was good. Then she stopped. Smart or scared; from here they look the same.",
           "다나 오르티스. 96년에 이 일을 시작했다. 그녀의 작업을 들어 본 적이 있다. 훌륭했다. 그러다 멈췄다. 똑똑해서였든 겁이 나서였든, 여기서 보면 둘은 똑같아 보인다."),
         F("note_read")]},
       {"else": [{"desk": "slice01"}]}]},
    {"id": "door_hall", "label_en": "Back to the hall", "label_ko": "복도로", "cursor": "go",
     "do": [{"sfx": "door_open"}, {"go": "hall"}]},
    {"id": "door_kitchen", "label_en": "Kitchen", "label_ko": "부엌", "cursor": "go", "rect": [880, 140, 176, 470],
     "do": [{"if": "ch3_started", "then": [{"sfx": "door_open"}, {"go": "kitchen"}]},
            {"else": [N("The kitchen. Later. Whatever's in there has waited eight years.", "부엌. 나중에. 저 안에 뭐가 있든 팔 년을 기다렸다.")]}]},
  ]}

# ---------------------------------------------------------------- landing (ch2)
rooms["landing"] = {
  "art": "s04_landing", "ambient": "house_upstairs", "fx": ["dust_light"],
  "title_en": "Upstairs", "title_ko": "2층",
  "enter_once": [X("Three doors. One has a paper sign taped at eye level, curled with age: LILY: KNOCK. The one at the end is bare. The cold comes from under it.",
                   "문이 세 개. 하나에는 눈높이에 종이 표지판이 붙어 있는데, 세월에 말려 있다. 릴리: 노크할 것 (LILY: KNOCK). 복도 끝의 문은 아무 표시도 없다. 냉기는 그 문 밑에서 새어 나온다."),
                 N("Two doors, two dead girls. The bare one.", "문 두 개, 죽은 소녀 둘. 아무 표시도 없는 쪽이다.")],
  "hotspots": [
    {"id": "door_rose", "label_en": "The bare door", "label_ko": "아무 표시 없는 문", "cursor": "go",
     "do": [{"sfx": "door_open_slow"}, {"go": "rose"}]},
    {"id": "door_lily", "label_en": "LILY: KNOCK", "label_ko": "릴리: 노크할 것",
     "do": [{"sfx": "knock"}, N("I knock. Out of habit, or manners. Nobody answers. It's locked, and I'm not ready.",
                                "노크를 한다. 습관인지 예의인지. 대답은 없다. 잠겨 있고, 나는 아직 준비가 안 됐다.")]},
    {"id": "closet_hall", "label_en": "Hall closet", "label_ko": "복도 벽장",
     "do": [{"if": "!item:pole", "then": [{"sfx": "door_open"},
              X("Linen gone yellow, a vacuum from another decade, and a window pole with a brass hook.",
                "누렇게 바랜 리넨, 다른 시대의 청소기, 그리고 놋쇠 갈고리가 달린 창문 막대."),
              {"give": "pole"}]},
            {"else": [X("Linen and a vacuum. Nothing else I need.", "리넨과 청소기. 더 필요한 건 없다.")]}]},
    {"id": "stairs_down", "label_en": "Downstairs", "label_ko": "아래층", "cursor": "go",
     "do": [{"sfx": "stairs"}, {"go": "hall"}]},
  ]}

# ---------------------------------------------------------------- Rose's room (ch2)
rooms["rose"] = {
  "art": "s05_rose_room", "art_if": [["hatch_down", "s05_rose_room_hatch_down"], ["closet_open", "s05_rose_room_closet_open"]],
  "ambient": "house_upstairs", "fx": ["dust_light", "breath"],
  "title_en": "Rose's room", "title_ko": "로즈의 방",
  "exits": [{"id": "back", "rect": [0, 700, 1056, 92], "label_en": "Back to the landing", "label_ko": "복도로", "cursor": "back",
             "do": [{"go": "landing"}]}],
  "enter_once": [X("Stripped bed. A desk under the window. A cork board with press passes, a campus radio schedule, a Polaroid of a mixing board. A dust-free rectangle on the shelf where something small once sat.",
                   "시트를 걷어낸 침대. 창 아래의 책상. 출입증, 교내 라디오 편성표, 믹싱 보드를 찍은 폴라로이드가 붙은 코르크 보드. 선반에는 먼지가 쌓이지 않은 직사각형 자국이 있다. 한때 작은 무언가가 놓여 있던 자리다."),
                 N("The room has been gone through. Not recently. Carefully first, then in a hurry, the way people search when they already know what they want to find.",
                   "방은 샅샅이 뒤져졌다. 최근 일은 아니다. 처음엔 조심스럽게, 나중엔 허둥지둥. 찾을 게 뭔지 이미 아는 사람이 뒤지는 방식이다.")],
  "hotspots": [
    {"id": "corkboard", "label_en": "Cork board", "label_ko": "코르크 보드",
     "do": [X("A syllabus page, pinned: J-214 Audio Reporting. Assignment 3: Sounds of the Lake at Night. Due Oct. 28. Beside it, in Rose's handwriting: Bring tapes. Monday. Don't forget Monday.",
              "핀으로 꽂은 강의계획서 한 장: J-214 오디오 리포팅. 과제 3: 밤의 호수 소리. 마감 10월 28일. 그 옆에 로즈의 필체로: 테이프 가져갈 것. 월요일. 월요일 잊지 마."),
            N("Monday the twenty-eighth. She was going somewhere that day. To somebody, I think. Nobody writes \"don't forget\" twice about homework.",
              "28일 월요일. 그날 로즈는 어딘가로 가려 했다. 누군가를 만나러, 아마도. 숙제 때문에 '잊지 마'를 두 번 쓰는 사람은 없다.")]},
    {"id": "calendar", "label_en": "Wall calendar", "label_ko": "벽걸이 달력",
     "do": [{"closeup": "cu_c05_calendar_oct1991"},
            X("October 18 is circled in red. October 23 has a small star. October 25 says, in pencil, almost invisible: hide it. October 26 is blank. Every day after is blank.",
              "10월 18일에 빨간 동그라미. 10월 23일에는 작은 별표. 10월 25일에는 거의 보이지 않는 연필 글씨로: 숨겨 두기. 10월 26일은 비어 있다. 그 뒤로는 모든 날이 비어 있다."),
            F("hide_it_seen")]},
    {"id": "desk_drawer", "label_en": "Desk drawer", "label_ko": "책상 서랍",
     "do": [{"if": "!got_brass_key", "then": [{"sfx": "drawer"},
              X("A label-maker tag: TAPES →, with the arrow pointing at nothing. Under it, a small brass key with a loop of string.",
                "라벨기로 뽑은 딱지: 테이프 → (TAPES →). 화살표는 아무것도 가리키지 않는다. 그 밑에 끈 고리가 달린 작은 황동 열쇠."),
              {"give": "brass_key"}, F("got_brass_key")]},
            {"else": [X("TAPES →, pointing at nothing.", "테이프 →. 아무것도 가리키지 않는 화살표.")]}]},
    {"id": "window", "label_en": "Window", "label_ko": "창문",
     "do": [X("The lake lies gray. A dock, a boathouse, a path between them. The window faces both.",
              "호수가 회색으로 누워 있다. 선착장, 보트하우스, 그 사이의 길. 창문은 둘 다 내려다본다."),
            N("She could see the boathouse from here. Remember that.", "로즈는 여기서 보트하우스를 볼 수 있었다. 기억해 둘 것.")]},
    {"id": "shelf_rectangle", "label_en": "Shelf", "label_ko": "선반",
     "do": [X("A clean rectangle in the dust, the size of a paperback. Or a small tape recorder.",
              "먼지 속의 깨끗한 직사각형. 문고판 책만 한 크기. 아니면 작은 녹음기만 한.")]},
    {"id": "closet", "label_en": "Closet", "label_ko": "벽장",
     "do": [
       {"if": "hatch_down", "then": [{"sfx": "ladder"}, {"go": "attic"}]},
       {"if": "closet_open", "then": [
         {"if": "item:pole", "then": [{"sfx": "hatch"}, {"take": "pole"}, F("hatch_down"), {"refresh": True},
            X("The pole's hook catches the string. The hatch drops, and a folding ladder slides down with a breath of colder air.",
              "막대의 갈고리가 끈에 걸린다. 해치가 내려오고, 접이식 사다리가 더 차가운 공기와 함께 미끄러져 내려온다.")]},
         {"else": [X("Inside, a ceiling hatch and a loop of string. The string is too high.", "안에는 천장 해치와 끈 고리. 끈이 너무 높다."),
                   {"hint": "The hatch needs something long. The hall closet might have it."}]}]},
       {"if": "item:brass_key", "then": [{"sfx": "key_lock"}, {"take": "brass_key"}, F("closet_open"), {"sfx": "door_open"}, {"refresh": True},
            X("The brass key turns. Inside, a ceiling hatch and a loop of string. The string is too high.",
              "황동 열쇠가 돌아간다. 안에는 천장 해치와 끈 고리. 끈이 너무 높다.")]},
       {"else": [{"sfx": "locked"}, X("Locked. A small keyhole, brass.", "잠겨 있다. 작은 황동 열쇠 구멍.")]}]},
    {"id": "pole", "label_en": "Ladder to the attic", "label_ko": "다락 사다리", "cursor": "go", "only_if": "hatch_down",
     "do": [{"sfx": "ladder"}, {"go": "attic"}]},
  ]}

# ---------------------------------------------------------------- attic (ch2)
rooms["attic"] = {
  "art": "s06_attic", "art_if": [["tin_open", "s06_attic_tin_open"]],
  "ambient": "attic", "fx": ["dust_light", "breath"],
  "title_en": "The attic", "title_ko": "다락방",
  "exits": [{"id": "down", "rect": [330, 730, 400, 62], "label_en": "Ladder down", "label_ko": "사다리로 내려가기", "cursor": "back",
             "do": [{"sfx": "ladder"}, {"go": "rose"}]}],
  "enter_once": [N("Three containers, and eight winters of dust. If I were hiding something from this family, I'd hide it in plain sight of nobody.",
                   "상자 세 개, 그리고 여덟 번의 겨울 동안 쌓인 먼지. 이 가족에게서 뭔가를 숨긴다면, 아무도 보지 않는 곳에 대놓고 숨기겠지.")],
  "hotspots": [
    {"id": "chest_cedar", "label_en": "Cedar chest", "label_ko": "삼나무 상자",
     "do": [{"sfx": "chest"}, X("Nothing but blankets and moths.", "담요와 좀벌레뿐이다.")]},
    {"id": "hatbox", "label_en": "Hat box", "label_ko": "모자 상자",
     "do": [{"sfx": "box"}, X("A cap, a medal, a lot of dust.", "모자 하나, 훈장 하나, 먼지 한가득.")]},
    {"id": "tin_sewing", "label_en": "Sewing tin, A.M.", "label_ko": "반짇고리 통, A.M.",
     "do": [{"if": "tin_open", "then": [X("Her mother's tin. Empty now, except for pins.", "어머니의 통. 이제 핀 말고는 비어 있다.")]},
            {"else": [{"sfx": "tin"}, F("tin_open"), {"refresh": True}, {"closeup": "cu_c08_sewing_tin"},
              N("A.M. Anne Marlow. Their mother. Rose hid the thing that mattered inside her mother's things.",
                "A.M. 앤 말로. 자매의 어머니. 로즈는 중요한 걸 어머니의 물건 속에 숨겼다."),
              {"give": "recorder"},
              {"doc": {"title_en": "Index card, Rose's handwriting", "title_ko": "인덱스 카드, 로즈의 필체", "hand": True,
                       "en": "If you're reading this I'm either in trouble or I was right. Probably both.\nThe tapes tell it. Start with the one in the machine.\nWhatever they say I did, I didn't. Don't take their word. Don't take mine. Check.\nR.",
                       "ko": "이걸 읽고 있다면 나는 곤경에 빠졌거나, 내가 옳았다는 뜻이야. 아마 둘 다겠지.\n테이프가 다 말해 줄 거야. 기계 안에 든 것부터 들어.\n사람들이 내가 뭘 했다고 하든, 나는 안 했어. 그 사람들 말 믿지 마. 내 말도 믿지 마. 확인해.\nR."}},
              {"evidence": "ev_recorder"},
              N("A tape that has been in an attic for eight winters is not a tape anymore. It's a rumor of a tape.",
                "여덟 번의 겨울을 다락방에서 난 테이프는 더 이상 테이프가 아니다. 테이프에 대한 소문일 뿐이다."),
              {"restore": "r3"}, {"seq": "rose_speaks"}]}]},
  ]}

# ---------------------------------------------------------------- sequences
seq["opening"] = [
  {"black": True}, {"sfx": "wind"}, {"sfx": "car_door"}, {"wait": 0.8}, {"sfx": "gravel"}, {"wait": 1.0},
  {"card": "card_ch1"},
  {"go": "ext", "silent": True},
  N("Field notes. Friday, November twelfth, nineteen ninety-nine. The Marlow house, Lake Road. Beth, Richard Marlow's niece, mailed me the key. She said the house has been closed since the fall of ninety-one. She did not say it would be this f[censor]ucki[/censor]ng cold. People who mail you a key never do.",
    "취재 노트. 1999년 11월 12일 금요일. 레이크 로드의 말로 가(家). 리처드 말로의 조카 베스가 열쇠를 우편으로 보내 줬다. 집은 1991년 가을부터 닫혀 있었다고 했다. 이렇게 좆[censor]같[/censor]이 추울 거란 말은 없었다. 열쇠를 우편으로 부치는 사람들은 늘 그 말을 빼먹는다."),
  N("Two sisters. Rose, twenty-one. Lily, eighteen. The county's version: grief and shame. The older one knocked up and ashamed, according to a clinic paper nobody ever checked; the younger one following her into the lake. Everybody agrees. In my experience, when everybody agrees, somebody got paid, somebody got laid, or somebody got scared.",
    "두 자매. 로즈, 스물한 살. 릴리, 열여덟 살. 카운티의 설명은 슬픔과 수치심이다. 아무도 확인해 보지 않은 클리닉 서류에 따르면 언니는 배가 불러 와 부끄러워했고, 동생이 그 뒤를 따라 호수로 들어갔다는 것. 모두가 동의한다. 내 경험상, 모두가 동의할 때는 누군가 돈을 받았거나, 누군가 재미를 봤거나, 누군가 겁을 먹은 거다."),
  N("Three of us have touched this story. One wrote it, one started to dig and got a lawyer's letter for her trouble, and I am the third. My rule is the same as always. What's written down. What isn't.",
    "이 이야기를 건드린 사람은 우리 셋이다. 한 명은 글을 썼고, 한 명은 파헤치다 변호사 편지 한 통을 받고 떠났고, 나는 세 번째다. 내 원칙은 변함없다. 적힌 것. 적히지 않은 것."),
  {"objective": "obj_enter"},
]
seq["after_desk"] = [  # Dana's tape finished (1.6 / 1.7)
  N("Dana stopped here. She wrote that something in the house was listening. I'd put that down to stress and cheap wine, except it isn't what she said. She said it still was.",
    "다나는 여기서 멈췄다. 그녀는 집 안의 뭔가가 듣고 있다고 적었다. 스트레스와 싸구려 와인 탓으로 돌릴 수도 있겠지만, 그녀가 한 말은 그게 아니었다. 그녀는 그것이 아직도 듣고 있다고 말했다."),
  {"sfx": "counter_tick"}, {"wait": 1.2}, {"sfx": "click_far"}, {"wait": 0.6},
  N("Upstairs.", "위층."),
  F("ch1_done"), {"card": "card_ch2"}, {"go": "hall"}, {"objective": "obj_upstairs"},
]
seq["rose_speaks"] = [  # 2.5, after the restore puzzle
  {"ghost": "r3_ghost"},
  N("I've had a lot of liars on tape. Cops, councilmen, a bishop with a girlfriend in Toledo. Liars don't say \"I'm telling you because nobody else is going to.\" They say \"to be honest.\"",
    "테이프에 거짓말쟁이를 수도 없이 담아 봤다. 경찰, 시의원, 톨레도에 애인을 둔 주교도 하나. 거짓말쟁이는 \"아무도 말해 주지 않을 테니까 내가 말하는 거야\"라고 하지 않는다. \"솔직히 말해서\"라고 한다."),
  N("Rose says Mom sent her to the lake. I have a sentence from a hallway, and a kid's... no. A grown woman's fear. Twenty-one. I keep making them younger; everybody does. I can't put fear on the air. Fear doesn't have a date on it. I need the paper.",
    "로즈는 엄마가 자기를 호수로 보냈다고 말한다. 내게는 복도에서 나온 문장 하나와, 어린애의... 아니. 다 큰 여자의 두려움이 있다. 스물하나. 나는 자꾸 그들을 더 어리게 만든다. 다들 그런다. 두려움을 방송에 내보낼 수는 없다. 두려움엔 날짜가 없다. 나는 그 서류가 필요하다."),
  {"claim": ["C1", "Helen was on the phone with someone that night. (Check against the phone bill.)", "그날 밤 헬렌은 누군가와 통화하고 있었다. (전화 요금 청구서와 대조할 것.)"]},
  {"claim": ["C2", "Helen sent Rose to the lake. (Unverified. Revisit.)", "헬렌이 로즈를 호수로 보냈다. (미확인. 다시 확인할 것.)"]},
  {"claim": ["C3", "They put a paper in front of Dad. (Look for the paper.)", "사람들이 아빠 앞에 서류를 내밀었다. (그 서류를 찾을 것.)"]},
  F("rose_spoke"), {"objective": "obj_bill"},
]
seq["ch2_check"] = [  # after the bill or the call: what's left in chapter 2
  {"if": "c1_verified&pete_called&!ch2_done", "then": [{"seq": "ch2_end"}]},
  {"if": "ch2_done", "then": []},
  {"if": "c1_verified", "then": [{"objective": "obj_pete"}]},
  {"else": [{"objective": "obj_bill"}]},
]
seq["ch2_end"] = [  # 2.8
  {"wait": 1.0},
  N("Rose said a car, and a paper, and a door. Of those three, the paper is the only one I can touch. Paper doesn't cry and it doesn't haunt anybody; that's why I trust it. The study is down the hall.",
    "로즈는 차와 서류와 문을 말했다. 그 셋 중 내가 손으로 만질 수 있는 건 서류뿐이다. 서류는 울지도 않고 누구에게 들러붙지도 않는다. 그래서 믿는다. 서재는 복도 아래쪽에 있다."),
  {"cold": 0.7}, {"sfx": "ghostbreath", "db": -6.0}, {"wait": 2.2}, {"sfx": "door_open_slow"}, {"wait": 1.0},
  X("The study door, which was shut, is now open an inch.", "닫혀 있던 서재 문이 이제 한 뼘쯤 열려 있다."),
  F("study_ajar"), F("ch2_done"), {"objective": "obj_study"},
]

# R3 restore sections (2.4) and ghost lines (2.5)
tapes = {
 "r3": {"label": "R3 — Oct 26, hall", "sections": [
   [{"t": 0.0, "who": "rose", "en": "October twenty-sixth. Seven-ten p.m. I'm in the hall. They took my door key.", "ko": "10월 26일. 저녁 7시 10분. 나는 복도에 있어. 내 방 열쇠를 가져갔어.", "g": 0.2},
    {"t": 0.0, "who": "rose", "en": "Dad left an hour and a half ago. Mom is on the kitchen phone. I'm holding this up to the door.", "ko": "아빠는 한 시간 반 전에 나갔어. 엄마는 부엌 전화로 통화 중이야. 이걸 문에 대고 있는 중이야.", "g": 0.25}],
   [{"t": 0.0, "who": "helen_muffled", "en": "...No, Richard. Don't come back tonight. Stay there, finish your bottle, and let me handle it.", "ko": "...아니, 리처드. 오늘 밤엔 돌아오지 마요. 거기서 그 병이나 마저 비우고, 내가 처리하게 둬요.", "g": 0.45},
    {"t": 0.0, "who": "helen_muffled", "en": "I'll take care of it tonight.", "ko": "오늘 밤에 내가 알아서 할게요.", "g": 0.5},
    {"t": 0.0, "who": "helen_muffled", "en": "She'll be gone by morning.", "ko": "그 애는 아침이면 사라져 있을 거예요.", "g": 0.5}],
   [{"t": 0.0, "who": "rose", "en": "Gone. She said gone.", "ko": "사라진다고. 엄마가 사라진다고 했어.", "g": 0.3},
    {"t": 0.0, "who": "rose", "en": "Okay. Okay. F[censor]uc[/censor]k. Okay.", "ko": "알았어. 알았어. 씨[censor]발[/censor]. 알았어.", "g": 0.3}]],
  "after": [{"flag": "r3_restored"}, {"evidence": "ev_take_care"},
            N("A wife on the phone to a husband who's checked into room fourteen with a bottle. On paper, that's all it is; half the marriages in this county have had that call, usually with somebody else in the room. It's the voice that isn't on paper.",
              "술병을 끼고 14호실에 든 남편에게 아내가 전화를 걸고 있다. 종이 위에서는 그게 전부다. 이 카운티 부부의 절반은 그런 통화를 해 봤을 거다. 대개는 방 안에 다른 누군가가 있는 채로. 종이에 담기지 않는 건 그 목소리다.")]},
 "r3_ghost": {"counter_start": 75, "lines": [
   {"who": "rose_ghost", "en": "Is this on? ...It's on. Okay.", "ko": "켜졌나? ...켜졌네. 좋아.", "g": 0.2, "flash": "H01_deck_voice", "counter": 75},
   {"who": "rose_ghost", "en": "My name is Rose Marlow. I'm twenty-one. I'm telling you because nobody else is going to.", "ko": "내 이름은 로즈 말로. 스물한 살이야. 아무도 말해 주지 않을 테니까 내가 말하는 거야.", "g": 0.15, "flash": "H01_deck_voice", "counter": 85},
   {"who": "rose_ghost", "en": "There was a car on the road, in October. I saw what I saw.", "ko": "10월에 길에 차가 있었어. 나는 내가 본 걸 봤어.", "g": 0.3, "flash": "H02_county_road", "counter": 100},
   {"who": "rose_ghost", "en": "She said it through the door. I'll take care of it. She sent me to the lake.", "ko": "엄마가 문 너머로 말했어. 내가 알아서 할게요. 엄마가 나를 호수로 보냈어.", "g": 0.5, "flash": "H03_door_hands", "counter": 112},
   {"who": "rose_ghost", "en": "They put a paper in front of Dad. A paper that said I was pregnant. Eight weeks. He believed it before he got to the bottom.", "ko": "사람들이 아빠 앞에 서류를 내밀었어. 내가 임신했다는 서류를. 8주래. 아빠는 끝까지 읽기도 전에 믿었어.", "g": 0.4, "flash": "H04_clinic_page", "counter": 125},
   {"who": "rose_ghost", "en": "Write down what's written down. Then find what isn't.", "ko": "적혀 있는 걸 적어 둬. 그리고 적혀 있지 않은 걸 찾아.", "g": 0.2, "flash": "", "counter": 140}]},
}

# P5: the phone bill (2.6). Rows with a "field" can be tagged against a claim.
bills = {
 "d_phone_bill": {
  "title_en": "LAKE TELEPHONE CO.  ITEMIZED TOLL CALLS", "title_ko": "레이크 전화회사 (LAKE TELEPHONE CO.) 장거리 통화 내역서",
  "sub_en": "Account: MARLOW, R.   Billing period ending Oct 31, 1991", "sub_ko": "계정: MARLOW, R.   청구 기간 종료일 1991년 10월 31일",
  "slip_en": "Pay by 11/10", "slip_ko": "11/10까지 납부",
  "rows": [
   {"d": "10/04", "t": "19:22", "en": "Mill Street Pizza", "ko": "밀 스트리트 피자 (Mill Street Pizza)", "m": "0:03"},
   {"d": "10/12", "t": "10:05", "en": "Dayton, OH (Carol M.)", "ko": "오하이오주 데이턴 (캐럴 M.)", "m": "14:20"},
   {"d": "10/26", "t": "16:48", "en": "Lakeshore Bus Lines", "ko": "레이크쇼어 버스 (Lakeshore Bus Lines)", "m": "0:02", "field": "bus_call"},
   {"d": "10/26", "t": "19:10", "en": "Lakeview Motor Inn", "ko": "레이크뷰 모터 인 (Lakeview Motor Inn)", "m": "0:06", "field": "motel_call"},
   {"d": "10/29", "t": "09:40", "en": "Sheriff's Dept.", "ko": "보안관 사무소 (Sheriff's Dept.)", "m": "0:04"}],
  "solve": {"claim": "C1", "field": "motel_call", "flag": "c1_verified", "verify": "C1",
            "do": [N("Seven-ten, six minutes, to the Lakeview Motor Inn. The husband was in a motel room off the highway with a bottle, and the wife was on the phone telling him to stay put. Rose heard the right call.",
                     "7시 10분, 6분간, 레이크뷰 모터 인으로. 남편은 술병을 끼고 고속도로변 모텔 방에 있었고, 아내는 그에게 거기 가만있으라고 전화하고 있었다. 로즈는 맞는 통화를 들었다."),
                   {"evidence": "ev_phone_motel"}]},
  "side": {"field": "bus_call", "flag": "bus_question_open",
           "do": [{"question": ["Q1", "Why did Helen call a bus line two hours before Rose was supposed to be 'in trouble'?",
                                "로즈가 '곤경에 빠졌다'는 시각보다 두 시간 일찍, 헬렌은 왜 버스 회사에 전화를 걸었을까?"]},
                  N("Sixteen forty-eight. Two minutes, to a bus line. Two hours before anything happened.",
                    "16시 48분. 버스 회사에 2분. 무슨 일이 일어나기 두 시간 전이다.")]},
  "wrong": N("That doesn't tell me anything about Helen and that night.", "이건 헬렌과 그날 밤에 대해 아무것도 알려 주지 않아."),
  "ui": {"en": {"claims": "CLAIMS TO CHECK", "pick_claim": "Pick a claim.", "pick_row": "Pick the line on the bill that bears on it.",
                "check": "CHECK", "close": "PUT IT BACK", "verified": "verified", "cols": "DATE   TIME   NUMBER CALLED                    MIN"},
         "ko": {"claims": "확인할 주장", "pick_claim": "주장을 하나 고르세요.", "pick_row": "그 주장과 관련된 청구서의 줄을 고르세요.",
                "check": "대조하기", "close": "서랍에 넣기", "verified": "확인됨", "cols": "날짜   시각   통화 상대                        분"}}},
}

# 2.7: the call to Pete Lund. Each question once, any order; the closing comes after at least two.
def P(en, ko): return L("pete", en, ko)
def ICE(): return {"sfx": "ice"}
calls = {
 "pete": {
  "name": "PETE LUND", "sub_en": "COUNTY COURIER, RETIRED", "sub_ko": "카운티 쿠리어, 퇴직",
  "intro": [
    P("Lund.", "룬드입니다."),
    N("Mr. Lund, I'm producing a documentary about the Marlow sisters. May I ask you some questions?",
      "룬드 씨, 저는 말로 자매에 관한 다큐멘터리를 제작하고 있습니다. 몇 가지 여쭤봐도 될까요?"),
    P("Ah. Another one. Dana called, years ago. She was kind about it. You sound like you've already got me down as the son of a b[censor]itc[/censor]h in this story.",
      "아. 또 하나 왔군. 다나가 몇 년 전에 전화했었지. 그 사람은 점잖게 굴었지. 당신은 벌써 나를 이 이야기의 개[censor]새[/censor]끼로 적어 둔 목소리로 들리는데."),
    N("I haven't decided anything.", "아무 결론도 내리지 않았습니다."),
    P("That's the first lie of the evening. Don't worry, I've told worse. Go ahead.",
      "그게 오늘 저녁 첫 번째 거짓말이군. 걱정 마시오, 나는 더한 것도 해 봤으니. 어디 물어보시오.")],
  "options": [
   {"id": "shame", "en": "Where did the 'shame' come from?", "ko": "'수치(shame)'라는 말은 어디서 나왔습니까?", "do": [
     P("Helen handed me a photocopy. A clinic record with a girl's name on it. I didn't print it. I printed \"shame\". In a town that size you print \"shame\" and by Sunday every kitchen table has her knocked up by some married professor and sneaking off to the clinic on Mill Street. I never wrote the word s[censor]lu[/censor]t. I didn't have to.",
       "헬렌이 복사본 한 장을 내게 건넸소. 여자애 이름이 적힌 병원 기록이었지. 나는 그걸 싣지 않았소. 나는 '수치'라고 실었지. 그만한 동네에서 '수치'라고 찍어 내면, 일요일쯤엔 집집마다 식탁에서 그 애가 유부남 교수한테 배가 불러서 밀 스트리트 클리닉에 몰래 드나들었다는 얘기가 돼 있소. 나는 '걸[censor]레[/censor]년'이라는 말은 한 번도 안 썼소. 쓸 필요가 없었지."),
     P("I should have called the clinic. Thirty years in that paper and I didn't make one call. When the family hands you something sad, you don't ask for the original. You say thank you and you make deadline.",
       "병원에 전화를 해 봤어야 했는데. 그 바닥에서 서른 해를 보냈으면서 전화 한 통을 안 했소. 가족이 슬픈 사연을 건네면, 원본을 달라고 하지 않는 법이오. 고맙다고 하고 마감을 맞추지."),
     {"evidence": "ev_pete_photocopy"}]},
   {"id": "friend", "en": "Who was 'a close family friend'?", "ko": "'가까운 가족 친구'는 누구였습니까?", "do": [
     {"if": "ev:ev_same_source", "then": [P("You've read both. Then you know.", "둘 다 읽었구려. 그럼 알겠군.")]},
     {"else": [P("Why would you...?", "왜 당신이...?"), {"wait": 1.2},
               P("I'd tell you it was a source I was protecting.", "보호하고 있는 취재원이었다고 말해 두겠소.")]},
     P("Her. It was always her. Seventy-six, ninety-one. She wouldn't give her name and she wouldn't stop talking. I told myself the sourcing was kindness. It was convenience. Kindness doesn't sell papers.",
       "그 사람이오. 늘 그 사람이었지. 76년에도, 91년에도. 이름은 끝내 밝히지 않으면서 말은 끝도 없이 했소. 나는 취재원을 숨겨 주는 게 친절이라고 스스로를 타일렀지. 실은 편해서였소. 친절로는 신문이 안 팔리니까."),
     ICE(),
     P("And since you'll dig it up anyway: I slept with her. That week, in ninety-one. She came to my apartment with the photocopy in her purse and left with the story she wanted. Eight years I've told myself I was the one who got something out of it.",
       "어차피 당신이 파낼 테니 말하지. 그 여자와 잤소. 그 주에, 91년에. 핸드백에 복사본을 넣고 내 아파트에 왔다가, 원하던 기사를 들고 나갔지. 8년 동안 나는 덕을 본 쪽이 나라고 스스로를 속여 왔소."),
     {"evidence": "ev_source_helen"}]},
   {"id": "widow", "en": "Tell me about the Widow Hale.", "ko": "헤일 미망인에 대해 말씀해 주십시오.", "do": [
     P("Frank Hale came off a ladder onto the patio, head first, and lay there with the hose still running. I wrote that she'd moved it. A good-looking widow and a ladder: by Part 3 the town had her screwing half the volunteer fire department, and I never printed a word to stop it. A jury of one, and the one was me. She was cleared in three weeks. I printed that on page nine, three inches. She's right to hate us.",
       "프랭크 헤일은 사다리에서 파티오 바닥으로 머리부터 떨어졌소. 호스에선 물이 계속 흐르고 있었지. 나는 그 부인이 사다리를 옮겨 놓았다고 썼소. 반반한 미망인에 사다리 하나. 3부가 나갈 즈음엔 온 동네가 그 여자가 의용소방대 절반과 붙어먹는다고 떠들었는데, 나는 그걸 막는 말 한 줄 싣지 않았소. 배심원이 한 명뿐인 재판이었는데, 그 한 명이 나였소. 부인은 3주 만에 혐의를 벗었소. 나는 그걸 9면에 3인치로 실었지. 부인이 우리를 미워하는 건 당연하오."),
     {"evidence": "ev_pete_widow"}]},
   {"id": "log", "if": "ev:ev_dawn_vs_2340", "en": "Did you check the sheriff's log in 1991?", "ko": "1991년에 보안관 기록부를 확인하셨습니까?", "do": [
     P("...No. Helen told me she found them at dawn. I wrote dawn. Dawn's a nice word. It's what people say when they don't want to give you a time.",
       "...아니. 헬렌이 새벽에 그 애들을 찾았다고 말했소. 나는 새벽이라고 썼고. 새벽이란 말은 듣기 좋지. 시각을 대고 싶지 않을 때 사람들이 쓰는 말이오.")]}],
  "min": 2,
  "hangup_en": "That's all for now, Mr. Lund.", "hangup_ko": "오늘은 여기까지 하겠습니다, 룬드 씨.",
  "closing": [
    P("If you're going to be fair, be fair to her. And if you're going to be right, be right first.",
      "공정하려거든 그 사람에게도 공정하시오. 그리고 옳으려거든 먼저 옳아야 하오."),
    P("Rose wanted to be a reporter. She came to the paper once to ask me how. I told her to listen more than she talked.",
      "로즈는 기자가 되고 싶어 했소. 한번 신문사에 와서 방법을 물었지. 나는 말하는 것보다 더 많이 들으라고 했소."),
    {"wait": 1.4}, ICE(), {"wait": 0.8},
    P("I didn't take my own advice.", "나는 내 충고를 따르지 않았지.")]},
}

items = {
  "brass_key": {"en": "Brass key (closet)", "ko": "황동 열쇠 (벽장)", "icon": "keys",
                "desc_en": "Small, brass, on a loop of string. Rose's.", "desc_ko": "작은 황동 열쇠, 끈 고리가 달렸다. 로즈의 것."},
  "pole": {"en": "Window pole", "ko": "창문 막대", "icon": "pole",
           "desc_en": "Long, with a brass hook. For things that hang too high.", "desc_ko": "길고 끝에 놋쇠 갈고리가 있다. 너무 높이 매달린 것에 쓴다."},
  "recorder": {"en": "Micro-cassette recorder (R3)", "ko": "마이크로카세트 녹음기 (R3)", "icon": "tape_recorder",
               "desc_en": "Rose's recorder. The tape inside is R3.", "desc_ko": "로즈의 녹음기. 안의 테이프는 R3."},
  "pete_card": {"en": "Pete Lund's card", "ko": "피트 룬드의 명함", "icon": "pete_card",
                "desc_en": "A home number in pen on the back. Needs a phone.", "desc_ko": "뒷면에 펜으로 쓴 집 전화번호. 전화기가 필요하다."},
}
objectives = {
  "obj_enter": {"en": "Go inside. Find Dana's tape.", "ko": "안으로 들어가 다나의 테이프를 찾는다.",
                "hints": [["The front door. Beth's key.", "현관문. 베스의 열쇠."], ["Dana's box is in the living room, off the hall.", "다나의 상자는 복도 옆 거실에 있다."]]},
  "obj_desk": {"en": "Listen to Dana's tape. Check her papers.", "ko": "다나의 테이프를 듣고 서류를 확인한다.",
               "hints": [["Dana typed what she heard. Is there anything on the tape that she didn't type?", "다나는 들은 걸 타자했다. 테이프에 있는데 그녀가 타자하지 않은 게 있나?"],
                         ["Listen near 01:40. Her voice stops, but the tape doesn't.", "01:40 근처를 들어 봐. 그녀의 목소리는 멈추지만 테이프는 멈추지 않는다."],
                         ["Look at when each document says Helen found them.", "각 문서가 헬렌이 그들을 언제 발견했다고 하는지 봐."]]},
  "obj_upstairs": {"en": "Something clicked upstairs. Find it.", "ko": "위층에서 딸깍 소리가 났다. 찾아라.",
                   "hints": [["She wrote 'hide it' on the twenty-fifth. Where would a person hide something small?", "로즈는 25일에 '숨겨 두기'라고 적었어. 작은 물건이라면 사람이 어디에 숨길까?"],
                             ["The hatch needs something long. The hall closet might have it.", "해치에는 긴 물건이 필요해. 복도 벽장에 있을지도 몰라."],
                             ["Her mother's things. Look at the initials on the tin.", "어머니의 물건들. 통에 새겨진 이니셜을 봐."]]},
  "obj_restore": {"en": "Restore the tape.", "ko": "테이프를 복원한다.",
                  "hints": [["The wobble speeds up and slows down. Chase it with the wheel.", "출렁임이 빨라졌다 느려졌다 해. 휠로 쫓아가 봐."],
                            ["Too little hiss reduction and the words stay buried. Too much and they go dull. Find the middle.", "히스를 너무 덜 줄이면 말이 묻혀 있고, 너무 많이 줄이면 먹먹해져. 중간을 찾아."],
                            ["Go slow. The needle is a lazy animal.", "천천히. 바늘은 게으른 짐승이야."]]},
}
objectives.update({
  "obj_bill": {"en": "Check Rose's claim: Helen was on the phone that night.", "ko": "로즈의 주장을 확인한다: 그날 밤 헬렌은 통화 중이었다.",
               "hints": [["Rose says Mom was on the phone. Is there a record of calls?", "로즈는 엄마가 통화 중이었다고 했어. 통화 기록이 있을까?"],
                         ["The hall console drawer sticks. There's mail in it.", "복도 콘솔 서랍이 뻑뻑해. 안에 우편물이 있어."],
                         ["Look for a call at about 19:10.", "19:10쯤의 통화를 찾아봐."]]},
  "obj_pete": {"en": "Call the man who wrote the story.", "ko": "그 기사를 쓴 사람에게 전화한다.",
               "hints": [["Pete Lund wrote both articles. Dana would have tried to reach him.", "두 기사 모두 피트 룬드가 썼다. 다나라면 그에게 연락하려 했을 거야."],
                         ["Look in Dana's box again. Then the hall phone.", "다나의 상자를 다시 봐. 그다음 복도 전화기."]]},
  "obj_study": {"en": "The study is down the hall.", "ko": "서재는 복도 아래쪽에 있다.",
                "hints": [["The study door is open now.", "서재 문이 이제 열려 있다."]]},
})
evidence = {
  "ev_phone_motel": ["Phone bill: 10/26 19:10, six minutes to the Lakeview Motor Inn. C1 holds.", "전화 요금 청구서: 10/26 19:10, 레이크뷰 모터 인으로 6분. C1 확인."],
  "ev_pete_photocopy": ["Pete: Helen handed him a photocopy of a clinic record. He never checked it.", "피트: 헬렌이 병원 기록 복사본을 건넸다. 그는 확인하지 않았다."],
  "ev_source_helen": ["Pete: the 'close family friend' was Helen, in 1976 and in 1991.", "피트: '가까운 가족 친구'는 1976년에도 1991년에도 헬렌이었다."],
  "ev_pete_widow": ["Pete: his 1976 series as good as convicted Helen of Frank Hale's death. She was cleared.", "피트: 1976년 연재는 프랭크 헤일의 죽음을 헬렌 탓으로 몰았다. 그녀는 혐의를 벗었다."],
  "ev_recorder": ["Rose's micro-cassette recorder, hidden in her mother's sewing tin", "어머니의 반짇고리 통에 숨겨져 있던 로즈의 마이크로카세트 녹음기"],
  "ev_take_care": ["R3: Helen on the phone, Oct 26: \"I'll take care of it tonight.\"", "R3: 10월 26일 헬렌의 통화: \"오늘 밤에 내가 알아서 할게요.\""],
  "ev_click_water": ["Click and water on Dana's tape, 01:42 (not in her transcript)", "다나의 테이프 01:42의 딸깍 소리와 물소리 (녹취록에 없음)"],
  "ev_dawn_vs_2340": ["Helen told the paper 'dawn'. The sheriff's log has her call at 23:40.", "헬렌은 신문에 '새벽'이라 했다. 보안관 일지엔 23:40 신고."],
  "ev_same_source": ["Both of Pete Lund's articles cite 'a close family friend'.", "피트 룬드의 두 기사 모두 '가까운 가족 친구'를 인용한다."],
}
exec(open(os.path.join(HERE, "ch3_content.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "board_content.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "dream_content.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "ch4_content.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "ch5_content.py"), encoding="utf-8").read())

game = {"start": "opening", "rooms": rooms, "sequences": seq, "tapes": tapes, "items": items,
        "objectives": objectives, "evidence": evidence, "bills": bills, "calls": calls, "puzzles": puzzles, "papers": papers, "board": board, "dream": dream, "links": links, "timelines": timelines, "interview": interview, "broadcast": broadcast,
        "desk_done_seq": "after_desk", "desk_objective": "obj_desk", "restore_objective": "obj_restore"}
json.dump(game, open(os.path.join(ROOT, "data", "game.json"), "w"), ensure_ascii=False, indent=1)
print("rooms", len(rooms), "sequences", len(seq))
