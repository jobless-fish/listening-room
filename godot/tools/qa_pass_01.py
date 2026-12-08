# QA pass 1: grammar, story-consistency and fact fixes found in the review of build 1.0
# (docs/qa_pass_01.md has the full report). Two parts:
#  E             text fixes. Each entry: (path, old, new, note). `path` is "<file>:<json/path>", e.g.
#                "game:rooms/hall/hotspots/3/ko". `old` must occur exactly once in that string; it is replaced
#                by `new`. An entry whose `new` text is already there (and `old` isn't, or is part of it) is
#                skipped, so re-running is safe.
#  structural()  changes to the shape of the data (new hint tiers, condition chains, puzzle links). Each
#                step finds what it changes by content and does nothing if it was already done.
# Applied in place to data/game.json and data/slice01.json; writes docs/qa_pass_01_changes.md (before/after).
# Run from godot/:  python3 -I tools/qa_pass_01.py
import json, os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FILES = {"game": "data/game.json", "slice01": "data/slice01.json"}

E = [
    ("game:rooms/hall/hotspots/0/do/1/then/0/say/ko", "빨간 불, 꾸준히. 메시지 셋. 베스가 지우지 말라고 한 게 옳았다.", "빨간 불이 깜박이지 않고 켜져 있다. 메시지 셋. 베스가 지우지 말라고 한 게 옳았다.", "KO-1"),
    ("game:rooms/hall/hotspots/6/do/1/then/0/then/3/say/ko", "부엌 자석이 노란 쪽지를 청구서에 붙여 놓았다:", "노란 쪽지 하나가 부엌 자석으로 청구서에 붙어 있다:", "KO-3"),
    ("game:rooms/living/hotspots/0/label_ko", "다나의 상자와 데크", "다나의 상자와 덱", "KO-4"),
    ("game:rooms/living/hotspots/0/do/7/then/1/doc/ko", "중요합니다.\n위트컴", "중요합니다.\n휘트컴", "KO-5"),
    ("game:rooms/kitchen/hotspots/4/do/0/say/ko", "자석 밑에 단정한 글씨의 쪽지: 빵. 우표. 캐롤에게 버스 건으로 전화.", "자석 밑에 단정한 글씨의 쪽지: 빵. 캐럴에게 버스 건으로 전화. 우표.", "KO-6, EN-1"),
    ("game:sequences/dusk/4/say/ko", "늦은 오후. 자갈길. 보스 씨의 트럭이 진입로에서 후진해 나간다. 작은 손 인사.", "늦은 오후. 자갈길. 보스 씨의 트럭이 진입로에서 후진해 나간다. 가볍게 손을 흔든다.", "KO-8"),
    ("game:sequences/dusk/18/say/ko", "50살 안팎으로,", "50대로,", "KO-9"),
    ("slice01:gate_message_ko", "테이프가 더 나아가지 않는다. 다나는 여기서 멈췄다. 먼저 그녀의 상자를 살펴보는 게 좋겠다.", "테이프가 더 이상 돌아가지 않는다. 다나는 여기서 멈췄다. 먼저 그녀의 상자를 살펴보는 게 좋겠다.", "KO-10"),
    ("slice01:evidence_titles_ko/ev_same_source", "피트 룬드의 두 기사 모두 '한 가까운 가족 친구'를 인용한다.", "피트 룬드의 두 기사 모두 '가까운 가족 친구'를 인용한다.", "KO-11"),
    ("slice01:docs/1/blocks/3/text_ko", "보안관 관계자들은 이번 사망을 비극이라고 했다.", "보안관 관계자들은 이번 사망 사건을 비극이라고 했다.", "KO-12"),
    ("slice01:docs/2/blocks/2/text_ko", "23:58: 출동 유닛 파견.", "23:41: 3호차·구급차 출동.", "KO-13, R-34/KO-13"),
    ("slice01:ui/ko/guide_box", "테이프가 02:00에서 멈췄습니다. 다나의 서류를 보세요. 한 문장을 클릭하고, 다른 서류에서 그것과 함께 참일 수 없는 문장을 클릭한 뒤 '모순 지적하기'.", "테이프가 02:00에서 멈췄습니다. 다나의 서류를 보세요. 한 문장을 클릭하고, 다른 서류에서 그것과 함께 참일 수 없는 문장을 클릭한 뒤 '모순 지적하기'를 누르세요.", "KO-14"),
    ("slice01:ui/ko/guide_finish", "테이프가 저절로 다시 돈다. 끝까지 들어 본다.", "테이프가 저절로 다시 돌아갑니다. 끝까지 들어 보세요.", "KO-15"),
    ("game:rooms/rose/enter_once/1/say/ko", "방은 샅샅이 뒤져졌다. 최근 일은 아니다. 처음엔 조심스럽게, 나중엔 허둥지둥. 찾을 게 뭔지 이미 아는 사람이 뒤지는 방식이다.", "누군가 이 방을 샅샅이 뒤졌다. 최근 일은 아니다. 처음엔 조심스럽게, 나중엔 허둥지둥. 찾을 게 뭔지 이미 아는 사람이 뒤지는 방식이다.", "KO-16"),
    ("game:bills/d_phone_bill/solve/do/0/say/ko", "로즈는 맞는 통화를 들었다.", "로즈가 들은 건 바로 이 통화였다.", "KO-19"),
    ("game:bills/d_phone_bill/wrong/say/ko", "이건 헬렌과 그날 밤에 대해 아무것도 알려 주지 않아.", "이건 헬렌과 그날 밤에 대해 아무것도 알려 주지 않는다.", "KO-20"),
    ("game:calls/pete/options/2/ko", "헤일 미망인에 대해 말씀해 주십시오.", "'과부 헤일'에 대해 말씀해 주십시오.", "KO-21"),
    ("game:calls/pete/options/3/ko", "1991년에 보안관 기록부를 확인하셨습니까?", "1991년에 보안관 일지를 확인하셨습니까?", "KO-22"),
    ("game:calls/pete/options/3/do/0/say/ko", "...아니. 헬렌이 새벽에 그 애들을 찾았다고 말했소. 나는 새벽이라고 썼고. 새벽이란 말은 듣기 좋지. 시각을 대고 싶지 않을 때 사람들이 쓰는 말이오.", "...안 했소. 헬렌이 새벽에 그 애들을 찾았다고 말했소. 나는 새벽이라고 썼고. 새벽이란 말은 듣기 좋지. 시각을 대고 싶지 않을 때 사람들이 쓰는 말이오.", "KO-23"),
    ("game:rooms/study/hotspots/6/do/0/say/ko", "카운티 법령집, 보트 엔진 책, 하도 읽어 물러진 서부 소설 한 칸. 맨 윗칸에 해마다 한 권씩, 1983년부터 1991년까지의 장부.", "카운티 법령집, 보트 엔진 책, 하도 읽어 물러진 서부 소설 한 칸. 맨 위 칸에 해마다 한 권씩, 1983년부터 1991년까지의 장부.", "KO-24"),
    ("game:puzzles/p6/ui/ko/sub", "둘 다 참일 수 없는 두 줄을 골라 연결하고, 수상한 한 곳은 하나만 골라 조사한다.", "둘 다 참일 수 없는 두 줄을 골라 연결하고, 수상한 곳 하나를 골라 조사한다.", "KO-25"),
    ("game:puzzles/p7/ui/ko/sub", "시험 종이에서 글자 하나를 누르고, 기록에서 같은 글자를 누른다. 이 기계의 이상한 점을 세 번 찾아라.", "시험 종이에서 글자 하나를 누르고, 기록에서 같은 글자를 누른다. 이 기계의 이상한 점 세 가지를 찾아라.", "KO-28"),
    ("game:rooms/boathouse/hotspots/2/do/1/else/0/say/ko", "루어, 고무 벌레, 그리고 그녀의 이름이 붙은 빈 칸.", "루어, 고무 벌레, 그리고 그녀의 이름이 붙은 빈칸.", "KO-30"),
    ("game:tapes/lily_mix/lines/1/ko", "난 창가에 있었어. 홀 시계가 막 9시를 쳤을 때, 불빛이 물가로 내려가는 게 보였어.", "난 창가에 있었어. 복도 시계가 막 9시를 쳤을 때, 불빛이 물가로 내려가는 게 보였어.", "KO-31"),
    ("game:tapes/lily_mix/lines/2/ko", "로즈가 들어갔어. 그다음에 나도 들어갔어. 너무 차가워서 데는 것 같았어. 그러다 아무렇지 않아졌어.", "언니가 들어갔어. 그다음에 나도 들어갔어. 너무 차가워서 데는 것 같았어. 그러다 아무렇지 않아졌어.", "KO-32"),
    ("game:tapes/lily_mix/lines/5/ko", "난 무섭지 않았어. 계속 생각했어, 누군가는 이걸 제대로 말해야 한다고.", "난 무섭지 않았어. 계속 생각했어, 누군가는 이걸 제대로 전해야 한다고.", "KO-33"),
    ("game:tapes/machine/lines/1/ko", "헬렌, 나야. 레이크뷰에 있어. 14호실. 나... 한 병 거의 다 비웠어. 그 애가... 맙소사. 전화해.", "헬렌, 나야. 레이크뷰에 있어. 14호실. 나... 한 병 거의 다 비웠어. 전화해, 그 애가... 맙소사. 전화해.", "KO-34"),
    ("game:tapes/machine/lines/3/ko", "예약 확인드립니다.", "예약을 확인해 드립니다.", "KO-35"),
    ("game:tapes/dana2/lines/0/ko", "테이프 두 번째. 오카포 부인, 교회 회관에서.", "테이프 2번. 오카포 부인, 교회 회관에서.", "KO-36"),
    ("game:tapes/dana2/lines/1/ko", "확실한 건, 고구마", "확실해요. 고구마", "KO-37"),
    ("game:tapes/dana2/lines/2/ko", "9시 반에 나갔어요. 기억나는 건, 캐서롤이 아직 따뜻했는데 하나도 안 싸 갔거든요.", "9시 반에 나갔어요. 기억나요. 캐서롤이 아직 따뜻했는데 하나도 안 싸 갔거든요.", "KO-38"),
    ("game:tapes/dana2/lines/4/ko", "아니요. 다음 날요. 추운 데 서 있던 사람 같은 모습이었어요.", "아니요. 다음 날이요. 추운 데 서 있던 사람 같은 모습이었어요.", "KO-39"),
    ("game:tapes/dana2/lines/7/ko", "그리고 터미널. 데이턴행 9시 15분 버스는 제시간에 떠났다. 결제된 좌석 하나를 빈 채로.", "그리고 터미널. 데이턴행 9시 15분 버스는 제시간에 떠났다. 결제된 좌석 하나를 비운 채로.", "KO-40"),
    ("game:links/p10/slots/0/solved/0/say/ko", "의붓오빠의 주머니", "의붓동생의 주머니", "KO-42"),
    ("game:sequences/p11_check/0/then/5/say/ko", "자전거를 탄 남자, 도랑에 처박힌 채 버려진.", "도랑에 처박힌 채 버려진, 자전거를 탄 남자.", "KO-44"),
    ("game:links/p11/slots/3/solved/0/say/ko", "부고는 22일에 실렸다. 영수증은 21일자. 그녀는 현금을 냈고, 그다음에 커피를 마시며 그의 기사를 읽었다.", "부고는 22일에 실렸다. 영수증은 21일자. 그녀는 현금을 냈고, 그다음에 커피를 마시며 그의 부고를 읽었다.", "KO-45"),
    ("game:links/p11/hint/2/say/ko", "로즈의 테이프에서 'On Nine'이라고 해. 보고서에 언급된 도로는 어디지?", "로즈의 테이프에서 '9번 도로에서'라고 해. 보고서에 언급된 도로는 어디지?", "KO-46"),
    ("game:papers/d_obit/ko", "릿지 초등학교에서 22년간 관리인으로 일해 온 월터 켐프(54세)가 금요일 밤 카운티 로드 9번 도로에서", "리지 초등학교에서 22년간 관리인으로 일해 온 월터 켐프(54세)가 금요일 밤 카운티 로드 9번에서", "KO-47"),
    ("game:papers/d_county_report/ko", "9번 도로.\n1991년", "9번.\n1991년", "KO-48"),
    ("game:broadcast/segments/3/ko", "카운티 로드 9번 도로의 자동차", "카운티 로드 9번의 자동차", "KO-49"),
    ("game:sequences/end_full/5/say/ko", "즉사였다고들 했어요. 그런데 보안관보 말로는, 새벽 5시에 우유 트럭이 반사판을 보기 전까지 아버지는 그 도랑에 누워 계셨대요. 그건 즉사가 아니에요.", "즉사였다고들 했어요. 그런데 보안관보 얘기로는, 새벽 5시에 우유 트럭이 반사판을 보기 전까지 아버지는 그 도랑에 누워 계셨대요. 그건 즉사가 아니에요.", "KO-50"),
    ("game:sequences/end_full/9/then/0/say/ko", "변호사 말로는 8년 만에 처음으로 맨정신이었다고 했다.", "변호사에 따르면, 8년 만에 처음으로 맨정신이었다고 한다.", "KO-51"),
    ("game:sequences/end_voices/3/say/ko", "휘트콤 & 프라이어", "휘트컴 앤드 프라이어", "KO-54"),
    ("game:sequences/credits/2/end/ko", "더 리스닝 룸\n\n적힌 것. 적히지 않은 것.\n\n(게임 끝)", "더 리스닝 룸 (THE LISTENING ROOM)\n\n적힌 것. 적히지 않은 것.\n\n(게임 끝)", "KO-55"),
    ("game:interview/opening/b/ko", "\"보이시는 책상 위에 올려 두겠습니다.\"", "\"잘 보이시게 책상 위에 올려 두겠습니다.\"", "KO-56"),
    ("game:interview/layer1/0/say/ko", "로즈는 문제가 있던 아이였어요. 애를 가졌고, 부끄러워했고, 호수가 그 애를 데려갔죠. 릴리가 뒤따라 갔고요. 그게 일어난 일이에요. 피트가 쓴 것도 그거고요.", "로즈는 문제가 있던 아이였어요. 애를 가졌고, 부끄러워했고, 호수가 그 애를 데려갔죠. 릴리가 뒤따라갔고요. 그게 일어난 일이에요. 피트가 쓴 것도 그거고요.", "KO-57"),
    ("game:interview/talk/0/lines/0/say/ko", "영리한 아이였어요. 제가 편하게 느끼기엔 너무 영리했죠. 뭐든 녹음했어요. 그 집엔 사생활이란 게 없었어요. 술 한 잔을 따르거나 남편과 싸우기만 해도 카세트에 남았죠.", "영리한 아이였어요. 제가 불편할 만큼 영리했죠. 뭐든 녹음했어요. 그 집엔 사생활이란 게 없었어요. 술 한 잔을 따르거나 남편과 싸우기만 해도 카세트에 남았죠.", "KO-58"),
    ("game:interview/talk/1/lines/1/say/ko", "그녀의 두 손이 한 번 꽉 조여진다.", "그녀가 두 손을 한 번 꽉 움켜쥔다.", "KO-59"),
    ("game:interview/talk/4/lines/0/say/ko", "데이턴으로 가게 돼 있었어요. 캐롤네로요. 로즈는 1년쯤 화를 냈겠지만 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요.", "데이턴으로 가게 돼 있었어요. 캐럴네로요. 로즈는 1년쯤 화를 냈겠지만 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요.", "KO-60"),
    ("game:interview/evidence/0/ko", "위조된 진료소 기록", "위조된 클리닉 기록", "KO-61"),
    ("game:interview/evidence/0/lines/2/say/ko", "그 진료소는 1990년 6월에 문을 닫았습니다.", "그 클리닉은 1990년 6월에 문을 닫았습니다.", "KO-62"),
    ("game:interview/evidence/0/lines/3/say/ko", "진료소가 언제 문 닫았는지는 저도 알아요.", "클리닉이 언제 문 닫았는지는 저도 알아요.", "KO-63"),
    ("game:broadcast/segments/0/note_ko", "진료소 폐쇄; 타자기 일치.", "클리닉 폐업; 타자기 일치.", "KO-64"),
    ("game:interview/evidence/3/ko", "시간표: 선착장에서의 2시간", "타임라인: 선착장에서의 2시간", "KO-65"),
    ("game:interview/evidence/3/lines/0/say/ko", "로즈의 시계는 9시 4분에 멈췄습니다. 당신은 9시 반에 교회를 나섰고요. 보안관 일지에 당신의 신고는 11시 40분입니다.", "로즈의 시계는 9시 4분에 멈췄습니다. 당신은 9시 반에 교회를 나섰고요. 보안관 일지에는 당신이 11시 40분에 신고한 것으로 되어 있습니다.", "KO-66"),
    ("game:interview/evidence/3/lines/5/say/ko", "거기 서 있었어요. 분을 세면서요. 전화하면 보안관이 오고, 보안관은 제이스가 어디 있느냐고 물을 거라고 생각했죠.", "거기 서 있었어요. 1분 1분 세면서요. 전화하면 보안관이 오고, 보안관은 제이스가 어디 있느냐고 물을 거라고 생각했죠.", "KO-67"),
    ("game:interview/evidence/4/lines/0/say/ko", "제이스는 오후 4시부터 마시고 있었어요. 그 남자 머리카락을 그릴에 매단 채 집에 왔어요. 그 애는 호스를 들었고, 문지른 건 저예요.", "제이스는 오후 4시부터 마시고 있었어요. 그릴에 그 남자 머리카락이 낀 채로 집에 왔어요. 그 애는 호스를 들었고, 문지른 건 저예요.", "KO-68"),
    ("game:interview/evidence/6/lines/5/say/ko", "그가 밀었습니까?", "제이스가 로즈를 밀었습니까?", "KO-69"),
    ("game:broadcast/segments/4/ko", "버스 표", "버스표", "KO-70"),
    ("game:broadcast/segments/4/note_ko", "통화 내역서, 정류장, 표 쪼가리.", "통화 내역서, 터미널, 표 쪼가리.", "KO-71"),
    ("game:broadcast/segments/7/note_ko", "'가까운 가족의 친구'에 대한 고백.", "'가까운 가족 친구'에 대한 고백.", "KO-72"),
    ("game:evidence/ev_lily_last/1", "릴리의 마지막 장, 10월 26일: 밤, 문 등 아래 보트하우스의 제이스 차; 선착장 위 두 사람, 한 명은 캔버스 재킷. 미완성.", "릴리의 마지막 장, 10월 26일: 밤, 문 위 등 아래 보트하우스의 제이스 차; 선착장 위 두 사람, 한 명은 캔버스 재킷. 미완성.", "KO-73"),
    ("game:evidence/ev_walkman/1", "릴리의 워크맨 테이프: 홀 시계가 9시를 침; 엄마가 선착장에 서 있었음; 얼굴에 달빛.", "릴리의 워크맨 테이프: 복도 시계가 9시를 침; 엄마가 선착장에 서 있었음; 얼굴에 달빛.", "KO-74"),
    ("game:evidence/ev_pete_photocopy/1", "피트: 헬렌이 병원 기록 복사본을 건넸다. 그는 확인하지 않았다.", "피트: 헬렌이 클리닉 기록 복사본을 건넸다. 그는 확인하지 않았다.", "KO-75"),
    ("game:items/pete_card/desc_ko", "뒷면에 펜으로 쓴 집 전화번호. 전화기가 필요하다.", "뒷면에 연필로 쓴 집 전화번호. 전화기가 필요하다.", "KO-76"),
    ("game:objectives/obj_study/ko", "서재는 복도 아래쪽에 있다.", "서재는 복도 안쪽에 있다.", "KO-77"),
    ("game:objectives/obj_dana_tab/hints/0/1", "거실의 그녀 상자. 맨 뒤를 봐.", "거실에 있는 그녀의 상자. 맨 뒤를 봐.", "KO-78"),
    ("game:objectives/obj_desk/hints/2/1", "각 문서가 헬렌이 그들을 언제 발견했다고 하는지 봐.", "각 문서가 헬렌이 자매를 언제 발견했다고 하는지 봐.", "KO-79"),
    ("game:evidence/ev_timeline/1", "타임라인: 로즈의 시계 21:04에 멈춤; 9:15 버스는 그녀 없이 출발; 헬렌 도착 ~21:42; 신고 23:40. 거의 2시간.", "타임라인: 로즈의 시계 21:04에 멈춤; 21:15 버스는 그녀 없이 출발; 헬렌 도착 ~21:42; 신고 23:40. 거의 2시간.", "KO-81"),
    ("game:rooms/kitchen/hotspots/4/do/0/say/en", "A note under a magnet, in a tidy hand: Bread. Stamps. Call Carol re: bus.", "A note under a magnet, in a tidy hand: Bread. Call Carol re: bus. Stamps.", "EN-1"),
    ("slice01:ui/en/guide_box", "can't both be true.", "contradicts it.", "EN-3"),
    ("slice01:contradictions/1/resolution_text", "friend'.", "friend.'", "EN-4"),
    ("slice01:evidence_titles/ev_same_source", "Both of Pete Lund's articles cite 'a close family friend'.", "Both of Pete Lund's articles cite 'a close family friend.'", "EN-5"),
    ("game:rooms/rose/hotspots/0/do/0/say/en", "forget Monday.", "forget. Don't forget Monday.", "EN-7"),
    ("game:rooms/landing/hotspots/1/do/0/then/2/then/0/say/en", "I knock. No answer. The door opens anyway, an inch, on its own weight.", "I knock. No answer. The door opens anyway, an inch, under its own weight.", "EN-8"),
    ("game:calls/pete/options/2/do/0/say/en", "moved it.", "moved the ladder.", "EN-9"),
    ("game:calls/pete/options/0/do/0/say/en", "\"shame\".", "\"shame.\"", "EN-10"),
    ("game:sequences/ch3_end/4/say/en", "care home", "nursing home", "EN-14"),
    ("game:puzzles/p6/links/0/en", "Sixteen months", "Fifteen months", "EN-15"),
    ("game:puzzles/p6/solve/0/say/en", "sixteen months. A signature traced", "fifteen months. A signature lifted", "EN-16, R-13"),
    ("game:puzzles/p6/solve/4/say/en", "original because", "original, and", "EN-17"),
    ("game:sequences/ch3_know/1/claim/1", "4:12 PM.", "4:12 p.m.", "EN-20"),
    ("game:rooms/lily/hotspots/1/do/0/then/4/say/en", "her mother", "Mom", "EN-26"),
    ("game:rooms/dock/hotspots/2/do/1/else/0/say/en", "her mother's", "Mom's", "EN-27"),
    ("game:rooms/boathouse/enter_once/0/say/en", "bakelite", "Bakelite", "EN-29"),
    ("game:timelines/p8/cards/5/miss/say/en", "Dana's copy of the sheriff's log. Not 'dawn'.", "Dana's copy of the sheriff's log. Not 'dawn.'", "EN-30"),
    ("game:links/p10/slots/0/solved/1/say/en", "'Take care", "'I'll take care", "EN-31"),
    ("game:links/p11/slots/1/prompt_en", "The road · where the report happened, and where Jace said he hit something.", "The road · where the report says it happened, and where Jace said he hit something.", "EN-35"),
    ("game:interview/evidence/2/lines/1/say/en", "I gave him a great deal that week; you'll have worked out what. He wrote \"dawn\".", "I gave him a great deal that week; you'll have worked out what. He wrote \"dawn.\"", "EN-38"),
    ("game:links/p11/slots/2/solved/0/say/en", "him'. She", "him.' She", "EN-39"),
    ("game:broadcast/segments/7/note_en", "The confession about 'a close family friend'.", "The confession about 'a close family friend.'", "EN-40"),
    ("game:broadcast/segments/1/note_en", "The coroner's watch, the potluck, the log: two hours on the dock.", "Rose's watch, the potluck, the log: two hours on the dock.", "EN-41"),
    ("game:items/pete_card/desc_en", "A home number in pen on the back. Needs a phone.", "A home number in pencil on the back. Needs a phone.", "EN-43"),
    ("game:evidence/ev_machine_bus/0", "PM: the depot confirms a paid seat for R. Marlow on the 9:15. Her", "p.m.: the depot confirms a paid seat for R. Marlow on the 9:15. Helen's", "EN-44"),
    ("game:evidence/ev_closing/0", "County Courier, May 29 1990: the Ridgeway clinic closes June 30, 1990", "County Courier, May 29, 1990: the Ridgeway clinic closes June 30, 1990", "EN-45"),
    ("game:evidence/ev_copy_receipt/0", "Mill Street Copy, Oct 24 1991, 4:12 PM: three copies", "Mill Street Copy, Oct 24, 1991, 4:12 p.m.: three copies", "EN-48"),
    ("game:evidence/ev_bus_stub/0", "Bus ticket: R. Marlow, Sat Oct 26, 9:15 PM to Dayton. Unpunched. In Jace's pocket.", "Bus ticket: R. Marlow, Sat Oct 26, 9:15 p.m. to Dayton. Unpunched. In Jace's pocket.", "EN-49"),
    ("game:evidence/ev_richard_motel/0", "Answering machine, 5:40 PM: Richard at the Lakeview, room 14, most of a bottle down.", "Answering machine, 5:40 p.m.: Richard at the Lakeview, room 14, most of a bottle down.", "EN-51"),
    ("game:evidence/ev_pete_call/0", "Answering machine, Sun 10:15 AM: Pete Lund, 'whenever you're ready to talk.'", "Answering machine, Sun 10:15 a.m.: Pete Lund, 'whenever you're ready to talk.'", "EN-52"),
    ("game:evidence/ev_same_source/0", "Both of Pete Lund's articles cite 'a close family friend'.", "Both of Pete Lund's articles cite 'a close family friend.'", "EN-53"),
    ("game:evidence/ev_dawn_vs_2340/0", "Helen told the paper 'dawn'. The sheriff's log has her call at 23:40.", "Helen told the paper 'dawn.' The sheriff's log has her call at 23:40.", "EN-54"),
    ("game:evidence/ev_okafor/0", "Dana's tape 2 (Apr '97): Mrs. Okafor, Helen left the potluck at 9:30.", "Dana's tape 2 (Apr '97): Mrs. Okafor says Helen left the potluck at 9:30.", "EN-55"),
    ("game:rooms/hall/hotspots/0/do/0/then/8/say/en", "Sixteen forty-eight:", "Four forty-eight:", "EN-6"),
    ("game:rooms/hall/hotspots/0/do/0/then/8/say/ko", "5시 55분, 9시 15분 버스에 R. 말로의 좌석 하나. 전화 요금 청구서로 돌아간다. 16시 48분:", "오후 5시 55분, 밤 9시 15분 버스에 R. 말로의 좌석 하나. 전화 요금 청구서로 돌아간다. 오후 4시 48분,", "KO-2"),
    ("game:bills/d_phone_bill/side/do/1/say/en", "Sixteen forty-eight. Two minutes, to a bus line. Two hours before anything happened.", "Four forty-eight. Two minutes, to a bus line. Two hours before anything happened.", "EN-12"),
    ("game:bills/d_phone_bill/side/do/1/say/ko", "16시 48분. 버스 회사에 2분. 무슨 일이 일어나기 2시간 전이다.", "오후 4시 48분. 버스 회사에 2분. 무슨 일이 일어나기 2시간 전이다.", "EN-12"),
    ("game:rooms/kitchen/hotspots/4/do/1/say/ko", "캐롤은 자매의 이모다. '버스 일로 캐롤에게 전화.' 그걸 빵, 우표와 나란히, 장 볼 목록처럼 적어 두었다.", "캐럴은 자매의 이모다. '캐럴에게 버스 건으로 전화.' 그걸 빵과 우표 사이에, 장 볼 목록처럼 적어 두었다.", "KO-7"),
    ("game:rooms/rose/hotspots/0/do/0/say/ko", "월요일. 월요일", "월요일. 잊지 마. 월요일", "EN-7"),
    ("game:puzzles/p6/links/0/ko", "클리닉은 1990년 6월 30일에 폐업했다. 진료일은 1991년 10월 9일. 문을 닫고 16개월 뒤다.", "클리닉은 1990년 6월 30일에 폐업했다. 진료일은 1991년 10월 9일. 문을 닫고 15개월 뒤다.", "EN-15"),
    ("game:puzzles/p6/solve/0/say/ko", "16개월 전에 문을", "15개월 전에 문을", "EN-16"),
    ("game:puzzles/p6/solve/4/say/ko", "없다. 원본이 없었으니까.", "없고, 원본은 애초에 없었다.", "EN-17"),
    ("game:rooms/lily/hotspots/1/do/0/then/4/say/ko", "어머니가 선착장에", "엄마가 선착장에", "EN-26"),
    ("game:rooms/lily/hotspots/2/do/0/say/en", "A lamp, a glass ring on the wood, a library book two hundred and ninety-eight months overdue.", "A lamp, a glass ring on the wood, a library book ninety-seven months overdue.", "EN-24/R-42"),
    ("game:rooms/lily/hotspots/2/do/0/say/ko", "스탠드, 나무에 남은 컵 자국, 298개월 연체된 도서관 책.", "스탠드, 나무에 남은 컵 자국, 97개월 연체된 도서관 책.", "KO-29/R-42"),
    ("game:sequences/ch4_start/5/say/en", "Grey light, the kind that doesn't come from anywhere. I slept two hours in the living room", "Gray light, the kind that doesn't come from anywhere. I slept two hours at Richard's desk", "EN-23/ST-15"),
    ("game:sequences/ch4_start/5/say/ko", "토요일 오후. 어디서 오는지 모를 잿빛. 거실에서 코트를 입은 채 2시간 잤다.", "토요일 오후. 어디서 오는지 모를 잿빛. 리처드의 책상에 엎드려 코트를 입은 채 2시간 잤다.", "ST-15"),
    ("slice01:docs/2/blocks/0/text", "22:05 — Noise complaint, Route 9. Unfounded.", "22:05 — Noise complaint, County Road 9. Unfounded.", "EN-2/R-35"),
    ("slice01:docs/2/blocks/0/text_ko", "22:05: 소음 신고, 9번 도로. 사실무근.", "22:05: 소음 신고, 카운티 로드 9번. 사실무근.", "EN-2/R-35"),
    ("game:puzzles/p6/fields/d_forged:findings/0", "Findings: positive. 8 weeks.", "Findings: positive. Pregnant, 8 weeks.", "EN-19"),
    ("game:tapes/r3/sections/1/1/ko", "오늘 밤에 내가 알아서 할게요.", "그 일은 오늘 밤에 내가 알아서 할게요.", "P10/꿈 통일"),
    ("game:tapes/r3_ghost/lines/3/ko", "엄마가 문 너머로 말했어. '내가 알아서 할게요.' 그리고 나를 호수로 보냈어.", "엄마가 문 너머로 말했어. '그 일은 내가 알아서 할게요.' 그리고 나를 호수로 보냈어.", "P10/꿈 통일"),
    ("game:evidence/ev_take_care/1", "R3: 10월 26일 헬렌의 통화: \"오늘 밤에 내가 알아서 할게요.\"", "R3: 10월 26일 헬렌의 통화: \"그 일은 오늘 밤에 내가 알아서 할게요.\"", "P10/꿈 통일"),
    ("game:evidence/ev_take_care_resolved/1", "'오늘 밤에 알아서 할게요'는 9:15 버스를 뜻했다. 로즈는 협박으로 들었다. 그건 승차권이었다.", "'그 일은 오늘 밤에 내가 알아서 할게요'의 '그 일'은 9:15 버스였다. 로즈는 협박으로 들었다. 그건 승차권이었다.", "KO-80/P10 통일"),
    ("game:links/p10/title_ko", "P10 · C2: \"헬렌이 로즈를 호수로 보냈다.\" '알아서 할게요'는 무슨 뜻이었나?", "P10 · C2: \"헬렌이 로즈를 호수로 보냈다.\" '그 일'은 무엇이었나?", "P10/꿈 통일"),
    ("game:links/p10/intro/0/say/ko", "'오늘 밤에 내가", "'그 일은 오늘 밤에 내가", "P10/꿈 통일"),
    ("game:links/p10/slots/0/prompt_ko", "C2 · '오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 출처 셋.", "C2 · '그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 출처 셋.", "P10/꿈 통일"),
    ("game:links/p10/slots/0/solved/1/say/ko", "'오늘 밤에 알아서 할게요. 아침이면 그 애는 가고 없을", "'그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을", "KO-43/P10 통일"),
    ("game:links/p10/wrong/say/ko", "그것으로는 '알아서 할게요'가 무슨 뜻이었는지 설명되지 않는다.", "그것으로는 '그 일'이 무엇이었는지 설명되지 않는다.", "P10/꿈 통일"),
    ("game:tapes/r3/sections/0/1/en", "Dad left an hour and a half ago. Mom is on the kitchen phone. I'm holding this up to the door.", "Dad left hours ago. Mom is on the kitchen phone. I'm holding this up to the door.", "ST-4"),
    ("game:tapes/r3/sections/0/1/ko", "아빠는 1시간 반 전에 나갔어. 엄마는 부엌 전화로 통화 중이야. 이걸 문에 대고 있는 중이야.", "아빠는 몇 시간 전에 나갔어. 엄마는 부엌 전화로 통화 중이야. 이걸 문에 대고 있어.", "ST-4/KO-18"),
    ("game:rooms/boathouse/hotspots/0/do/1/say/en", "car keys,", "door keys,", "ST-7"),
    ("game:rooms/boathouse/hotspots/0/do/1/say/ko", "젊은 남자의 재킷. 왼쪽 주머니: 열쇠고리. 작은 황동 열쇠, 자동차 열쇠 둘, 병따개. 오른쪽 주머니: 접힌 종이 한 장.", "젊은 남자의 재킷. 왼쪽 주머니: 열쇠고리. 작은 황동 열쇠, 문 열쇠 둘, 병따개. 오른쪽 주머니: 접힌 종이 한 장.", "ST-7"),
    ("game:evidence/ev_keys/0", "Jace's key ring: a small brass drawer key, two car keys, a bottle opener.", "Jace's key ring: a small brass drawer key, two door keys, a bottle opener.", "ST-7"),
    ("game:evidence/ev_keys/1", "제이스의 열쇠고리: 작은 황동 서랍 열쇠, 자동차 열쇠 둘, 병따개.", "제이스의 열쇠고리: 작은 황동 서랍 열쇠, 문 열쇠 둘, 병따개.", "ST-7"),
    ("game:rooms/study/hotspots/3/do/1/then/6/say/en", "The drawer she locked opens with a key from the jacket her son left behind.", "She locked the drawer and put the only key on her son's ring, where Richard would never look. He left it in a jacket on a hook.", "ST-8"),
    ("game:rooms/study/hotspots/3/do/1/then/6/say/ko", "헬렌이 잠가 둔 서랍이, 그 아들이 두고 간 재킷 속 열쇠로 열린다. 8년 동안 아무도 이 둘을 맞춰 보지 않았다. 맞춰 보고 싶은 사람이 없었으니까.", "헬렌은 서랍을 잠그고 하나뿐인 열쇠를 리처드가 절대 들여다보지 않을 아들의 열쇠고리에 달아 두었다. 아들은 그 열쇠를 갈고리에 걸린 재킷에 두고 떠났다. 8년 동안 아무도 이 둘을 맞춰 보지 않았다. 맞춰 보고 싶은 사람이 없었으니까.", "ST-8"),
    ("game:evidence/ev_lawyer/0", "Whitcomb & Pryor for Helen Hale, Nov 18 1996: 'Mrs. Hale has suffered enough.'", "Whitcomb & Pryor for Helen Hale, Oct 18, 1996: 'Mrs. Hale has suffered enough.'", "ST-9/EN-47"),
    ("game:evidence/ev_lawyer/1", "휘트컴 앤드 프라이어 (헬렌 헤일 대리), 1996년 11월 18일: '헤일 부인은 이미 충분히 고통받았습니다.'", "휘트컴 앤드 프라이어 (헬렌 헤일 대리), 1996년 10월 18일: '헤일 부인은 이미 충분히 고통받았습니다.'", "ST-9"),
    ("game:papers/d_lawyer_letter/ko", "1996년 11월", "1996년 10월", "ST-9"),
    ("game:rooms/lily/hotspots/0/do/0/then/7/claim/1", "Jace drove Rose to the boathouse, not the depot. (A drawing. Needs more.)", "Jace's car was at the boathouse that night, and two people were on the dock. (A drawing. Needs more.)", "ST-10"),
    ("game:rooms/lily/hotspots/0/do/0/then/7/claim/2", "제이스는 로즈를 터미널이 아니라 보트하우스로 데려갔다. (그림 한 장. 더 필요.)", "그날 밤 제이스의 차가 보트하우스에 있었고, 선착장에는 두 사람이 있었다. (그림 한 장. 더 필요.)", "ST-10"),
    ("game:rooms/boathouse/hotspots/2/do/0/then/9/say/en", "on Nine, in a ditch, with his bicycle folded under him. A mother who came down in her coat, took the keys, and said", "out on Nine in the dark. A mother who came down in her coat, took the keys, and told him:", "ST-11/EN-25"),
    ("game:rooms/boathouse/hotspots/2/do/0/then/9/say/ko", "어딘가의 도랑에, 구겨진 자전거를 깔고 누워", "어딘가, 어둠 속에", "ST-11"),
    ("game:sequences/ch3_know/3/question/1", "hid the recorder.", "wrote 'hide it.'", "ST-16"),
    ("game:sequences/ch3_know/3/question/2", "로즈는 10월 18일에 동그라미, 23일에 별표를 했다. 25일에는 녹음기를 숨겼다. 18일에 무슨 일이 있었나?", "로즈는 10월 18일에 동그라미, 23일에 별표를 했다. 25일에는 '숨겨 두기'라고 적었다. 18일에 무슨 일이 있었나?", "ST-16"),
    ("game:interview/evidence/5/lines/9/say/en", "Yes.", "Yes. She told me on the Wednesday. She gave me till Monday to go to the sheriff myself.", "ST-17"),
    ("game:interview/evidence/5/lines/9/say/ko", "그래요.", "그래요. 그 수요일에 저한테 말했어요. 월요일까지 제 발로 보안관한테 가라고 시간을 줬죠.", "ST-17"),
    ("game:rooms/study/hotspots/3/do/1/then/15/say/en", "Dana had a sheriff's report she never aired. It's in the", "If Dana had the sheriff's report on Walter Kemp, it's in her", "ST-18"),
    ("game:rooms/study/hotspots/3/do/1/then/15/say/ko", "다나에게는 방송하지 않은 보안관 보고서가 있었다. 상자 안, 내가 들어 올리지 않은 칸 밑에.", "다나가 월터 켐프 사건의 보안관 보고서를 갖고 있었다면, 상자 안, 내가 들어 올리지 않은 칸 밑에 있을 거다.", "ST-18"),
    ("game:sequences/dusk/20/say/en", "You've plugged that in.", "You've plugged that in. I've paid for that line for eight years. And for the lamp in the study. Beth doesn't know.", "ST-19"),
    ("game:sequences/dusk/20/say/ko", "저걸 연결해 놓으셨군요.", "저걸 연결해 놓으셨군요. 8년 동안 그 전화 요금도, 서재 불을 켜 두는 전기 요금도 제가 냈어요. 베스는 몰라요.", "ST-19"),
    ("game:bills/d_phone_bill/rows/0/m", "0:03", "3", "R-20 (분 단위)"),
    ("game:bills/d_phone_bill/rows/1/m", "14:20", "14", "R-20 (분 단위)"),
    ("game:bills/d_phone_bill/rows/2/m", "0:02", "2", "R-20 (분 단위)"),
    ("game:bills/d_phone_bill/rows/3/m", "0:06", "6", "R-20 (분 단위)"),
    ("game:bills/d_phone_bill/rows/4/m", "0:04", "4", "R-20 (분 단위)"),
    ("game:bills/d_phone_bill/rows/1/d", "10/12", "10/25", "ST-22"),
    ("game:bills/d_phone_bill/rows/1/t", "10:05", "21:05", "ST-22"),
    ("game:calls/pete/options/1/do/2/say/en", "ninety-one.", "ninety-one. 'She never cried' was hers. She said it like a medal; I printed it like a charge.", "ST-23"),
    ("game:calls/pete/options/1/do/2/say/ko", "91년에도. 자기", "91년에도. '한 번도 울지 않았다'는 말도 그 사람이 한 거요. 그 사람은 훈장처럼 말했고, 나는 그걸 혐의처럼 실었지. 자기", "ST-23"),
    ("game:rooms/boathouse/hotspots/4/do/0/say/en", "An extension. The line is dead,", "A wall phone on its own line. Dead now,", "ST-24/R-22"),
    ("game:rooms/boathouse/hotspots/4/do/0/say/ko", "구내 전화다. 회선은 끊겨 있지만, 코드가 두 군데 닳아 있다. 세게, 그리고 자주 잡아당긴 것처럼.", "따로 회선을 둔 벽걸이 전화다. 지금은 끊겨 있지만, 코드가 두 군데 닳아 있다. 세게, 그리고 자주 잡아당긴 것처럼.", "ST-24/R-22"),
    ("game:bills/d_phone_bill/side/do/0/question/1", "Why did Helen call a bus line two hours before Rose was supposed to be 'in trouble'?", "Why did Helen call a bus line at 4:48, more than two hours before Rose's tape?", "ST-25"),
    ("game:bills/d_phone_bill/side/do/0/question/2", "로즈가 '곤경에 빠졌다'는 시각보다 2시간 일찍, 헬렌은 왜 버스 회사에 전화를 걸었을까?", "로즈의 테이프보다 두 시간도 더 전인 4시 48분에, 헬렌은 왜 버스 회사에 전화를 걸었을까?", "ST-25"),
    ("game:rooms/dock/hotspots/2/do/0/then/0/say/en", "Moonrise, ten fifty. She stood here until the moon was high enough to light her face.", "Moonrise, five past eight. By the time Helen got here it was over the trees and on her face. She stood in it for two hours.", "R-2/EN-28"),
    ("game:rooms/dock/hotspots/2/do/0/then/0/say/ko", "월출은 10시 50분. 헬렌은 달이 떠올라 자기 얼굴을 비출 때까지 여기 서 있었다.", "월출은 8시 5분. 헬렌이 왔을 땐 달이 이미 나무 위에서 그녀의 얼굴을 비추고 있었다. 헬렌은 그 달빛 속에 2시간을 서 있었다.", "R-2"),
    ("game:evidence/ev_almanac/0", "Almanac, Sat Oct 26: moonrise 10:50 PM.", "Almanac, Sat Oct 26: moonrise 8:05 p.m.", "R-2/EN-50"),
    ("game:evidence/ev_almanac/1", "연감, 10월 26일 토: 월출 오후 10:50.", "연감, 10월 26일 토: 월출 오후 8:05.", "R-2"),
    ("game:timelines/p8/solved/1/say/en", "says that couldn't happen before ten-fifty.", "has it up from five past eight, so it was there when Helen came down.", "R-2"),
    ("game:timelines/p8/solved/1/say/ko", "그건 10시 50분 전엔 불가능하다.", "달은 8시 5분부터 떠 있었으니, 헬렌이 내려왔을 땐 이미 거기 있었다.", "R-2"),
    ("game:interview/evidence/3/lines/10/say/en", "I took one of my pills. Then I stood there till the moon came up, and after.", "I took one of my pills. Then I stood there while the moon climbed over the trees, and after.", "R-2"),
    ("game:interview/evidence/3/lines/10/say/ko", "약을 하나 먹었어요. 그리고 달이 뜰 때까지, 뜬 뒤에도, 거기 서 있었죠.", "약을 하나 먹었어요. 그리고 달이 나무 위로 올라오는 동안, 그 뒤에도, 거기 서 있었죠.", "R-2"),
    ("game:papers/d_almanac/ko", "(농부의 연감, 북부 호수판)\n\n토 26일: 일몰 오후 5:52. 월출 오후 10:50. 그믐으로 가는 달.\n일 27일: 일몰 5:51. 월출 오후 11:41.", "(호수 지방 연감, 북부판)\n\n토 26일: 일몰 오후 6:01. 월출 오후 8:05. 그믐으로 가는 달.\n일 27일: 일몰 오후 4:59 (오전 2시 서머타임 해제). 월출 오후 8:12.", "R-3/KO-41"),
    ("game:tapes/dana2/lines/6/en", "does that.", "does that, sooner or later. And no autopsy on either girl. The coroner signed it accidental drowning on the Sunday.", "R-8"),
    ("game:tapes/dana2/lines/6/ko", "물에 들어가면 시계는 그 시각에 멈춘다.", "물이 들어가면 시계는 언젠가 멈춘다. 그리고 두 아이 모두 부검은 없었다. 검시관은 일요일에 사고성 익사로 서명했다.", "R-8"),
    ("game:interview/evidence/3/lines/7/say/en", "reeds. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over", "reeds, in water to my knees. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over,", "R-11/EN-37"),
    ("game:interview/evidence/3/lines/7/say/ko", "이미 갈대 사이에", "이미 무릎까지 오는 물속 갈대 사이에", "R-11"),
    ("game:puzzles/p7/defects/e/0", "Worn e: the loop is filled in.", "Clogged e: the loop is filled in.", "R-12"),
    ("game:puzzles/p7/defects/e/1", "닳은 e: 고리가 메워져 있다.", "막힌 e: 고리가 메워져 있다.", "R-12"),
    ("game:puzzles/p6/links/1/en", "One of these was traced.", "No pen skips twice in the same place. This one was copied off the other.", "R-13"),
    ("game:puzzles/p6/links/1/short_en", "A signature traced, ink skip and all", "A signature copied, ink skip and all", "R-13"),
    ("game:evidence/ev_forgery/0", "K1: the clinic record is forged (dead clinic, traced signature, pasted letterhead)", "K1: the clinic record is forged (dead clinic, copied signature, pasted letterhead)", "R-13"),
    ("game:puzzles/p7/solve/4/say/en", "traced signature.", "lifted signature.", "R-13"),
    ("game:rooms/study/hotspots/1/do/0/then/1/say/en", "1989 letter", "1987 letter", "R-17"),
    ("game:rooms/study/hotspots/1/do/0/then/1/say/ko", "로즈(ROSE) 폴더. 1989년 편지와 신문 스크랩을 다시 넣어 두었다. 리처드는 서류를 이렇게 가지런히 챙기면서도, 그 내용을 의심해 본 적은 없었다.", "로즈(ROSE) 폴더. 1987년 편지와 신문 스크랩을 다시 넣어 두었다. 리처드는 서류를 이렇게 가지런히 챙기면서도, 그 내용을 의심해 본 적은 없었다.", "R-17"),
    ("game:rooms/study/hotspots/1/do/1/then/2/say/en", "1989. The", "1987. The", "R-17"),
    ("game:rooms/study/hotspots/1/do/1/then/2/say/ko", "편지는 1989년 리지웨이 여성 클리닉에서 온 것이다. 맨 아래 서명은 파란 잉크다.", "편지는 1987년 리지웨이 여성 클리닉에서 온 것이다. 맨 아래 서명은 파란 잉크다.", "R-17"),
    ("game:board/cards/ev_genuine/en", "1989: the real letter", "1987: the real letter", "R-17"),
    ("game:board/cards/ev_genuine/ko", "1989: 진짜 편지", "1987: 진짜 편지", "R-17"),
    ("game:puzzles/p6/docs/1/en", "Clinic letter, 1989 (cabinet)", "Clinic letter, 1987 (cabinet)", "R-17"),
    ("game:puzzles/p6/docs/1/ko", "클리닉 편지, 1989 (캐비닛)", "클리닉 편지, 1987 (캐비닛)", "R-17"),
    ("game:puzzles/p6/fields/d_genuine:date/0", "March 14, 1989", "March 14, 1987", "R-17"),
    ("game:puzzles/p6/fields/d_genuine:date/1", "1989년 3월 14일", "1987년 3월 14일", "R-17"),
    ("game:evidence/ev_genuine/1", "클리닉 편지, 1989년 3월 14일: '특이 사항 없음', R. 앨든 파란 잉크 서명", "클리닉 편지, 1987년 3월 14일: '특이 사항 없음', R. 앨든 파란 잉크 서명", "R-17"),
    ("game:evidence/ev_genuine/0", "Clinic letter, Mar 14 1989: 'nothing to report', signed R. Alden in blue ink", "Clinic letter, Mar 14, 1987: 'nothing to report,' signed R. Alden in blue ink", "R-17/EN-46"),
    ("game:puzzles/p6/near/d_forged:visit_date|d_genuine:date/0", "Two years apart. That alone proves nothing.", "Four years apart. That alone proves nothing.", "R-17"),
    ("game:puzzles/p6/near/d_forged:visit_date|d_genuine:date/1", "두 해 차이. 그것만으론 아무것도 증명하지 못한다.", "4년 차이. 그것만으론 아무것도 증명하지 못한다.", "R-17/KO-27"),
    ("game:tapes/machine/lines/0/en", "Saturday. October twenty-six. Five forty p.m.", "Saturday. Five forty p.m.", "R-23"),
    ("game:tapes/machine/lines/0/ko", "토요일. 10월 26일. 오후 5시 40분.", "토요일. 오후 5시 40분.", "R-23"),
    ("game:tapes/machine/lines/4/en", "Sunday. October twenty-seven. Ten fifteen a.m.", "Sunday. Ten fifteen a.m.", "R-23"),
    ("game:tapes/machine/lines/4/ko", "일요일. 10월 27일. 오전 10시 15분.", "일요일. 오전 10시 15분.", "R-23"),
    ("game:papers/d_bus_stub/ko", "$38.50 지불\n\n차장", "$96.00 지불\n\n운전사", "R-28/R-29"),
    ("slice01:docs/2/blocks/2/text", "23:58 — Unit dispatched.", "23:41 — Unit 3 and ambulance dispatched.", "R-34"),
    ("game:calls/pete/intro/1/say/en", "documentary about the Marlow sisters.", "radio documentary about the Marlow sisters, and I'm recording this call for broadcast.", "R-36"),
    ("game:calls/pete/intro/1/say/ko", "룬드 씨, 저는 말로 자매에 관한 다큐멘터리를 제작하고 있습니다. 몇 가지 여쭤봐도 될까요?", "룬드 씨, 말로 자매에 관한 라디오 다큐멘터리를 만들고 있습니다. 이 통화는 방송용으로 녹음되고 있습니다. 몇 가지 여쭤봐도 될까요?", "R-36"),
    ("game:puzzles/p7/hints/0/0", "Start with the most common letter in English.", "Start with a letter that appears many times on both sheets.", "N9"),
    ("game:puzzles/p7/hints/0/1", "영어에서 가장 흔한 글자부터.", "두 종이에 모두 여러 번 나오는 글자부터 봐.", "N9"),
    ("game:rooms/landing/hotspots/2/label_en", "Hall closet", "Linen closet", "N1"),
    ("game:rooms/landing/hotspots/2/label_ko", "복도 벽장", "2층 벽장", "N1"),
    ("game:objectives/obj_upstairs/hints/1/0", "The hatch needs something long. The hall closet might have it.", "The hatch needs something long. The linen closet on the landing might have it.", "N1"),
    ("game:objectives/obj_upstairs/hints/1/1", "해치에는 긴 물건이 필요해. 복도 벽장에 있을지도 몰라.", "해치에는 긴 물건이 필요해. 2층 계단참 벽장에 있을지도 몰라.", "N1"),
    ("game:bills/d_phone_bill/rows/4/ko", "보안관 사무소 (Sheriff's Dept.)", "보안관서 (Sheriff's Dept.)", "용어 통일 (보안관서)"),
]


# ------------------------------------------------------------------ structural fixes
# Steps are found by what they contain, never by index, so the pass can run twice.
def say(who, en, ko):
    return {"say": {"who": who, "en": en, "ko": ko}}

def _hot(g, room, hid):
    return next(h for h in g["rooms"][room]["hotspots"] if h.get("id") == hid)

def _swap(steps, old, new):
    """Replace the step equal to `old` with `new` (a list of steps); False if it isn't there."""
    if old in steps:
        i = steps.index(old); steps[i:i + 1] = new; return True
    return False

def _say_index(steps, en_start):
    for i, st in enumerate(steps):
        if isinstance(st, dict) and "say" in st and st["say"].get("en", "").startswith(en_start):
            return i
    return -1


def structural(g, s):
    log = []
    seqs, obj = g["sequences"], g["objectives"]

    # S1 Lily's Walkman: don't send me back to the lake once the boathouse is done; try the timeline (P8) now
    w = _hot(g, "lily", "walkman")["do"][0]["then"]
    if _swap(w, {"objective": "obj_lake"}, [{"if": "!p9_done", "then": [{"objective": "obj_lake"}]}, {"seq": "p8_check"}]):
        log.append("S1 워크맨: 보트하우스를 이미 다녀왔으면 목표를 되돌리지 않고, 바로 타임라인(P8) 조건을 확인")

    # S2 P8 check: honest opening line, C4 is disproved (not verified), and a nudge when one source is missing
    pc = seqs["p8_check"]; first = pc[0]["then"]
    op = first[0]["say"]
    if op["en"].startswith("Nine, nine-thirty"):
        op["en"] = "Okafor's half hour, Dana's drive, Lily's clock, the almanac, the log. Time to put them in order."
        op["ko"] = "오카포 부인의 '몇 시 반', 다나가 직접 달려 본 길, 릴리의 시계, 연감, 일지. 이제 순서대로 놓아 보자."
        log.append("S2 P8 시작 대사: 퍼즐을 풀기 전에 답(시각)을 말하지 않도록 교체")
    if _swap(first, {"verify": "C4"}, [{"refute": "C4"}]):
        log.append("S2 P8: 주장 C4를 '확인됨'이 아니라 '사실과 다름'으로 표시")
    if not any(st.get("if") == "okafor_heard&ev:ev_almanac&!walkman_heard&!k2_arrival" for st in pc):
        pc.append({"if": "okafor_heard&ev:ev_almanac&!walkman_heard&!k2_arrival", "then": [say("narr",
            "The church, the drive, the moon, the log. What I don't have is the dock itself. Lily might.",
            "교회, 운전 시간, 달, 일지. 정작 선착장의 시각이 없다. 릴리라면 알지도 모른다.")]})
        pc.append({"if": "walkman_heard&ev:ev_almanac&!okafor_heard&!k2_arrival", "then": [say("narr",
            "Lily's clock and the moon. I still don't know when Helen left the church. Dana kept talking to people after she stopped broadcasting.",
            "릴리의 시계와 달. 헬렌이 교회를 언제 떠났는지는 아직 모른다. 다나는 방송을 그만둔 뒤에도 사람들을 만나고 다녔다.")]})
        log.append("S2 P8: 단서 하나가 빠졌을 때 무엇이 없는지 알려 주는 대사 2개 추가")

    # S3 P10 check: C2 is disproved
    if _swap(seqs["p10_check"][0]["then"], {"verify": "C2"}, [{"refute": "C2"}]):
        log.append("S3 P10: 주장 C2를 '사실과 다름'으로 표시")

    # P8 timeline: real moonrise (8:05 p.m.), so the tape starts at 20:00
    tl = g["timelines"]["p8"]
    for c in tl["cards"]:
        if c["id"] == "moonrise" and c["lo"] != 20.05:
            c["lo"], c["hi"] = 20.05, 20.15; tl["t0"] = 20.0
            log.append("R-2 P8 타임라인: 월출 카드 22:50 → 20:05, 테이프 시작 20:30 → 20:00")

    # S4 P6 forgery: Korean translations of the three papers, fairer links and hints that skip what's found
    p6 = g["puzzles"]["p6"]
    if "translations" not in p6:
        p6["translations"] = {
            "d_forged": "리지웨이 여성 클리닉 (RIDGEWAY WOMEN'S CLINIC)\n밀 스트리트 214번지 · 리지웨이 · 전화 555-0148\n\n환자: 로즈 A. 말로    생년월일: 1970년 4월 2일\n진료일: 1991년 10월 9일\n검사: 혈청 hCG\n소견: 양성. 임신 8주.\n환자 상담 완료. 추후 진료 예약함.\n비고: 2주 뒤 재진.\n\n(서명) R. 앨든\n담당의: R. 앨든, M.D.\n(사본)",
            "d_genuine": "리지웨이 여성 클리닉 (RIDGEWAY WOMEN'S CLINIC)\n밀 스트리트 214번지, B호 · 리지웨이\n\n1987년 3월 14일\n\n말로 씨께\n\n로즈의 정기 검진을 마쳤습니다. 특이 사항은 없습니다. 다음 진료는 접수처에서 예약해 주십시오.\n\n안녕히 계십시오.\n(서명: R. 앨든, 파란 잉크)\nR. 앨든, M.D.",
            "d_clinic_closing": "카운티 쿠리어 (COUNTY COURIER) · 1990년 5월 29일 화요일 · 6면\n\n리지웨이 여성 클리닉, 6월 30일 폐업\n앨든 박사, 26년 만에 은퇴\n\n리지웨이. 26년 동안 카운티 주민을 진료해 온 루스 앨든 박사가 이번 주 은퇴를 발표했다. 밀 스트리트 214번지의 클리닉은 6월 30일 문을 닫는다.\n\n환자 기록은 카운티 보건소로 넘어간다고 앨든 박사는 밝혔다. \"이 동네 사람 절반은 제 손으로 받았어요. 나머지 절반은 제가 혼냈고요.\" 그녀가 쿠리어에 한 말이다."}
        log.append("S4 P6: 세 서류의 한국어 번역(번역 보기 버튼) 추가")
    near = p6["near"]
    if "d_forged:copy_border|d_genuine:address" not in near:
        near["d_forged:copy_border|d_genuine:address"] = ["Older stationery, from before they took Suite B. Still the clinic's own. Look at how it sits on the page.",
                                                         "B호로 옮기기 전의 옛 편지지다. 그래도 클리닉 것이 맞다. 종이 위에 어떻게 붙어 있는지 봐."]
        near.pop("d_forged:visit_date|d_clinic_closing:headline", None)
        a1 = next(l for l in p6["links"] if l["id"] == "A1")
        p6["links"] += [
            {"id": "A1", "a": "d_forged:visit_date", "b": "d_clinic_closing:headline",
             "en": "The Courier ran it on May 29, 1990: the clinic closes June 30. The visit is dated October 9, 1991. Fifteen months after the doors shut.",
             "ko": "쿠리어는 1990년 5월 29일 자에 실었다. 클리닉은 6월 30일에 문을 닫는다고. 진료일은 1991년 10월 9일. 문을 닫고 15개월 뒤다.",
             "short_en": a1["short_en"], "short_ko": a1["short_ko"]},
            {"id": "A1", "a": "d_forged:physician", "b": "d_clinic_closing:headline",
             "en": "Dr. Alden retired when the clinic closed in June 1990. Her name is typed on a visit fifteen months later.",
             "ko": "앨든 박사는 1990년 6월 클리닉이 문을 닫을 때 은퇴했다. 그런데 15개월 뒤의 진료 기록에 그녀의 이름이 타자돼 있다.",
             "short_en": a1["short_en"], "short_ko": a1["short_ko"]},
            {"id": "A1", "a": "d_forged:physician", "b": "d_clinic_closing:closing_date",
             "en": "Dr. Alden retired when the clinic closed in June 1990. Her name is typed on a visit fifteen months later.",
             "ko": "앨든 박사는 1990년 6월 클리닉이 문을 닫을 때 은퇴했다. 그런데 15개월 뒤의 진료 기록에 그녀의 이름이 타자돼 있다.",
             "short_en": a1["short_en"], "short_ko": a1["short_ko"]}]
        log.append("S4 P6: 같은 모순(폐업한 클리닉)을 다른 줄 조합으로 찾아도 인정, 레터헤드 근접 힌트 추가")
    if p6["inspect_wrong"] != [["Nothing odd about this by itself.", "이것만으로는 이상할 게 없다."]]:
        p6["inspect_wrong"] = [["Nothing odd about this by itself.", "이것만으로는 이상할 게 없다."]]
    if len(p6["hints"]) == 4:
        p6["hints"] = [
            ["Compare the forged record with what the clinic really sent, and with the newspaper.", "위조된 기록을 클리닉이 실제로 보낸 편지, 그리고 신문과 비교해 봐."],
            ["Check the dates against the closing notice.", "날짜를 폐업 공지와 대조해 봐.", "A1"],
            ["Two signatures. Are they alike in a way real ones aren't?", "서명이 두 개야. 진짜 서명에는 없는 방식으로 닮지 않았어?", "A2"],
            ["Look at the edges of the copy, not just the words. Select one thing and INSPECT it.", "글자만 보지 말고 사본의 가장자리를 봐. 하나만 골라 조사해.", "A3"],
            ["LINK 'Date of visit' with '...will close its doors on June 30.'", "'진료일'과 '...6월 30일 문을 닫는다.'를 연결해.", "A1"],
            ["LINK the two signatures.", "두 서명을 연결해.", "A2"],
            ["Select the letterhead on the copy and INSPECT it.", "사본의 레터헤드를 골라 조사해.", "A3"]]
        log.append("S4 P6: 힌트 3단계(방향 → 구체 → 정답), 이미 찾은 이상 징후의 힌트는 건너뜀")

    # S5 the dream: three hint tiers per station, a way to let a station go, and the Korean splice
    d = g["dream"]; st = d["stations"]
    d["hint"] = {"en": "HINT · LISTEN AGAIN", "ko": "힌트 · 다시 듣기"}
    d["let_go"] = {"en": "LET IT GO", "ko": "흘려보내기"}
    def tiers(k, t2, t3):
        if "hints" in st[k]: return False
        st[k]["hints"] = [st[k].pop("hint"), t2, t3]; return True
    rv = st["reverse"]
    if rv["phrase"] != "LOOK IN THE BOATHOUSE":
        rv["phrase"] = "LOOK IN THE BOATHOUSE"
        rv["solved"][0]["say"]["en"] = "Look in the boathouse."; rv["solved"][0]["say"]["ko"] = "보트하우스 안을 봐."
        s1 = rv["solved"][1]["say"]
        s1["en"] = s1["en"].replace("Under the boathouse.", "In the boathouse.")
        s1["ko"] = s1["ko"].replace("보트하우스 밑을 보라고.", "보트하우스 안을 보라고.")
        log.append("S5 꿈/되감기: '보트하우스 밑' → '보트하우스 안' (테이프는 안의 낚시 도구함에 있다)")
    if tiers("reverse",
             say("narr", "Fast rewinding only scrambles it. The words come clear at plain REWIND, and only close to 01:42.",
                 "빨리 되감으면 글자가 뭉개질 뿐이다. 그냥 '되감기'에서만, 그것도 1분 42초 가까이에서만 글자가 또렷해진다."),
             [say("narr", "REWIND ×2 until the counter reads about 01:50. Then switch to plain REWIND and let it run back through 01:42. If I overshoot, PLAY forward a few seconds and try again.",
                  "카운터가 1분 50초쯤 될 때까지 '되감기 ×2'. 그다음 그냥 '되감기'로 바꿔서 1분 42초를 거꾸로 지나가게 둔다. 지나쳤으면 '재생'으로 몇 초 앞으로 갔다가 다시 해 본다.")]):
        log.append("S5 꿈/되감기: 힌트 3단계")
    sp = st["splice"]
    if "words_ko" not in sp:
        sp["words_ko"] = [["그 일은", 15], ["오늘 밤에", 20], ["내가", 12], ["알아서", 16], ["할게요", 18], ["그 애는", 21], ["그 애를", 19]]
        sp["target_ko"] = ["그 일은", "오늘 밤에", "내가", "알아서", "할게요"]
        sp["order"] = [6, 2, 0, 5, 7, 3, 1, 4]; sp["order_ko"] = [5, 3, 0, 6, 4, 1, 2]
        sp["decoys"] = ["HER"]; sp["decoys_ko"] = ["그 애는", "그 애를"]
        sp["open"][0]["say"]["ko"] = "잘린 리본처럼 테이프 조각들이 떠 있다. 조각마다 헬렌의 말이 한 토막씩 담겨 있다. 릴에는 딱 한 문장 길이의 빈칸이 있다."
        sp["her"]["say"]["ko"] = "'그 애'는 맞지 않는다. 헬렌이 실제로 한 어떤 말보다 숨 한 번만큼 길다."
        sp["hint"]["say"]["ko"] = "헬렌이 말한 순서대로 조각을 이어 빈칸을 정확히 채워야 한다. 꿈은 자꾸 '그 애'라는 조각을 내민다. 믿기 전에 길이부터 재 보자."
        sp["solved"][0]["say"]["ko"] = "그 일은 오늘 밤에 내가 알아서 할게요."
        sp["solved"][1]["say"]["ko"] = "'그 애'가 아니라 '그 일'이었다. 테이프는 내가 듣고 싶은 말을 해 주지 않는다."
        log.append("S5 꿈/잇기: 한국어판은 영어 단어 대신 한국어 조각(그 일은/오늘 밤에/내가/알아서/할게요, 미끼 '그 애는/그 애를')")
    if tiers("splice",
             say("narr", "Every strip has its own length, and the gap is exactly one sentence long. If the sentence won't fit, one of the strips isn't hers.",
                 "조각마다 길이가 다르고, 빈칸은 딱 한 문장 길이다. 문장이 들어가지 않는다면 그중 한 조각은 헬렌의 말이 아니다."),
             [say("narr", "Leave HER and SHE in the water. I'LL, TAKE, CARE, OF, IT, TONIGHT, in that order.",
                  "'그 애는'과 '그 애를'은 물에 그대로 둔다. '그 일은', '오늘 밤에', '내가', '알아서', '할게요' 순서로.")]):
        log.append("S5 꿈/잇기: 힌트 3단계")
    if tiers("breath",
             say("narr", "The hands crawl in the last hour, so I can let go in time. Short breaths. Watch the red mark at the edge of the dial.",
                 "마지막 한 시간은 바늘이 느려져서 제때 손을 뗄 수 있다. 숨은 짧게 끊어서. 시계 가장자리의 빨간 표시를 본다."),
             [say("narr", "Hold in short bursts and let go to breathe. Past 22:40 the hands slow down. Let go when the clock reads between 23:30 and 23:50.",
                  "짧게 눌렀다 떼며 숨을 쉰다. 22:40을 넘기면 바늘이 느려진다. 시계가 23:30에서 23:50 사이일 때 손을 뗀다.")]):
        log.append("S5 꿈/숨: 힌트 3단계")
    if tiers("threads",
             say("narr", "Untangled, it should look like something. A house: a peak on top, walls, a floor.",
                 "다 풀면 무언가의 모양이 된다. 집이다. 꼭대기에 지붕, 그 아래 벽과 바닥."),
             [say("narr", "The pin with only two threads is the roof peak: put it at the top. The two pins it's tied to go under it, left and right.",
                  "실이 두 가닥뿐인 핀이 지붕 꼭대기다. 맨 위에 둔다. 그 핀과 이어진 두 핀은 그 아래 왼쪽과 오른쪽에."),
              say("narr", "The two pins with three threads go at the bottom, each under the pin it's tied to. The last pin goes in the middle.",
                  "실이 세 가닥인 두 핀은 맨 아래에, 각각 자기와 이어진 핀 밑에. 남은 핀 하나는 한가운데에.")]):
        log.append("S5 꿈/실: 힌트 3단계")
    wn = st["windows"]
    if wn["open"][0]["say"]["en"].endswith("its neighbours change with it."):
        wn["open"][0]["say"]["en"] = "The house on the far shore, upside down in the lake. Only Lily's window should be lit. Touch a window in the water and its neighbors change with it."
        wn["open"][0]["say"]["ko"] = "건너편 기슭의 집이 호수에 거꾸로 비친다. 불이 켜져 있어야 할 창은 릴리의 창 하나뿐. 물속의 창을 건드리면 그 창과 이웃한 창들이 함께 바뀐다."
    if tiers("windows",
             say("narr", "In the water, Lily's window is the bottom right one. Each touch flips that window and the ones directly above, below and beside it.",
                 "물속에서 릴리의 창은 오른쪽 아래다. 창을 건드리면 그 창과 바로 위·아래·옆 창이 함께 켜지고 꺼진다."),
             [say("narr", "In the water: the middle window, the bottom-left window, and the middle window of the row nearest the shore. Once each, from the start.",
                  "물속에서 가운데 창, 왼쪽 아래 창, 기슭에 가장 가까운 줄의 가운데 창을 처음부터 한 번씩 건드린다."),
              say("narr", "Going back to the water puts the windows back the way they were.",
                  "물 위로 돌아갔다 오면 창들이 처음 상태로 돌아간다.")]):
        log.append("S5 꿈/창문: 목표(릴리의 창)를 시작 대사에서 밝히고 힌트 3단계")

    # S6 P13 broadcast: hints that teach the rule instead of restating the legend; R-37 the legal risk of Rose's tapes
    bc = g["broadcast"]
    if bc["hint"][0]["say"]["en"].startswith("Four things have been verified"):
        bc["hint"] = [
            say("look", "A ✓ means someone can check it. It doesn't mean it belongs on the reel. What does the reel have to prove?",
                "✓는 확인할 수 있다는 뜻이지, 릴에 꼭 들어가야 한다는 뜻은 아니야. 이 방송이 증명해야 하는 건 뭐지?"),
            say("look", "Four things: the record was forged, Helen waited two hours, there was a car on Nine, and Rose was meant to be on a bus. Leave out what nobody can check.",
                "네 가지야: 기록은 위조됐고, 헬렌은 두 시간을 기다렸고, 9번 도로에 차가 있었고, 로즈는 버스를 타기로 돼 있었어. 아무도 확인할 수 없는 건 빼."),
            say("look", "Air S1, S2 and S5, plus S3 or S4. Leave S7 off. The rest is up to you.",
                "S1, S2, S5를 넣고, S3이나 S4 중 하나를 더해. S7은 빼. 나머지는 마음대로.")]
        log.append("S6 P13 방송 편집: 힌트 3단계")
    if _say_index(bc["intro"], "The station's lawyer") < 0:
        bc["intro"].insert(1, say("narr",
            "The station's lawyer flagged the boathouse tape. Rose recorded people who didn't know, and this fall a federal appeals court said that passing on an illegally taped conversation can get you sued. If it goes on the reel, I say on air how it was made.",
            "방송국 변호사가 보트하우스 테이프에 경고를 붙였다. 로즈는 자기가 녹음되는 줄 모르는 사람들을 녹음했다. 그리고 올가을 연방 항소법원은 불법으로 녹음된 대화를 넘겨주기만 해도 소송을 당할 수 있다고 판결했다. 릴에 올린다면, 어떻게 녹음된 건지 방송에서 밝힌다."))
        log.append("R-37 방송 편집 시작: 몰래 녹음된 테이프를 내보낼 때의 법적 위험 한 줄 추가")
    if "pre" not in bc["name"]:
        bc["name"]["pre"] = [say("narr",
            "Before I decide, I call the last number Beth had for Jace. A woman says he doesn't live there anymore. I leave my name.",
            "결정하기 전에, 베스가 갖고 있던 제이스의 마지막 번호로 전화를 건다. 어떤 여자가 그는 더 이상 거기 살지 않는다고 한다. 내 이름을 남긴다.")]
        log.append("R-38 이름 공개 선택 전: 제이스에게 반론 기회를 주려 연락하는 한 줄 추가")

    # S7 the tidy ending names what is actually missing from the reel
    et = seqs["end_tidy"]
    if et[0]["say"]["en"] == "The broadcast is clean. It lacks one thing.":
        et[0]["say"]["en"] = "The broadcast is clean. It isn't whole."; et[0]["say"]["ko"] = "방송은 깔끔하게 나간다. 하지만 온전하지는 않다."
        i = _say_index(et, "It's good."); et[i]["say"]["ko"] = "좋았소. 아주 좋았소."
        i = _say_index(et, "It's missing the road.")
        et[i:i + 1] = [
            {"if": "!aired_S1", "then": [say("pete", "It's missing the paper. Without the forgery, nobody believes the rest.", "서류가 빠졌더군. 위조 얘기가 없으면 나머지는 아무도 믿지 않소.")]},
            {"if": "!aired_S2", "then": [say("pete", "It's missing the night. Those two hours on the dock.", "그날 밤이 빠졌더군. 선착장에서의 그 두 시간 말이오.")]},
            {"if": "!aired_S3&!aired_S4", "then": [say("pete", "It's missing the road. Isn't it.", "도로가 빠졌더군. 그렇지 않소?")]},
            {"else": [say("pete", "It's missing the bus. Without the ticket she's only a monster, and that isn't the whole of it.", "버스가 빠졌더군. 그 표가 없으면 그 여자는 그냥 괴물이오. 그게 전부는 아니잖소.")]}]
        i = _say_index(et, "Helen's lawyer never wrote.")
        old = et[i]
        road = [say("narr", "Helen's lawyer never wrote. The sheriff's office took a copy of the tape and said it would be reviewed. Nobody ever told me what the review found.",
                    "헬렌의 변호사는 끝내 편지를 보내지 않았다. 보안관서는 테이프 사본을 가져가며 검토하겠다고 했다. 검토 결과를 알려 준 사람은 아무도 없었다.")]
        et[i:i + 1] = [{"if": "aired_S3", "then": road}, {"if": "aired_S4", "then": copy.deepcopy(road)}, {"else": [old]}]
        log.append("S7 깔끔한 엔딩: 피트가 실제로 빠진 세그먼트를 말하고, 도로 이야기가 나갔으면 '두 번째로 덮었다'고 하지 않음")

    # S8 the full ending: the epilogue lines were stuck in the naming chain and never played
    ef = seqs["end_full"]
    i = next((k for k, x in enumerate(ef) if x.get("if") == "aired_S6"), -1)
    if i >= 0 and not any(x.get("if") == "aired_S6&promised_helen" for x in ef):
        s6 = ef[i]["then"]
        j = next(k for k, x in enumerate(ef) if x.get("if") == "reply_obey")
        ef[i:j + 1] = [
            {"wait": 0.4},
            {"if": "aired_S6&promised_helen", "then": s6},
            {"if": "aired_S6", "then": [say("narr", "I didn't play it for Helen first. She heard herself on the radio like everyone else.",
                                              "방송 전에 헬렌에게 들려주지는 않았다. 그녀는 다른 사람들처럼 라디오로 자기 목소리를 들었다.")]},
            {"wait": 0.4},
            {"if": "reply_obey", "then": [say("narr", "I offered to put on whatever Helen told me to. She said that was what she'd done to Pete. I still think about the look she gave me.",
                                              "인터뷰 때 나는 헬렌이 시키는 대로 내보내겠다고 했다. 그녀는 그게 자기가 피트한테 했던 짓이라고 했다. 그때 그녀가 나를 보던 눈빛이 아직도 떠오른다.")]}]
        log.append("S8 전체 진실 엔딩: 헬렌 진술(S6)·인터뷰 대답 후일담이 이름 공개 분기에 막혀 재생되지 않던 버그 수정, 들려주겠다는 약속 여부 반영")

    # S9 the chapter-4 nightmare: Rose was found; she isn't 'missing'
    ce = seqs["ch4_end"]
    if {"flash": "missing_rose_glitch_{lang}", "hold": 2.6} in ce:
        ce.remove({"flash": "missing_rose_glitch_{lang}", "hold": 2.6})
        i = _say_index(ce, "She's still missing.")
        ce[i]["say"]["en"] = "Everybody talked about her. Nobody really listened to her."
        ce[i]["say"]["ko"] = "다들 언니 얘기만 했어. 아무도 언니 말을 들어 주지 않았어."
        log.append("S9 4장 악몽: 시신이 발견된 로즈를 '아직 실종'이라 하던 대사·실종 포스터 제거")

    # S10 P12 interview: hints, a note after the first misstep, and a way back from it
    iv = g["interview"]
    if "hints" not in iv:
        iv["hints"] = [
            say("look", "She decides how much to say. Let her see the recorder, and start with the paper, not the lake.",
                "얼마나 말할지는 그녀가 정해. 녹음기를 보이는 데 두고, 호수가 아니라 서류부터 시작해."),
            say("look", "The forged record first, then 'dawn' against 23:40, then the two hours. Each one opens her up a little.",
                "위조된 기록 먼저, 그다음 '새벽' 대 23:40, 그다음 두 시간. 하나씩 보여 줄 때마다 조금씩 마음을 연다."),
            say("look", "Keep the boathouse tape, the road and Lily's drawing until the meter shows three marks. Show them earlier and she closes up.",
                "보트하우스 테이프, 도로, 릴리의 그림은 마음을 연 정도가 세 칸이 될 때까지 아껴 둬. 그 전에 꺼내면 그녀는 마음을 닫아.")]
        iv["misstep_first"] = [say("narr", "Too soon. She'll remember that I pushed.", "너무 일렀다. 내가 밀어붙였다는 걸 그녀는 기억할 거다.")]
        next(t for t in iv["talk"] if t["id"] == "protect")["gain"] = 1
        log.append("S10 P12 인터뷰: 힌트 3단계, 첫 실수 뒤 경고, '무엇을 지키려 했는지' 질문으로 한 칸 회복 가능")

    # S11 objective hints where there were none (or a third tier that didn't say what to do)
    H = {
        "obj_lily": [["Lily's door is upstairs, on the landing: the one with the KNOCK sign.", "릴리의 방은 2층 계단참, '릴리: 노크할 것' 팻말이 붙은 문이야."],
                     ["Inside: the sketchbooks on the shelf, and the Walkman. Listen to it.", "안에 들어가면 선반의 스케치북, 그리고 워크맨. 들어 봐."]],
        "obj_lake": [["Outside the front door, take the path to the lake. The boathouse is off the dock.", "현관 밖에서 호수로 가는 길을 따라가. 보트하우스는 선착장 옆에 있어."],
                     ["In the boathouse: the jacket on the hook, the tackle box, and the almanac page pinned to the beam.", "보트하우스에서: 걸이에 걸린 재킷, 낚시 도구함, 그리고 서까래에 꽂힌 연감 한 장."]],
        "obj_ch4": [["The answering machine in the hall still has its tape.", "복도의 자동응답기에 아직 테이프가 들어 있어."],
                    ["Dana's box in the living room: a second cassette under the folders.", "거실에 있는 다나의 상자: 서류철 밑에 두 번째 카세트가 있어."],
                    ["The timeline comes together once I have Okafor's tape, Lily's Walkman and the almanac from the boathouse.", "오카포 부인의 테이프, 릴리의 워크맨, 보트하우스의 연감이 다 모이면 타임라인을 짤 수 있어."]],
        "obj_ch4_end": [["Nothing to do yet. Let it happen.", "지금은 할 일이 없어. 흘러가게 둬."]],
        "obj_wait": [["Nothing to do yet. Let it happen.", "지금은 할 일이 없어. 흘러가게 둬."]],
        "obj_drawer": [["Jace's key ring has a small brass key. Not for a door.", "제이스의 열쇠고리에 작은 황동 열쇠가 있어. 문 열쇠는 아니야."],
                       ["Click the brass key in the inventory, then click the locked drawer in the study.", "아래 소지품에서 황동 열쇠를 클릭해 들고, 서재의 잠긴 서랍을 클릭해."]],
        "obj_box2": [["Dana's box in the living room. Lift the tray of cassettes.", "거실에 있는 다나의 상자. 카세트 칸을 들어 올려 봐."]],
        "obj_edit": [["Dana's box and the deck, in the living room.", "거실에 있는 다나의 상자와 덱."]]}
    added = [k for k, v in H.items() if "hints" not in obj[k]]
    for k in added: obj[k]["hints"] = H[k]
    if added: log.append("S11 목표 힌트 추가: " + ", ".join(added))
    rh = obj["obj_restore"]["hints"]
    if rh[2][0].startswith("Go slow."):
        rh[2] = ["Set HISS a little right of center, until CLARITY is above the red line. Then only steer SPEED, in small moves, until the bar under the dial fills. Three sections.",
                 "히스를 가운데보다 조금 오른쪽에 둬. 선명도가 빨간 선을 넘을 때까지. 그다음엔 속도만 조금씩 움직여서 다이얼 아래 막대가 다 찰 때까지 바늘을 초록 구간에 붙잡아 둬. 구간은 셋이야."]
        log.append("S11 테이프 복원: 3단계 힌트를 구체적인 조작법으로")

    # S12 N1 the pry-hook: the closet doesn't hand out a second one after it's used, and the hint is in-world
    ch = _hot(g, "landing", "closet_hall")["do"]
    if ch[0].get("if") == "!item:pole":
        ch[0]["if"] = "!pole_taken"
        t = ch[0]["then"]; t.insert(t.index({"give": "pole"}) + 1, {"flag": "pole_taken"})
        log.append("S12 2층 벽장: 갈고리를 쓴 뒤 다시 주던 버그 수정")
    cl = _hot(g, "rose", "closet")["do"]
    for x in cl:
        if x.get("if") == "closet_open":
            for y in x["then"]:
                if "else" in y:
                    k = next((n for n, z in enumerate(y["else"]) if "hint" in z), -1)
                    if k >= 0:
                        y["else"][k] = say("narr", "Something long with a hook at the end would reach it.", "끝에 갈고리가 달린 긴 물건이면 닿겠다.")
                        log.append("S12 로즈 방 벽장: 화면에 안 나오던 힌트를 혼잣말로")

    # S13 N7 after Dana's tape: if I never found the click at 01:40, say it's still there to find
    ad = seqs["after_desk"]
    if not any(x.get("if") == "!ev:ev_click_water" for x in ad):
        ad.insert(1, {"if": "!ev:ev_click_water", "then": [say("narr", "Something around 01:40 still bothers me. I'll listen again another night.",
                                                               "01:40 근처의 뭔가가 아직 마음에 걸린다. 다른 날 밤에 다시 들어 봐야겠다.")]})
        log.append("S13 1장 끝: 01:40의 딸깍 소리를 놓쳤으면 다시 들어 보라는 한 줄")

    # R-34 the sheriff's log: dispatched at 23:41, on scene at 23:58
    bl = next(x for x in s["docs"] if x.get("id") == "d_blotter")["blocks"]
    if not any(b.get("text", "").startswith("23:58") for b in bl):
        bl.append({"text": "23:58 — Unit on scene.", "text_ko": "23:58: 현장 도착."})
        log.append("R-34 보안관 일지: 23:41 출동, 23:58 현장 도착 (신고 18분 뒤 출동 → 1분 뒤)")
    return log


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
        if new and new in cur and (old not in cur or old in new):
            skipped.append(path); continue
        if old == "" or cur.count(old) != 1:
            failed.append((path, f"old text found {cur.count(old) if old else 0} times")); continue
        parent[key] = cur.replace(old, new)
        done.append((path, cur, parent[key], note))
    if failed:
        for p, why in failed: print("FAIL", p, why)
        sys.exit(1)
    log = structural(docs["game"], docs["slice01"])
    for k, v in FILES.items():
        with open(os.path.join(ROOT, v), "w", encoding="utf-8") as f:
            json.dump(docs[k], f, ensure_ascii=False, indent=1)
    if done or log:
        with open(os.path.join(os.path.dirname(ROOT), "docs", "qa_pass_01_changes.md"), "w", encoding="utf-8") as f:
            f.write("# 점검 1차: 고친 문장 목록 (전 → 후)\n\n")
            f.write("근거 번호: KO-n 한국어 교정, EN-n 영어 교정, ST-n 스토리 점검, R-n 실제 사실 조사, N-n·S-n 퍼즐 점검. "
                    "자세한 이유는 docs/qa_pass_01.md.\n\n## 구조 수정\n\n")
            for line in log: f.write(f"- {line}\n")
            f.write("\n## 문장 수정\n\n")
            for path, before, after, note in done:
                f.write(f"- `{path}` · {note}\n  - 전: {before}\n  - 후: {after}\n\n")
    print(f"applied {len(done)}, already applied {len(skipped)}, structural {len(log)}")


if __name__ == "__main__":
    main()
