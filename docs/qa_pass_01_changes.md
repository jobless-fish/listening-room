# 점검 1차: 고친 문장 목록 (전 → 후)

근거 번호: KO-n 한국어 교정, EN-n 영어 교정, ST-n 스토리 점검, R-n 실제 사실 조사, N-n·S-n 퍼즐 점검. 자세한 이유는 docs/qa_pass_01.md.

## 구조 수정

- S1 워크맨: 보트하우스를 이미 다녀왔으면 목표를 되돌리지 않고, 바로 타임라인(P8) 조건을 확인
- S2 P8 시작 대사: 퍼즐을 풀기 전에 답(시각)을 말하지 않도록 교체
- S2 P8: 주장 C4를 '확인됨'이 아니라 '사실과 다름'으로 표시
- S2 P8: 단서 하나가 빠졌을 때 무엇이 없는지 알려 주는 대사 2개 추가
- S3 P10: 주장 C2를 '사실과 다름'으로 표시
- R-2 P8 타임라인: 월출 카드 22:50 → 20:05, 테이프 시작 20:30 → 20:00
- S4 P6: 세 서류의 한국어 번역(번역 보기 버튼) 추가
- S4 P6: 같은 모순(폐업한 클리닉)을 다른 줄 조합으로 찾아도 인정, 레터헤드 근접 힌트 추가
- S4 P6: 힌트 3단계(방향 → 구체 → 정답), 이미 찾은 이상 징후의 힌트는 건너뜀
- S5 꿈/되감기: '보트하우스 밑' → '보트하우스 안' (테이프는 안의 낚시 도구함에 있다)
- S5 꿈/되감기: 힌트 3단계
- S5 꿈/잇기: 한국어판은 영어 단어 대신 한국어 조각(그 일은/오늘 밤에/내가/알아서/할게요, 미끼 '그 애는/그 애를')
- S5 꿈/잇기: 힌트 3단계
- S5 꿈/숨: 힌트 3단계
- S5 꿈/실: 힌트 3단계
- S5 꿈/창문: 목표(릴리의 창)를 시작 대사에서 밝히고 힌트 3단계
- S6 P13 방송 편집: 힌트 3단계
- R-37 방송 편집 시작: 몰래 녹음된 테이프를 내보낼 때의 법적 위험 한 줄 추가
- R-38 이름 공개 선택 전: 제이스에게 반론 기회를 주려 연락하는 한 줄 추가
- S7 깔끔한 엔딩: 피트가 실제로 빠진 세그먼트를 말하고, 도로 이야기가 나갔으면 '두 번째로 덮었다'고 하지 않음
- S8 전체 진실 엔딩: 헬렌 진술(S6)·인터뷰 대답 후일담이 이름 공개 분기에 막혀 재생되지 않던 버그 수정, 들려주겠다는 약속 여부 반영
- S9 4장 악몽: 시신이 발견된 로즈를 '아직 실종'이라 하던 대사·실종 포스터 제거
- S10 P12 인터뷰: 힌트 3단계, 첫 실수 뒤 경고, '무엇을 지키려 했는지' 질문으로 한 칸 회복 가능
- S11 목표 힌트 추가: obj_lily, obj_lake, obj_ch4, obj_ch4_end, obj_wait, obj_drawer, obj_box2, obj_edit
- S11 테이프 복원: 3단계 힌트를 구체적인 조작법으로
- S12 2층 벽장: 갈고리를 쓴 뒤 다시 주던 버그 수정
- S12 로즈 방 벽장: 화면에 안 나오던 힌트를 혼잣말로
- S13 1장 끝: 01:40의 딸깍 소리를 놓쳤으면 다시 들어 보라는 한 줄
- R-34 보안관 일지: 23:41 출동, 23:58 현장 도착 (신고 18분 뒤 출동 → 1분 뒤)

## 문장 수정

- `game:rooms/hall/hotspots/0/do/1/then/0/say/ko` · KO-1
  - 전: 빨간 불, 꾸준히. 메시지 셋. 베스가 지우지 말라고 한 게 옳았다.
  - 후: 빨간 불이 깜박이지 않고 켜져 있다. 메시지 셋. 베스가 지우지 말라고 한 게 옳았다.

- `game:rooms/hall/hotspots/6/do/1/then/0/then/3/say/ko` · KO-3
  - 전: 개봉하지 않은 우편물이 고무줄로 묶여 있다. 맨 위에 1991년 10월분 레이크 전화회사 (Lake Telephone Co.) 청구서. 부엌 자석이 노란 쪽지를 청구서에 붙여 놓았다: 11/10까지 납부.
  - 후: 개봉하지 않은 우편물이 고무줄로 묶여 있다. 맨 위에 1991년 10월분 레이크 전화회사 (Lake Telephone Co.) 청구서. 노란 쪽지 하나가 부엌 자석으로 청구서에 붙어 있다: 11/10까지 납부.

- `game:rooms/living/hotspots/0/label_ko` · KO-4
  - 전: 다나의 상자와 데크
  - 후: 다나의 상자와 덱

- `game:rooms/living/hotspots/0/do/7/then/1/doc/ko` · KO-5
  - 전: 이걸 집어 드는 분께,
제가 가진 건 전부 남겨 두었습니다. 많지도 않고, 끝나지도 않았어요. 상자를 열기 전에 테이프 1번부터 들으세요. 순서가 중요합니다.
위트컴 앤드 프라이어에는 연락하지 마세요. 저는 했어요.
— D.O.
  - 후: 이걸 집어 드는 분께,
제가 가진 건 전부 남겨 두었습니다. 많지도 않고, 끝나지도 않았어요. 상자를 열기 전에 테이프 1번부터 들으세요. 순서가 중요합니다.
휘트컴 앤드 프라이어에는 연락하지 마세요. 저는 했어요.
— D.O.

- `game:rooms/kitchen/hotspots/4/do/0/say/ko` · KO-6, EN-1
  - 전: 자석 밑에 단정한 글씨의 쪽지: 빵. 우표. 캐롤에게 버스 건으로 전화.
  - 후: 자석 밑에 단정한 글씨의 쪽지: 빵. 캐럴에게 버스 건으로 전화. 우표.

- `game:sequences/dusk/4/say/ko` · KO-8
  - 전: 늦은 오후. 자갈길. 보스 씨의 트럭이 진입로에서 후진해 나간다. 작은 손 인사.
  - 후: 늦은 오후. 자갈길. 보스 씨의 트럭이 진입로에서 후진해 나간다. 가볍게 손을 흔든다.

- `game:sequences/dusk/18/say/ko` · KO-9
  - 전: 헬렌 헤일은 50살 안팎으로, 회색 모직 코트를 입고 두 손을 모은 채 침착하다. 좋은 구두, 차 안에서 바른 립스틱. 좋은 향수, 그리고 그 밑에 깔린 약품 냄새: 알약이다.
  - 후: 헬렌 헤일은 50대로, 회색 모직 코트를 입고 두 손을 모은 채 침착하다. 좋은 구두, 차 안에서 바른 립스틱. 좋은 향수, 그리고 그 밑에 깔린 약품 냄새: 알약이다.

- `slice01:gate_message_ko` · KO-10
  - 전: 테이프가 더 나아가지 않는다. 다나는 여기서 멈췄다. 먼저 그녀의 상자를 살펴보는 게 좋겠다.
  - 후: 테이프가 더 이상 돌아가지 않는다. 다나는 여기서 멈췄다. 먼저 그녀의 상자를 살펴보는 게 좋겠다.

- `slice01:evidence_titles_ko/ev_same_source` · KO-11
  - 전: 피트 룬드의 두 기사 모두 '한 가까운 가족 친구'를 인용한다.
  - 후: 피트 룬드의 두 기사 모두 '가까운 가족 친구'를 인용한다.

- `slice01:docs/1/blocks/3/text_ko` · KO-12
  - 전: 보안관 관계자들은 이번 사망을 비극이라고 했다.
  - 후: 보안관 관계자들은 이번 사망 사건을 비극이라고 했다.

- `slice01:docs/2/blocks/2/text_ko` · KO-13, R-34/KO-13
  - 전: 23:58: 출동 유닛 파견.
  - 후: 23:41: 3호차·구급차 출동.

- `slice01:ui/ko/guide_box` · KO-14
  - 전: 테이프가 02:00에서 멈췄습니다. 다나의 서류를 보세요. 한 문장을 클릭하고, 다른 서류에서 그것과 함께 참일 수 없는 문장을 클릭한 뒤 '모순 지적하기'.
  - 후: 테이프가 02:00에서 멈췄습니다. 다나의 서류를 보세요. 한 문장을 클릭하고, 다른 서류에서 그것과 함께 참일 수 없는 문장을 클릭한 뒤 '모순 지적하기'를 누르세요.

- `slice01:ui/ko/guide_finish` · KO-15
  - 전: 테이프가 저절로 다시 돈다. 끝까지 들어 본다.
  - 후: 테이프가 저절로 다시 돌아갑니다. 끝까지 들어 보세요.

- `game:rooms/rose/enter_once/1/say/ko` · KO-16
  - 전: 방은 샅샅이 뒤져졌다. 최근 일은 아니다. 처음엔 조심스럽게, 나중엔 허둥지둥. 찾을 게 뭔지 이미 아는 사람이 뒤지는 방식이다.
  - 후: 누군가 이 방을 샅샅이 뒤졌다. 최근 일은 아니다. 처음엔 조심스럽게, 나중엔 허둥지둥. 찾을 게 뭔지 이미 아는 사람이 뒤지는 방식이다.

- `game:bills/d_phone_bill/solve/do/0/say/ko` · KO-19
  - 전: 7시 10분, 6분간, 레이크뷰 모터 인으로. 남편은 술병을 끼고 고속도로변 모텔 방에 있었고, 아내는 그에게 거기 가만있으라고 전화하고 있었다. 로즈는 맞는 통화를 들었다.
  - 후: 7시 10분, 6분간, 레이크뷰 모터 인으로. 남편은 술병을 끼고 고속도로변 모텔 방에 있었고, 아내는 그에게 거기 가만있으라고 전화하고 있었다. 로즈가 들은 건 바로 이 통화였다.

- `game:bills/d_phone_bill/wrong/say/ko` · KO-20
  - 전: 이건 헬렌과 그날 밤에 대해 아무것도 알려 주지 않아.
  - 후: 이건 헬렌과 그날 밤에 대해 아무것도 알려 주지 않는다.

- `game:calls/pete/options/2/ko` · KO-21
  - 전: 헤일 미망인에 대해 말씀해 주십시오.
  - 후: '과부 헤일'에 대해 말씀해 주십시오.

- `game:calls/pete/options/3/ko` · KO-22
  - 전: 1991년에 보안관 기록부를 확인하셨습니까?
  - 후: 1991년에 보안관 일지를 확인하셨습니까?

- `game:calls/pete/options/3/do/0/say/ko` · KO-23
  - 전: ...아니. 헬렌이 새벽에 그 애들을 찾았다고 말했소. 나는 새벽이라고 썼고. 새벽이란 말은 듣기 좋지. 시각을 대고 싶지 않을 때 사람들이 쓰는 말이오.
  - 후: ...안 했소. 헬렌이 새벽에 그 애들을 찾았다고 말했소. 나는 새벽이라고 썼고. 새벽이란 말은 듣기 좋지. 시각을 대고 싶지 않을 때 사람들이 쓰는 말이오.

- `game:rooms/study/hotspots/6/do/0/say/ko` · KO-24
  - 전: 카운티 법령집, 보트 엔진 책, 하도 읽어 물러진 서부 소설 한 칸. 맨 윗칸에 해마다 한 권씩, 1983년부터 1991년까지의 장부.
  - 후: 카운티 법령집, 보트 엔진 책, 하도 읽어 물러진 서부 소설 한 칸. 맨 위 칸에 해마다 한 권씩, 1983년부터 1991년까지의 장부.

- `game:puzzles/p6/ui/ko/sub` · KO-25
  - 전: 둘 다 참일 수 없는 두 줄을 골라 연결하고, 수상한 한 곳은 하나만 골라 조사한다.
  - 후: 둘 다 참일 수 없는 두 줄을 골라 연결하고, 수상한 곳 하나를 골라 조사한다.

- `game:puzzles/p7/ui/ko/sub` · KO-28
  - 전: 시험 종이에서 글자 하나를 누르고, 기록에서 같은 글자를 누른다. 이 기계의 이상한 점을 세 번 찾아라.
  - 후: 시험 종이에서 글자 하나를 누르고, 기록에서 같은 글자를 누른다. 이 기계의 이상한 점 세 가지를 찾아라.

- `game:rooms/boathouse/hotspots/2/do/1/else/0/say/ko` · KO-30
  - 전: 루어, 고무 벌레, 그리고 그녀의 이름이 붙은 빈 칸.
  - 후: 루어, 고무 벌레, 그리고 그녀의 이름이 붙은 빈칸.

- `game:tapes/lily_mix/lines/1/ko` · KO-31
  - 전: 난 창가에 있었어. 홀 시계가 막 9시를 쳤을 때, 불빛이 물가로 내려가는 게 보였어.
  - 후: 난 창가에 있었어. 복도 시계가 막 9시를 쳤을 때, 불빛이 물가로 내려가는 게 보였어.

- `game:tapes/lily_mix/lines/2/ko` · KO-32
  - 전: 로즈가 들어갔어. 그다음에 나도 들어갔어. 너무 차가워서 데는 것 같았어. 그러다 아무렇지 않아졌어.
  - 후: 언니가 들어갔어. 그다음에 나도 들어갔어. 너무 차가워서 데는 것 같았어. 그러다 아무렇지 않아졌어.

- `game:tapes/lily_mix/lines/5/ko` · KO-33
  - 전: 난 무섭지 않았어. 계속 생각했어, 누군가는 이걸 제대로 말해야 한다고.
  - 후: 난 무섭지 않았어. 계속 생각했어, 누군가는 이걸 제대로 전해야 한다고.

- `game:tapes/machine/lines/1/ko` · KO-34
  - 전: 헬렌, 나야. 레이크뷰에 있어. 14호실. 나... 한 병 거의 다 비웠어. 그 애가... 맙소사. 전화해.
  - 후: 헬렌, 나야. 레이크뷰에 있어. 14호실. 나... 한 병 거의 다 비웠어. 전화해, 그 애가... 맙소사. 전화해.

- `game:tapes/machine/lines/3/ko` · KO-35
  - 전: 헤일 부인, 레이크쇼어 버스입니다. 오늘 밤 9시 15분 출발, 승객 R. 말로 앞으로 좌석 하나 예약 확인드립니다. 요금은 결제됐고, 표는 오늘 오후 아드님이 창구에서 찾아가셨습니다.
  - 후: 헤일 부인, 레이크쇼어 버스입니다. 오늘 밤 9시 15분 출발, 승객 R. 말로 앞으로 좌석 하나 예약을 확인해 드립니다. 요금은 결제됐고, 표는 오늘 오후 아드님이 창구에서 찾아가셨습니다.

- `game:tapes/dana2/lines/0/ko` · KO-36
  - 전: 테이프 두 번째. 오카포 부인, 교회 회관에서.
  - 후: 테이프 2번. 오카포 부인, 교회 회관에서.

- `game:tapes/dana2/lines/1/ko` · KO-37
  - 전: 그날 밤 헬렌은 포틀럭 모임에 있었어요. 확실한 건, 고구마 요리가 나온 그 모임이었거든요. 와인을 두 잔 마셨고, 두 번째 잔이랑 같이 알약을 하나 삼켰어요. 교회에선 절대 안 마시는 사람인데.
  - 후: 그날 밤 헬렌은 포틀럭 모임에 있었어요. 확실해요. 고구마 요리가 나온 그 모임이었거든요. 와인을 두 잔 마셨고, 두 번째 잔이랑 같이 알약을 하나 삼켰어요. 교회에선 절대 안 마시는 사람인데.

- `game:tapes/dana2/lines/2/ko` · KO-38
  - 전: 9시 반에 나갔어요. 기억나는 건, 캐서롤이 아직 따뜻했는데 하나도 안 싸 갔거든요.
  - 후: 9시 반에 나갔어요. 기억나요. 캐서롤이 아직 따뜻했는데 하나도 안 싸 갔거든요.

- `game:tapes/dana2/lines/4/ko` · KO-39
  - 전: 아니요. 다음 날요. 추운 데 서 있던 사람 같은 모습이었어요.
  - 후: 아니요. 다음 날이요. 추운 데 서 있던 사람 같은 모습이었어요.

- `game:tapes/dana2/lines/7/ko` · KO-40
  - 전: 그리고 터미널. 데이턴행 9시 15분 버스는 제시간에 떠났다. 결제된 좌석 하나를 빈 채로.
  - 후: 그리고 터미널. 데이턴행 9시 15분 버스는 제시간에 떠났다. 결제된 좌석 하나를 비운 채로.

- `game:links/p10/slots/0/solved/0/say/ko` · KO-42
  - 전: 4시 48분, 버스 회사에 2분. 5시 55분, 터미널이 R. 말로의 결제된 좌석을 확인하고, 표는 제이스가 찾아갔다고 한다. 그리고 승차권 그 자체, 펀치도 없이, 의붓오빠의 주머니 속에.
  - 후: 4시 48분, 버스 회사에 2분. 5시 55분, 터미널이 R. 말로의 결제된 좌석을 확인하고, 표는 제이스가 찾아갔다고 한다. 그리고 승차권 그 자체, 펀치도 없이, 의붓동생의 주머니 속에.

- `game:sequences/p11_check/0/then/5/say/ko` · KO-44
  - 전: 자전거를 탄 남자, 도랑에 처박힌 채 버려진. 헤드라이트가 깨진 흰색 자동차. 사흘 뒤, 한 여자가 그것을 고치려고 현금으로 412달러를 냈다. 그리고 보트하우스 선착장에서 녹음기를 든 소녀, 그 사실을 알고 있던 소녀.
  - 후: 도랑에 처박힌 채 버려진, 자전거를 탄 남자. 헤드라이트가 깨진 흰색 자동차. 사흘 뒤, 한 여자가 그것을 고치려고 현금으로 412달러를 냈다. 그리고 보트하우스 선착장에서 녹음기를 든 소녀, 그 사실을 알고 있던 소녀.

- `game:links/p11/slots/3/solved/0/say/ko` · KO-45
  - 전: 부고는 22일에 실렸다. 영수증은 21일자. 그녀는 현금을 냈고, 그다음에 커피를 마시며 그의 기사를 읽었다.
  - 후: 부고는 22일에 실렸다. 영수증은 21일자. 그녀는 현금을 냈고, 그다음에 커피를 마시며 그의 부고를 읽었다.

- `game:links/p11/hint/2/say/ko` · KO-46
  - 전: 로즈의 테이프에서 'On Nine'이라고 해. 보고서에 언급된 도로는 어디지?
  - 후: 로즈의 테이프에서 '9번 도로에서'라고 해. 보고서에 언급된 도로는 어디지?

- `game:papers/d_obit/ko` · KO-47
  - 전: 카운티 쿠리어 (COUNTY COURIER), 1991년 10월 22일

릿지 초등학교에서 22년간 관리인으로 일해 온 월터 켐프(54세)가 금요일 밤 카운티 로드 9번 도로에서 자전거를 타던 중 사망했다. 보안관 대원들은 운전자에 관한 제보를 구하고 있다.

유족으로는 딸 준이 있다.
  - 후: 카운티 쿠리어 (COUNTY COURIER), 1991년 10월 22일

리지 초등학교에서 22년간 관리인으로 일해 온 월터 켐프(54세)가 금요일 밤 카운티 로드 9번에서 자전거를 타던 중 사망했다. 보안관 대원들은 운전자에 관한 제보를 구하고 있다.

유족으로는 딸 준이 있다.

- `game:papers/d_county_report/ko` · KO-48
  - 전: 카운티 보안관서 사건 보고서 #91-1042

자전거 치사 충돌 사고.
레이크 로드 인근 카운티 로드 9번 도로.
1991년 10월 18일 금요일 약 23:15.

피해자: 월터 켐프, 54세.
수거된 증거: 우측 헤드라이트 렌즈 파편, 흰색 페인트 전이 흔적, 타이어 자국.

차량 신원 미확인.
상태: 미해결.
  - 후: 카운티 보안관서 사건 보고서 #91-1042

자전거 치사 충돌 사고.
레이크 로드 인근 카운티 로드 9번.
1991년 10월 18일 금요일 약 23:15.

피해자: 월터 켐프, 54세.
수거된 증거: 우측 헤드라이트 렌즈 파편, 흰색 페인트 전이 흔적, 타이어 자국.

차량 신원 미확인.
상태: 미해결.

- `game:broadcast/segments/3/ko` · KO-49
  - 전: 카운티 로드 9번 도로의 자동차
  - 후: 카운티 로드 9번의 자동차

- `game:sequences/end_full/5/say/ko` · KO-50
  - 전: 즉사였다고들 했어요. 그런데 보안관보 말로는, 새벽 5시에 우유 트럭이 반사판을 보기 전까지 아버지는 그 도랑에 누워 계셨대요. 그건 즉사가 아니에요.
  - 후: 즉사였다고들 했어요. 그런데 보안관보 얘기로는, 새벽 5시에 우유 트럭이 반사판을 보기 전까지 아버지는 그 도랑에 누워 계셨대요. 그건 즉사가 아니에요.

- `game:sequences/end_full/9/then/0/say/ko` · KO-51
  - 전: 금요일 아침이 되자 보안관서는 보고서 91-1042를 재개했다. 토요일, 27살의 한 남자가 다른 주의 보안관서로 걸어 들어가 진술하겠다고 했다. 그의 변호사 말로는 8년 만에 처음으로 맨정신이었다고 했다.
  - 후: 금요일 아침이 되자 보안관서는 보고서 91-1042를 재개했다. 토요일, 27살의 한 남자가 다른 주의 보안관서로 걸어 들어가 진술하겠다고 했다. 그의 변호사에 따르면, 8년 만에 처음으로 맨정신이었다고 한다.

- `game:sequences/end_voices/3/say/ko` · KO-54
  - 전: 다음 날 방송국에 휘트콤 & 프라이어 법률사무소에서 편지가 온다. 다나에게 편지를 썼던 그 변호사다. "해당 자료에는 출처 불명이며 검증 불가능한, 사망한 두 젊은 여성의 목소리라고 주장되는 녹음이 포함되어 있습니다." 시리즈는 중단된다.
  - 후: 다음 날 방송국에 휘트컴 앤드 프라이어 법률사무소에서 편지가 온다. 다나에게 편지를 썼던 그 변호사다. "해당 자료에는 출처 불명이며 검증 불가능한, 사망한 두 젊은 여성의 목소리라고 주장되는 녹음이 포함되어 있습니다." 시리즈는 중단된다.

- `game:sequences/credits/2/end/ko` · KO-55
  - 전: 더 리스닝 룸

적힌 것. 적히지 않은 것.

(게임 끝)
  - 후: 더 리스닝 룸 (THE LISTENING ROOM)

적힌 것. 적히지 않은 것.

(게임 끝)

- `game:interview/opening/b/ko` · KO-56
  - 전: "보이시는 책상 위에 올려 두겠습니다."
  - 후: "잘 보이시게 책상 위에 올려 두겠습니다."

- `game:interview/layer1/0/say/ko` · KO-57
  - 전: 로즈는 문제가 있던 아이였어요. 애를 가졌고, 부끄러워했고, 호수가 그 애를 데려갔죠. 릴리가 뒤따라 갔고요. 그게 일어난 일이에요. 피트가 쓴 것도 그거고요.
  - 후: 로즈는 문제가 있던 아이였어요. 애를 가졌고, 부끄러워했고, 호수가 그 애를 데려갔죠. 릴리가 뒤따라갔고요. 그게 일어난 일이에요. 피트가 쓴 것도 그거고요.

- `game:interview/talk/0/lines/0/say/ko` · KO-58
  - 전: 영리한 아이였어요. 제가 편하게 느끼기엔 너무 영리했죠. 뭐든 녹음했어요. 그 집엔 사생활이란 게 없었어요. 술 한 잔을 따르거나 남편과 싸우기만 해도 카세트에 남았죠.
  - 후: 영리한 아이였어요. 제가 불편할 만큼 영리했죠. 뭐든 녹음했어요. 그 집엔 사생활이란 게 없었어요. 술 한 잔을 따르거나 남편과 싸우기만 해도 카세트에 남았죠.

- `game:interview/talk/1/lines/1/say/ko` · KO-59
  - 전: 그녀의 두 손이 한 번 꽉 조여진다.
  - 후: 그녀가 두 손을 한 번 꽉 움켜쥔다.

- `game:interview/talk/4/lines/0/say/ko` · KO-60
  - 전: 데이턴으로 가게 돼 있었어요. 캐롤네로요. 로즈는 1년쯤 화를 냈겠지만 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요.
  - 후: 데이턴으로 가게 돼 있었어요. 캐럴네로요. 로즈는 1년쯤 화를 냈겠지만 그러다 학교로 돌아갔을 거예요. 제가 바란 건 그게 전부예요.

- `game:interview/evidence/0/ko` · KO-61
  - 전: 위조된 진료소 기록
  - 후: 위조된 클리닉 기록

- `game:interview/evidence/0/lines/2/say/ko` · KO-62
  - 전: 그 진료소는 1990년 6월에 문을 닫았습니다.
  - 후: 그 클리닉은 1990년 6월에 문을 닫았습니다.

- `game:interview/evidence/0/lines/3/say/ko` · KO-63
  - 전: 진료소가 언제 문 닫았는지는 저도 알아요.
  - 후: 클리닉이 언제 문 닫았는지는 저도 알아요.

- `game:broadcast/segments/0/note_ko` · KO-64
  - 전: 진료소 폐쇄; 타자기 일치.
  - 후: 클리닉 폐업; 타자기 일치.

- `game:interview/evidence/3/ko` · KO-65
  - 전: 시간표: 선착장에서의 2시간
  - 후: 타임라인: 선착장에서의 2시간

- `game:interview/evidence/3/lines/0/say/ko` · KO-66
  - 전: 로즈의 시계는 9시 4분에 멈췄습니다. 당신은 9시 반에 교회를 나섰고요. 보안관 일지에 당신의 신고는 11시 40분입니다.
  - 후: 로즈의 시계는 9시 4분에 멈췄습니다. 당신은 9시 반에 교회를 나섰고요. 보안관 일지에는 당신이 11시 40분에 신고한 것으로 되어 있습니다.

- `game:interview/evidence/3/lines/5/say/ko` · KO-67
  - 전: 거기 서 있었어요. 분을 세면서요. 전화하면 보안관이 오고, 보안관은 제이스가 어디 있느냐고 물을 거라고 생각했죠.
  - 후: 거기 서 있었어요. 1분 1분 세면서요. 전화하면 보안관이 오고, 보안관은 제이스가 어디 있느냐고 물을 거라고 생각했죠.

- `game:interview/evidence/4/lines/0/say/ko` · KO-68
  - 전: 제이스는 오후 4시부터 마시고 있었어요. 그 남자 머리카락을 그릴에 매단 채 집에 왔어요. 그 애는 호스를 들었고, 문지른 건 저예요.
  - 후: 제이스는 오후 4시부터 마시고 있었어요. 그릴에 그 남자 머리카락이 낀 채로 집에 왔어요. 그 애는 호스를 들었고, 문지른 건 저예요.

- `game:interview/evidence/6/lines/5/say/ko` · KO-69
  - 전: 그가 밀었습니까?
  - 후: 제이스가 로즈를 밀었습니까?

- `game:broadcast/segments/4/ko` · KO-70
  - 전: 버스 표
  - 후: 버스표

- `game:broadcast/segments/4/note_ko` · KO-71
  - 전: 통화 내역서, 정류장, 표 쪼가리.
  - 후: 통화 내역서, 터미널, 표 쪼가리.

- `game:broadcast/segments/7/note_ko` · KO-72
  - 전: '가까운 가족의 친구'에 대한 고백.
  - 후: '가까운 가족 친구'에 대한 고백.

- `game:evidence/ev_lily_last/1` · KO-73
  - 전: 릴리의 마지막 장, 10월 26일: 밤, 문 등 아래 보트하우스의 제이스 차; 선착장 위 두 사람, 한 명은 캔버스 재킷. 미완성.
  - 후: 릴리의 마지막 장, 10월 26일: 밤, 문 위 등 아래 보트하우스의 제이스 차; 선착장 위 두 사람, 한 명은 캔버스 재킷. 미완성.

- `game:evidence/ev_walkman/1` · KO-74
  - 전: 릴리의 워크맨 테이프: 홀 시계가 9시를 침; 엄마가 선착장에 서 있었음; 얼굴에 달빛.
  - 후: 릴리의 워크맨 테이프: 복도 시계가 9시를 침; 엄마가 선착장에 서 있었음; 얼굴에 달빛.

- `game:evidence/ev_pete_photocopy/1` · KO-75
  - 전: 피트: 헬렌이 병원 기록 복사본을 건넸다. 그는 확인하지 않았다.
  - 후: 피트: 헬렌이 클리닉 기록 복사본을 건넸다. 그는 확인하지 않았다.

- `game:items/pete_card/desc_ko` · KO-76
  - 전: 뒷면에 펜으로 쓴 집 전화번호. 전화기가 필요하다.
  - 후: 뒷면에 연필로 쓴 집 전화번호. 전화기가 필요하다.

- `game:objectives/obj_study/ko` · KO-77
  - 전: 서재는 복도 아래쪽에 있다.
  - 후: 서재는 복도 안쪽에 있다.

- `game:objectives/obj_dana_tab/hints/0/1` · KO-78
  - 전: 거실의 그녀 상자. 맨 뒤를 봐.
  - 후: 거실에 있는 그녀의 상자. 맨 뒤를 봐.

- `game:objectives/obj_desk/hints/2/1` · KO-79
  - 전: 각 문서가 헬렌이 그들을 언제 발견했다고 하는지 봐.
  - 후: 각 문서가 헬렌이 자매를 언제 발견했다고 하는지 봐.

- `game:evidence/ev_timeline/1` · KO-81
  - 전: 타임라인: 로즈의 시계 21:04에 멈춤; 9:15 버스는 그녀 없이 출발; 헬렌 도착 ~21:42; 신고 23:40. 거의 2시간.
  - 후: 타임라인: 로즈의 시계 21:04에 멈춤; 21:15 버스는 그녀 없이 출발; 헬렌 도착 ~21:42; 신고 23:40. 거의 2시간.

- `game:rooms/kitchen/hotspots/4/do/0/say/en` · EN-1
  - 전: A note under a magnet, in a tidy hand: Bread. Stamps. Call Carol re: bus.
  - 후: A note under a magnet, in a tidy hand: Bread. Call Carol re: bus. Stamps.

- `slice01:ui/en/guide_box` · EN-3
  - 전: The tape stops at 02:00. Open Dana's papers. Click a line, then a line in another paper that can't both be true. Then FLAG.
  - 후: The tape stops at 02:00. Open Dana's papers. Click a line, then a line in another paper that contradicts it. Then FLAG.

- `slice01:contradictions/1/resolution_text` · EN-4
  - 전: Same phrase, fifteen years apart: 'a close family friend'. One source for the Hale family, never named. Either Pete was lazy or somebody was feeding him.
  - 후: Same phrase, fifteen years apart: 'a close family friend.' One source for the Hale family, never named. Either Pete was lazy or somebody was feeding him.

- `slice01:evidence_titles/ev_same_source` · EN-5
  - 전: Both of Pete Lund's articles cite 'a close family friend'.
  - 후: Both of Pete Lund's articles cite 'a close family friend.'

- `game:rooms/rose/hotspots/0/do/0/say/en` · EN-7
  - 전: A syllabus page, pinned: J-214 Audio Reporting. Assignment 3: Sounds of the Lake at Night. Due Oct. 28. Beside it, in Rose's handwriting: Bring tapes. Monday. Don't forget Monday.
  - 후: A syllabus page, pinned: J-214 Audio Reporting. Assignment 3: Sounds of the Lake at Night. Due Oct. 28. Beside it, in Rose's handwriting: Bring tapes. Monday. Don't forget. Don't forget Monday.

- `game:rooms/landing/hotspots/1/do/0/then/2/then/0/say/en` · EN-8
  - 전: I knock. No answer. The door opens anyway, an inch, on its own weight.
  - 후: I knock. No answer. The door opens anyway, an inch, under its own weight.

- `game:calls/pete/options/2/do/0/say/en` · EN-9
  - 전: Frank Hale came off a ladder onto the patio, head first, and lay there with the hose still running. I wrote that she'd moved it. A good-looking widow and a ladder: by Part 3 the town had her screwing half the volunteer fire department, and I never printed a word to stop it. A jury of one, and the one was me. She was cleared in three weeks. I printed that on page nine, three inches. She's right to hate us.
  - 후: Frank Hale came off a ladder onto the patio, head first, and lay there with the hose still running. I wrote that she'd moved the ladder. A good-looking widow and a ladder: by Part 3 the town had her screwing half the volunteer fire department, and I never printed a word to stop it. A jury of one, and the one was me. She was cleared in three weeks. I printed that on page nine, three inches. She's right to hate us.

- `game:calls/pete/options/0/do/0/say/en` · EN-10
  - 전: Helen handed me a photocopy. A clinic record with a girl's name on it. I didn't print it. I printed "shame". In a town that size you print "shame" and by Sunday every kitchen table has her knocked up by some married professor and sneaking off to the clinic on Mill Street. I never wrote the word s[censor]lu[/censor]t. I didn't have to.
  - 후: Helen handed me a photocopy. A clinic record with a girl's name on it. I didn't print it. I printed "shame." In a town that size you print "shame" and by Sunday every kitchen table has her knocked up by some married professor and sneaking off to the clinic on Mill Street. I never wrote the word s[censor]lu[/censor]t. I didn't have to.

- `game:sequences/ch3_end/4/say/en` · EN-14
  - 전: I was alone in the room, and the typewriter typed. I don't know who did it. Let's say it wasn't a person. I need a drink. Richard's bourbon is still in the kitchen; he's been in a care home since his stroke in ninety-seven, so he won't miss it.
  - 후: I was alone in the room, and the typewriter typed. I don't know who did it. Let's say it wasn't a person. I need a drink. Richard's bourbon is still in the kitchen; he's been in a nursing home since his stroke in ninety-seven, so he won't miss it.

- `game:puzzles/p6/links/0/en` · EN-15
  - 전: The clinic closed June 30, 1990. The visit is dated October 9, 1991. Sixteen months after the doors shut.
  - 후: The clinic closed June 30, 1990. The visit is dated October 9, 1991. Fifteen months after the doors shut.

- `game:puzzles/p6/solve/0/say/en` · EN-16, R-13
  - 전: A clinic that had been closed for sixteen months. A signature traced from a letter in this very cabinet. Somebody pasted a real letterhead onto a page and typed the rest. Cheap work. It only had to fool one man for one afternoon.
  - 후: A clinic that had been closed for fifteen months. A signature lifted from a letter in this very cabinet. Somebody pasted a real letterhead onto a page and typed the rest. Cheap work. It only had to fool one man for one afternoon.

- `game:puzzles/p6/solve/4/say/en` · EN-17
  - 전: Pete said Helen handed him a photocopy. A photocopy of a copy. He never asked to see the original because there was no original. Nobody asks a grieving mother for the original. She counted on that.
  - 후: Pete said Helen handed him a photocopy. A photocopy of a copy. He never asked to see the original, and there was no original. Nobody asks a grieving mother for the original. She counted on that.

- `game:sequences/ch3_know/1/claim/1` · EN-20
  - 전: The forgery was made Oct 24: typed on Richard's Royal, copied at Mill Street Copy, 4:12 PM.
  - 후: The forgery was made Oct 24: typed on Richard's Royal, copied at Mill Street Copy, 4:12 p.m.

- `game:rooms/lily/hotspots/1/do/0/then/4/say/en` · EN-26
  - 전: Lily says her mother stood on the dock while they went into the water. If that's true, it's the worst thing I've heard, and I have sat across the table from men who did worse with their hands.
  - 후: Lily says Mom stood on the dock while they went into the water. If that's true, it's the worst thing I've heard, and I have sat across the table from men who did worse with their hands.

- `game:rooms/dock/hotspots/2/do/1/else/0/say/en` · EN-27
  - 전: The moon. Lily said it was on her mother's face. Moonrise keeps a timetable; somewhere, somebody will have printed the time for that night.
  - 후: The moon. Lily said it was on Mom's face. Moonrise keeps a timetable; somewhere, somebody will have printed the time for that night.

- `game:rooms/boathouse/enter_once/0/say/en` · EN-29
  - 전: Two slips, one empty, one with a rowboat turned upside down. A bench. A black bakelite wall phone. A canvas jacket on a wooden hook by the door. A tackle box on the bench. A page from an almanac, brown and curled, pinned to a beam.
  - 후: Two slips, one empty, one with a rowboat turned upside down. A bench. A black Bakelite wall phone. A canvas jacket on a wooden hook by the door. A tackle box on the bench. A page from an almanac, brown and curled, pinned to a beam.

- `game:timelines/p8/cards/5/miss/say/en` · EN-30
  - 전: Dana's copy of the sheriff's log. Not 'dawn'.
  - 후: Dana's copy of the sheriff's log. Not 'dawn.'

- `game:links/p10/slots/0/solved/1/say/en` · EN-31
  - 전: 'Take care of it tonight. She'll be gone by morning.' Helen was telling Richard she was putting Rose on a bus. Rose heard a threat. It was a bus ticket.
  - 후: 'I'll take care of it tonight. She'll be gone by morning.' Helen was telling Richard she was putting Rose on a bus. Rose heard a threat. It was a bus ticket.

- `game:links/p11/slots/1/prompt_en` · EN-35
  - 전: The road · where the report happened, and where Jace said he hit something.
  - 후: The road · where the report says it happened, and where Jace said he hit something.

- `game:interview/evidence/2/lines/1/say/en` · EN-38
  - 전: I gave him a great deal that week; you'll have worked out what. He wrote "dawn".
  - 후: I gave him a great deal that week; you'll have worked out what. He wrote "dawn."

- `game:links/p11/slots/2/solved/0/say/en` · EN-39
  - 전: October nineteenth, by the boathouse: one headlight dark, the front crumpled. Lily drew it and wrote 'ask him'. She never got to.
  - 후: October nineteenth, by the boathouse: one headlight dark, the front crumpled. Lily drew it and wrote 'ask him.' She never got to.

- `game:broadcast/segments/7/note_en` · EN-40
  - 전: The confession about 'a close family friend'.
  - 후: The confession about 'a close family friend.'

- `game:broadcast/segments/1/note_en` · EN-41
  - 전: The coroner's watch, the potluck, the log: two hours on the dock.
  - 후: Rose's watch, the potluck, the log: two hours on the dock.

- `game:items/pete_card/desc_en` · EN-43
  - 전: A home number in pen on the back. Needs a phone.
  - 후: A home number in pencil on the back. Needs a phone.

- `game:evidence/ev_machine_bus/0` · EN-44
  - 전: Answering machine, Oct 26, 5:55 PM: the depot confirms a paid seat for R. Marlow on the 9:15. Her son collected the ticket.
  - 후: Answering machine, Oct 26, 5:55 p.m.: the depot confirms a paid seat for R. Marlow on the 9:15. Helen's son collected the ticket.

- `game:evidence/ev_closing/0` · EN-45
  - 전: County Courier, May 29 1990: the Ridgeway clinic closes June 30, 1990
  - 후: County Courier, May 29, 1990: the Ridgeway clinic closes June 30, 1990

- `game:evidence/ev_copy_receipt/0` · EN-48
  - 전: Mill Street Copy, Oct 24 1991, 4:12 PM: three copies
  - 후: Mill Street Copy, Oct 24, 1991, 4:12 p.m.: three copies

- `game:evidence/ev_bus_stub/0` · EN-49
  - 전: Bus ticket: R. Marlow, Sat Oct 26, 9:15 PM to Dayton. Unpunched. In Jace's pocket.
  - 후: Bus ticket: R. Marlow, Sat Oct 26, 9:15 p.m. to Dayton. Unpunched. In Jace's pocket.

- `game:evidence/ev_richard_motel/0` · EN-51
  - 전: Answering machine, 5:40 PM: Richard at the Lakeview, room 14, most of a bottle down.
  - 후: Answering machine, 5:40 p.m.: Richard at the Lakeview, room 14, most of a bottle down.

- `game:evidence/ev_pete_call/0` · EN-52
  - 전: Answering machine, Sun 10:15 AM: Pete Lund, 'whenever you're ready to talk.'
  - 후: Answering machine, Sun 10:15 a.m.: Pete Lund, 'whenever you're ready to talk.'

- `game:evidence/ev_same_source/0` · EN-53
  - 전: Both of Pete Lund's articles cite 'a close family friend'.
  - 후: Both of Pete Lund's articles cite 'a close family friend.'

- `game:evidence/ev_dawn_vs_2340/0` · EN-54
  - 전: Helen told the paper 'dawn'. The sheriff's log has her call at 23:40.
  - 후: Helen told the paper 'dawn.' The sheriff's log has her call at 23:40.

- `game:evidence/ev_okafor/0` · EN-55
  - 전: Dana's tape 2 (Apr '97): Mrs. Okafor, Helen left the potluck at 9:30.
  - 후: Dana's tape 2 (Apr '97): Mrs. Okafor says Helen left the potluck at 9:30.

- `game:rooms/hall/hotspots/0/do/0/then/8/say/en` · EN-6
  - 전: Five fifty-five, a seat on the nine-fifteen for R. Marlow. I go back to the phone bill. Sixteen forty-eight: two minutes to Lakeshore Bus Lines. I'd circled the motel and walked right past it.
  - 후: Five fifty-five, a seat on the nine-fifteen for R. Marlow. I go back to the phone bill. Four forty-eight: two minutes to Lakeshore Bus Lines. I'd circled the motel and walked right past it.

- `game:rooms/hall/hotspots/0/do/0/then/8/say/ko` · KO-2
  - 전: 5시 55분, 9시 15분 버스에 R. 말로의 좌석 하나. 전화 요금 청구서로 돌아간다. 16시 48분: 레이크쇼어 버스에 2분. 모텔 통화에 동그라미를 치고 이건 그냥 지나쳤다.
  - 후: 오후 5시 55분, 밤 9시 15분 버스에 R. 말로의 좌석 하나. 전화 요금 청구서로 돌아간다. 오후 4시 48분, 레이크쇼어 버스에 2분. 모텔 통화에 동그라미를 치고 이건 그냥 지나쳤다.

- `game:bills/d_phone_bill/side/do/1/say/en` · EN-12
  - 전: Sixteen forty-eight. Two minutes, to a bus line. Two hours before anything happened.
  - 후: Four forty-eight. Two minutes, to a bus line. Two hours before anything happened.

- `game:bills/d_phone_bill/side/do/1/say/ko` · EN-12
  - 전: 16시 48분. 버스 회사에 2분. 무슨 일이 일어나기 2시간 전이다.
  - 후: 오후 4시 48분. 버스 회사에 2분. 무슨 일이 일어나기 2시간 전이다.

- `game:rooms/kitchen/hotspots/4/do/1/say/ko` · KO-7
  - 전: 캐롤은 자매의 이모다. '버스 일로 캐롤에게 전화.' 그걸 빵, 우표와 나란히, 장 볼 목록처럼 적어 두었다.
  - 후: 캐럴은 자매의 이모다. '캐럴에게 버스 건으로 전화.' 그걸 빵과 우표 사이에, 장 볼 목록처럼 적어 두었다.

- `game:rooms/rose/hotspots/0/do/0/say/ko` · EN-7
  - 전: 핀으로 꽂은 강의계획서 한 장: J-214 오디오 리포팅. 과제 3: 밤의 호수 소리. 마감 10월 28일. 그 옆에 로즈의 필체로: 테이프 가져갈 것. 월요일. 월요일 잊지 마.
  - 후: 핀으로 꽂은 강의계획서 한 장: J-214 오디오 리포팅. 과제 3: 밤의 호수 소리. 마감 10월 28일. 그 옆에 로즈의 필체로: 테이프 가져갈 것. 월요일. 잊지 마. 월요일 잊지 마.

- `game:puzzles/p6/links/0/ko` · EN-15
  - 전: 클리닉은 1990년 6월 30일에 폐업했다. 진료일은 1991년 10월 9일. 문을 닫고 16개월 뒤다.
  - 후: 클리닉은 1990년 6월 30일에 폐업했다. 진료일은 1991년 10월 9일. 문을 닫고 15개월 뒤다.

- `game:puzzles/p6/solve/0/say/ko` · EN-16
  - 전: 16개월 전에 문을 닫은 클리닉. 바로 이 캐비닛에 있던 편지에서 본뜬 서명. 누군가 진짜 레터헤드를 종이에 붙이고 나머지를 타자로 쳤다. 싸구려 솜씨다. 남자 하나를 오후 한나절만 속이면 됐으니까.
  - 후: 15개월 전에 문을 닫은 클리닉. 바로 이 캐비닛에 있던 편지에서 본뜬 서명. 누군가 진짜 레터헤드를 종이에 붙이고 나머지를 타자로 쳤다. 싸구려 솜씨다. 남자 하나를 오후 한나절만 속이면 됐으니까.

- `game:puzzles/p6/solve/4/say/ko` · EN-17
  - 전: 피트는 헬렌이 복사본을 건넸다고 했다. 사본의 사본. 그는 원본을 보자고 한 적이 없다. 원본이 없었으니까. 슬픔에 잠긴 어머니에게 원본을 달라는 사람은 없다. 그녀는 바로 그걸 계산에 넣었다.
  - 후: 피트는 헬렌이 복사본을 건넸다고 했다. 사본의 사본. 그는 원본을 보자고 한 적이 없고, 원본은 애초에 없었다. 슬픔에 잠긴 어머니에게 원본을 달라는 사람은 없다. 그녀는 바로 그걸 계산에 넣었다.

- `game:rooms/lily/hotspots/1/do/0/then/4/say/ko` · EN-26
  - 전: 릴리는 두 사람이 물에 들어가는 동안 어머니가 선착장에 서 있었다고 말한다. 그게 사실이라면, 내가 들어본 것 중 가장 끔찍한 일이다. 손으로 그보다 더한 짓을 한 남자들과 한 테이블에 앉아 본 나로서도.
  - 후: 릴리는 두 사람이 물에 들어가는 동안 엄마가 선착장에 서 있었다고 말한다. 그게 사실이라면, 내가 들어본 것 중 가장 끔찍한 일이다. 손으로 그보다 더한 짓을 한 남자들과 한 테이블에 앉아 본 나로서도.

- `game:rooms/lily/hotspots/2/do/0/say/en` · EN-24/R-42
  - 전: A lamp, a glass ring on the wood, a library book two hundred and ninety-eight months overdue.
  - 후: A lamp, a glass ring on the wood, a library book ninety-seven months overdue.

- `game:rooms/lily/hotspots/2/do/0/say/ko` · KO-29/R-42
  - 전: 스탠드, 나무에 남은 컵 자국, 298개월 연체된 도서관 책.
  - 후: 스탠드, 나무에 남은 컵 자국, 97개월 연체된 도서관 책.

- `game:sequences/ch4_start/5/say/en` · EN-23/ST-15
  - 전: Saturday afternoon. Grey light, the kind that doesn't come from anywhere. I slept two hours in the living room with my coat on.
  - 후: Saturday afternoon. Gray light, the kind that doesn't come from anywhere. I slept two hours at Richard's desk with my coat on.

- `game:sequences/ch4_start/5/say/ko` · ST-15
  - 전: 토요일 오후. 어디서 오는지 모를 잿빛. 거실에서 코트를 입은 채 2시간 잤다.
  - 후: 토요일 오후. 어디서 오는지 모를 잿빛. 리처드의 책상에 엎드려 코트를 입은 채 2시간 잤다.

- `slice01:docs/2/blocks/0/text` · EN-2/R-35
  - 전: 22:05 — Noise complaint, Route 9. Unfounded.
  - 후: 22:05 — Noise complaint, County Road 9. Unfounded.

- `slice01:docs/2/blocks/0/text_ko` · EN-2/R-35
  - 전: 22:05: 소음 신고, 9번 도로. 사실무근.
  - 후: 22:05: 소음 신고, 카운티 로드 9번. 사실무근.

- `game:puzzles/p6/fields/d_forged:findings/0` · EN-19
  - 전: Findings: positive. 8 weeks.
  - 후: Findings: positive. Pregnant, 8 weeks.

- `game:tapes/r3/sections/1/1/ko` · P10/꿈 통일
  - 전: 오늘 밤에 내가 알아서 할게요.
  - 후: 그 일은 오늘 밤에 내가 알아서 할게요.

- `game:tapes/r3_ghost/lines/3/ko` · P10/꿈 통일
  - 전: 엄마가 문 너머로 말했어. '내가 알아서 할게요.' 그리고 나를 호수로 보냈어.
  - 후: 엄마가 문 너머로 말했어. '그 일은 내가 알아서 할게요.' 그리고 나를 호수로 보냈어.

- `game:evidence/ev_take_care/1` · P10/꿈 통일
  - 전: R3: 10월 26일 헬렌의 통화: "오늘 밤에 내가 알아서 할게요."
  - 후: R3: 10월 26일 헬렌의 통화: "그 일은 오늘 밤에 내가 알아서 할게요."

- `game:evidence/ev_take_care_resolved/1` · KO-80/P10 통일
  - 전: '오늘 밤에 알아서 할게요'는 9:15 버스를 뜻했다. 로즈는 협박으로 들었다. 그건 승차권이었다.
  - 후: '그 일은 오늘 밤에 내가 알아서 할게요'의 '그 일'은 9:15 버스였다. 로즈는 협박으로 들었다. 그건 승차권이었다.

- `game:links/p10/title_ko` · P10/꿈 통일
  - 전: P10 · C2: "헬렌이 로즈를 호수로 보냈다." '알아서 할게요'는 무슨 뜻이었나?
  - 후: P10 · C2: "헬렌이 로즈를 호수로 보냈다." '그 일'은 무엇이었나?

- `game:links/p10/intro/0/say/ko` · P10/꿈 통일
  - 전: 로즈는 문 너머로 '오늘 밤에 내가 알아서 할게요'라는 말을 듣고 협박이라고 생각했다. 이 집에서 찾은 세 가지가 그 말의 진짜 뜻을 알려 준다. 질문 옆에 증거를 꽂아 보자.
  - 후: 로즈는 문 너머로 '그 일은 오늘 밤에 내가 알아서 할게요'라는 말을 듣고 협박이라고 생각했다. 이 집에서 찾은 세 가지가 그 말의 진짜 뜻을 알려 준다. 질문 옆에 증거를 꽂아 보자.

- `game:links/p10/slots/0/prompt_ko` · P10/꿈 통일
  - 전: C2 · '오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 출처 셋.
  - 후: C2 · '그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 출처 셋.

- `game:links/p10/slots/0/solved/1/say/ko` · KO-43/P10 통일
  - 전: '오늘 밤에 알아서 할게요. 아침이면 그 애는 가고 없을 거예요.' 헬렌은 로즈를 버스에 태워 보내겠다고 리처드에게 말하는 중이었다. 로즈는 그 말을 협박으로 들었지만, 실은 버스표 이야기였다.
  - 후: '그 일은 오늘 밤에 내가 알아서 할게요. 그 애는 아침이면 사라져 있을 거예요.' 헬렌은 로즈를 버스에 태워 보내겠다고 리처드에게 말하는 중이었다. 로즈는 그 말을 협박으로 들었지만, 실은 버스표 이야기였다.

- `game:links/p10/wrong/say/ko` · P10/꿈 통일
  - 전: 그것으로는 '알아서 할게요'가 무슨 뜻이었는지 설명되지 않는다.
  - 후: 그것으로는 '그 일'이 무엇이었는지 설명되지 않는다.

- `game:tapes/r3/sections/0/1/en` · ST-4
  - 전: Dad left an hour and a half ago. Mom is on the kitchen phone. I'm holding this up to the door.
  - 후: Dad left hours ago. Mom is on the kitchen phone. I'm holding this up to the door.

- `game:tapes/r3/sections/0/1/ko` · ST-4/KO-18
  - 전: 아빠는 1시간 반 전에 나갔어. 엄마는 부엌 전화로 통화 중이야. 이걸 문에 대고 있는 중이야.
  - 후: 아빠는 몇 시간 전에 나갔어. 엄마는 부엌 전화로 통화 중이야. 이걸 문에 대고 있어.

- `game:rooms/boathouse/hotspots/0/do/1/say/en` · ST-7
  - 전: A young man's jacket. Left pocket: a key ring. A small brass key, two car keys, a bottle opener. Right pocket: a folded piece of paper.
  - 후: A young man's jacket. Left pocket: a key ring. A small brass key, two door keys, a bottle opener. Right pocket: a folded piece of paper.

- `game:rooms/boathouse/hotspots/0/do/1/say/ko` · ST-7
  - 전: 젊은 남자의 재킷. 왼쪽 주머니: 열쇠고리. 작은 황동 열쇠, 자동차 열쇠 둘, 병따개. 오른쪽 주머니: 접힌 종이 한 장.
  - 후: 젊은 남자의 재킷. 왼쪽 주머니: 열쇠고리. 작은 황동 열쇠, 문 열쇠 둘, 병따개. 오른쪽 주머니: 접힌 종이 한 장.

- `game:evidence/ev_keys/0` · ST-7
  - 전: Jace's key ring: a small brass drawer key, two car keys, a bottle opener.
  - 후: Jace's key ring: a small brass drawer key, two door keys, a bottle opener.

- `game:evidence/ev_keys/1` · ST-7
  - 전: 제이스의 열쇠고리: 작은 황동 서랍 열쇠, 자동차 열쇠 둘, 병따개.
  - 후: 제이스의 열쇠고리: 작은 황동 서랍 열쇠, 문 열쇠 둘, 병따개.

- `game:rooms/study/hotspots/3/do/1/then/6/say/en` · ST-8
  - 전: The drawer she locked opens with a key from the jacket her son left behind. In eight years nobody put the two together. Nobody wanted to.
  - 후: She locked the drawer and put the only key on her son's ring, where Richard would never look. He left it in a jacket on a hook. In eight years nobody put the two together. Nobody wanted to.

- `game:rooms/study/hotspots/3/do/1/then/6/say/ko` · ST-8
  - 전: 헬렌이 잠가 둔 서랍이, 그 아들이 두고 간 재킷 속 열쇠로 열린다. 8년 동안 아무도 이 둘을 맞춰 보지 않았다. 맞춰 보고 싶은 사람이 없었으니까.
  - 후: 헬렌은 서랍을 잠그고 하나뿐인 열쇠를 리처드가 절대 들여다보지 않을 아들의 열쇠고리에 달아 두었다. 아들은 그 열쇠를 갈고리에 걸린 재킷에 두고 떠났다. 8년 동안 아무도 이 둘을 맞춰 보지 않았다. 맞춰 보고 싶은 사람이 없었으니까.

- `game:evidence/ev_lawyer/0` · ST-9/EN-47
  - 전: Whitcomb & Pryor for Helen Hale, Nov 18 1996: 'Mrs. Hale has suffered enough.'
  - 후: Whitcomb & Pryor for Helen Hale, Oct 18, 1996: 'Mrs. Hale has suffered enough.'

- `game:evidence/ev_lawyer/1` · ST-9
  - 전: 휘트컴 앤드 프라이어 (헬렌 헤일 대리), 1996년 11월 18일: '헤일 부인은 이미 충분히 고통받았습니다.'
  - 후: 휘트컴 앤드 프라이어 (헬렌 헤일 대리), 1996년 10월 18일: '헤일 부인은 이미 충분히 고통받았습니다.'

- `game:papers/d_lawyer_letter/ko` · ST-9
  - 전: 휘트컴 앤드 프라이어 (WHITCOMB & PRYOR), 변호사 사무소
1996년 11월 18일
다나 오르티스 귀하:
당사는 헬렌 헤일 부인을 대리합니다. 귀하가 부인의 가족에 관한 자료를 방송하려 한다는 사실이 당사에 알려졌습니다. 헤일 부인의 불법 행위를 암시하는 모든 방송은 명예훼손으로 다루어질 것입니다. 헤일 부인은 이미 충분히 고통받았습니다.
A. 휘트컴
  - 후: 휘트컴 앤드 프라이어 (WHITCOMB & PRYOR), 변호사 사무소
1996년 10월 18일
다나 오르티스 귀하:
당사는 헬렌 헤일 부인을 대리합니다. 귀하가 부인의 가족에 관한 자료를 방송하려 한다는 사실이 당사에 알려졌습니다. 헤일 부인의 불법 행위를 암시하는 모든 방송은 명예훼손으로 다루어질 것입니다. 헤일 부인은 이미 충분히 고통받았습니다.
A. 휘트컴

- `game:rooms/lily/hotspots/0/do/0/then/7/claim/1` · ST-10
  - 전: Jace drove Rose to the boathouse, not the depot. (A drawing. Needs more.)
  - 후: Jace's car was at the boathouse that night, and two people were on the dock. (A drawing. Needs more.)

- `game:rooms/lily/hotspots/0/do/0/then/7/claim/2` · ST-10
  - 전: 제이스는 로즈를 터미널이 아니라 보트하우스로 데려갔다. (그림 한 장. 더 필요.)
  - 후: 그날 밤 제이스의 차가 보트하우스에 있었고, 선착장에는 두 사람이 있었다. (그림 한 장. 더 필요.)

- `game:rooms/boathouse/hotspots/2/do/0/then/9/say/en` · ST-11/EN-25
  - 전: A nineteen-year-old, drunk, scrubbing a man's hair out of a grille at midnight, and the man himself somewhere on Nine, in a ditch, with his bicycle folded under him. A mother who came down in her coat, took the keys, and said not one word.
  - 후: A nineteen-year-old, drunk, scrubbing a man's hair out of a grille at midnight, and the man himself somewhere out on Nine in the dark. A mother who came down in her coat, took the keys, and told him: not one word.

- `game:rooms/boathouse/hotspots/2/do/0/then/9/say/ko` · ST-11
  - 전: 자정에 취한 채 그릴에서 사람 머리카락을 문질러 떼어 내는 19살, 그리고 그 사람은 9번 도로 어딘가의 도랑에, 구겨진 자전거를 깔고 누워 있다. 코트를 걸치고 내려와 열쇠를 받아 들고, 한마디도 하지 말라고 한 어머니.
  - 후: 자정에 취한 채 그릴에서 사람 머리카락을 문질러 떼어 내는 19살, 그리고 그 사람은 9번 도로 어딘가, 어둠 속에 있다. 코트를 걸치고 내려와 열쇠를 받아 들고, 한마디도 하지 말라고 한 어머니.

- `game:sequences/ch3_know/3/question/1` · ST-16
  - 전: Rose circled Oct 18 and starred Oct 23. On Oct 25 she hid the recorder. What happened on the 18th?
  - 후: Rose circled Oct 18 and starred Oct 23. On Oct 25 she wrote 'hide it.' What happened on the 18th?

- `game:sequences/ch3_know/3/question/2` · ST-16
  - 전: 로즈는 10월 18일에 동그라미, 23일에 별표를 했다. 25일에는 녹음기를 숨겼다. 18일에 무슨 일이 있었나?
  - 후: 로즈는 10월 18일에 동그라미, 23일에 별표를 했다. 25일에는 '숨겨 두기'라고 적었다. 18일에 무슨 일이 있었나?

- `game:interview/evidence/5/lines/9/say/en` · ST-17
  - 전: Yes.
  - 후: Yes. She told me on the Wednesday. She gave me till Monday to go to the sheriff myself.

- `game:interview/evidence/5/lines/9/say/ko` · ST-17
  - 전: 그래요.
  - 후: 그래요. 그 수요일에 저한테 말했어요. 월요일까지 제 발로 보안관한테 가라고 시간을 줬죠.

- `game:rooms/study/hotspots/3/do/1/then/15/say/en` · ST-18
  - 전: Dana had a sheriff's report she never aired. It's in the box, under the tray I didn't lift.
  - 후: If Dana had the sheriff's report on Walter Kemp, it's in her box, under the tray I didn't lift.

- `game:rooms/study/hotspots/3/do/1/then/15/say/ko` · ST-18
  - 전: 다나에게는 방송하지 않은 보안관 보고서가 있었다. 상자 안, 내가 들어 올리지 않은 칸 밑에.
  - 후: 다나가 월터 켐프 사건의 보안관 보고서를 갖고 있었다면, 상자 안, 내가 들어 올리지 않은 칸 밑에 있을 거다.

- `game:sequences/dusk/20/say/en` · ST-19
  - 전: You've plugged that in.
  - 후: You've plugged that in. I've paid for that line for eight years. And for the lamp in the study. Beth doesn't know.

- `game:sequences/dusk/20/say/ko` · ST-19
  - 전: 저걸 연결해 놓으셨군요.
  - 후: 저걸 연결해 놓으셨군요. 8년 동안 그 전화 요금도, 서재 불을 켜 두는 전기 요금도 제가 냈어요. 베스는 몰라요.

- `game:bills/d_phone_bill/rows/0/m` · R-20 (분 단위)
  - 전: 0:03
  - 후: 3

- `game:bills/d_phone_bill/rows/1/m` · R-20 (분 단위)
  - 전: 14:20
  - 후: 14

- `game:bills/d_phone_bill/rows/2/m` · R-20 (분 단위)
  - 전: 0:02
  - 후: 2

- `game:bills/d_phone_bill/rows/3/m` · R-20 (분 단위)
  - 전: 0:06
  - 후: 6

- `game:bills/d_phone_bill/rows/4/m` · R-20 (분 단위)
  - 전: 0:04
  - 후: 4

- `game:bills/d_phone_bill/rows/1/d` · ST-22
  - 전: 10/12
  - 후: 10/25

- `game:bills/d_phone_bill/rows/1/t` · ST-22
  - 전: 10:05
  - 후: 21:05

- `game:calls/pete/options/1/do/2/say/en` · ST-23
  - 전: Helen. It was always Helen. Seventy-six, ninety-one. She wouldn't let me print her name and she wouldn't stop talking. I told myself keeping her anonymous was kindness. It was convenience. Kindness doesn't sell papers.
  - 후: Helen. It was always Helen. Seventy-six, ninety-one. 'She never cried' was hers. She said it like a medal; I printed it like a charge. She wouldn't let me print her name and she wouldn't stop talking. I told myself keeping her anonymous was kindness. It was convenience. Kindness doesn't sell papers.

- `game:calls/pete/options/1/do/2/say/ko` · ST-23
  - 전: 헬렌이오. 처음부터 끝까지 그 사람이었지. 76년에도, 91년에도. 자기 이름은 끝내 못 쓰게 하면서 이야기는 끝도 없이 해 줬소. 나는 이름을 숨겨 주는 게 배려라고 스스로를 타일렀지. 실은 그게 편했던 거요. 배려로는 신문이 안 팔리니까.
  - 후: 헬렌이오. 처음부터 끝까지 그 사람이었지. 76년에도, 91년에도. '한 번도 울지 않았다'는 말도 그 사람이 한 거요. 그 사람은 훈장처럼 말했고, 나는 그걸 혐의처럼 실었지. 자기 이름은 끝내 못 쓰게 하면서 이야기는 끝도 없이 해 줬소. 나는 이름을 숨겨 주는 게 배려라고 스스로를 타일렀지. 실은 그게 편했던 거요. 배려로는 신문이 안 팔리니까.

- `game:rooms/boathouse/hotspots/4/do/0/say/en` · ST-24/R-22
  - 전: An extension. The line is dead, but the cord is frayed in two places, like it's been pulled hard and often.
  - 후: A wall phone on its own line. Dead now, but the cord is frayed in two places, like it's been pulled hard and often.

- `game:rooms/boathouse/hotspots/4/do/0/say/ko` · ST-24/R-22
  - 전: 구내 전화다. 회선은 끊겨 있지만, 코드가 두 군데 닳아 있다. 세게, 그리고 자주 잡아당긴 것처럼.
  - 후: 따로 회선을 둔 벽걸이 전화다. 지금은 끊겨 있지만, 코드가 두 군데 닳아 있다. 세게, 그리고 자주 잡아당긴 것처럼.

- `game:bills/d_phone_bill/side/do/0/question/1` · ST-25
  - 전: Why did Helen call a bus line two hours before Rose was supposed to be 'in trouble'?
  - 후: Why did Helen call a bus line at 4:48, more than two hours before Rose's tape?

- `game:bills/d_phone_bill/side/do/0/question/2` · ST-25
  - 전: 로즈가 '곤경에 빠졌다'는 시각보다 2시간 일찍, 헬렌은 왜 버스 회사에 전화를 걸었을까?
  - 후: 로즈의 테이프보다 두 시간도 더 전인 4시 48분에, 헬렌은 왜 버스 회사에 전화를 걸었을까?

- `game:rooms/dock/hotspots/2/do/0/then/0/say/en` · R-2/EN-28
  - 전: Moonrise, ten fifty. She stood here until the moon was high enough to light her face.
  - 후: Moonrise, five past eight. By the time Helen got here it was over the trees and on her face. She stood in it for two hours.

- `game:rooms/dock/hotspots/2/do/0/then/0/say/ko` · R-2
  - 전: 월출은 10시 50분. 헬렌은 달이 떠올라 자기 얼굴을 비출 때까지 여기 서 있었다.
  - 후: 월출은 8시 5분. 헬렌이 왔을 땐 달이 이미 나무 위에서 그녀의 얼굴을 비추고 있었다. 헬렌은 그 달빛 속에 2시간을 서 있었다.

- `game:evidence/ev_almanac/0` · R-2/EN-50
  - 전: Almanac, Sat Oct 26: moonrise 10:50 PM.
  - 후: Almanac, Sat Oct 26: moonrise 8:05 p.m.

- `game:evidence/ev_almanac/1` · R-2
  - 전: 연감, 10월 26일 토: 월출 오후 10:50.
  - 후: 연감, 10월 26일 토: 월출 오후 8:05.

- `game:timelines/p8/solved/1/say/en` · R-2
  - 전: Lily's tape says the moon was on her face. The almanac says that couldn't happen before ten-fifty. A dead girl and an almanac agree. That isn't proof; the two hours on the record are.
  - 후: Lily's tape says the moon was on her face. The almanac has it up from five past eight, so it was there when Helen came down. A dead girl and an almanac agree. That isn't proof; the two hours on the record are.

- `game:timelines/p8/solved/1/say/ko` · R-2
  - 전: 릴리의 테이프는 엄마 얼굴에 달빛이 비쳤다고 한다. 연감에 따르면 그건 10시 50분 전엔 불가능하다. 죽은 아이의 말과 연감이 맞아떨어진다. 하지만 그건 증거가 아니다. 증거는 기록에 남은 2시간이다.
  - 후: 릴리의 테이프는 엄마 얼굴에 달빛이 비쳤다고 한다. 연감에 따르면 달은 8시 5분부터 떠 있었으니, 헬렌이 내려왔을 땐 이미 거기 있었다. 죽은 아이의 말과 연감이 맞아떨어진다. 하지만 그건 증거가 아니다. 증거는 기록에 남은 2시간이다.

- `game:interview/evidence/3/lines/10/say/en` · R-2
  - 전: I took one of my pills. Then I stood there till the moon came up, and after.
  - 후: I took one of my pills. Then I stood there while the moon climbed over the trees, and after.

- `game:interview/evidence/3/lines/10/say/ko` · R-2
  - 전: 약을 하나 먹었어요. 그리고 달이 뜰 때까지, 뜬 뒤에도, 거기 서 있었죠.
  - 후: 약을 하나 먹었어요. 그리고 달이 나무 위로 올라오는 동안, 그 뒤에도, 거기 서 있었죠.

- `game:papers/d_almanac/ko` · R-3/KO-41
  - 전: 1991년 10월  (농부의 연감, 북부 호수판)

토 26일: 일몰 오후 5:52. 월출 오후 10:50. 그믐으로 가는 달.
일 27일: 일몰 5:51. 월출 오후 11:41.

"늦게 뜨는 달은 이미 나간 사람들을 위한 등불이다."
  - 후: 1991년 10월  (호수 지방 연감, 북부판)

토 26일: 일몰 오후 6:01. 월출 오후 8:05. 그믐으로 가는 달.
일 27일: 일몰 오후 4:59 (오전 2시 서머타임 해제). 월출 오후 8:12.

"늦게 뜨는 달은 이미 나간 사람들을 위한 등불이다."

- `game:tapes/dana2/lines/6/en` · R-8
  - 전: Two more things, for the record. The coroner's notes, which I'm not supposed to have: Rose's wristwatch stopped at four minutes past nine. Water does that.
  - 후: Two more things, for the record. The coroner's notes, which I'm not supposed to have: Rose's wristwatch stopped at four minutes past nine. Water does that, sooner or later. And no autopsy on either girl. The coroner signed it accidental drowning on the Sunday.

- `game:tapes/dana2/lines/6/ko` · R-8
  - 전: 기록 삼아 두 가지 더. 원래 내가 갖고 있으면 안 되는 검시관 메모인데, 로즈의 손목시계가 9시 4분에 멈춰 있었다고 한다. 물에 들어가면 시계는 그 시각에 멈춘다.
  - 후: 기록 삼아 두 가지 더. 원래 내가 갖고 있으면 안 되는 검시관 메모인데, 로즈의 손목시계가 9시 4분에 멈춰 있었다고 한다. 물이 들어가면 시계는 언젠가 멈춘다. 그리고 두 아이 모두 부검은 없었다. 검시관은 일요일에 사고성 익사로 서명했다.

- `game:interview/evidence/3/lines/7/say/en` · R-11/EN-37
  - 전: They were already in the reeds. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over her mouth was full of weed and her lips were blue.
  - 후: They were already in the reeds, in water to my knees. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over, her mouth was full of weed and her lips were blue.

- `game:interview/evidence/3/lines/7/say/ko` · R-11
  - 전: 그 애들은 이미 갈대 사이에 있었어요. 둘 다 엎드린 채로요. 릴리는 아직 로즈의 소매를 한 움큼 쥐고 있었어요. 로즈를 뒤집었더니 입안에 수초가 가득했고 입술이 파랬어요.
  - 후: 그 애들은 이미 무릎까지 오는 물속 갈대 사이에 있었어요. 둘 다 엎드린 채로요. 릴리는 아직 로즈의 소매를 한 움큼 쥐고 있었어요. 로즈를 뒤집었더니 입안에 수초가 가득했고 입술이 파랬어요.

- `game:puzzles/p7/defects/e/0` · R-12
  - 전: Worn e: the loop is filled in.
  - 후: Clogged e: the loop is filled in.

- `game:puzzles/p7/defects/e/1` · R-12
  - 전: 닳은 e: 고리가 메워져 있다.
  - 후: 막힌 e: 고리가 메워져 있다.

- `game:puzzles/p6/links/1/en` · R-13
  - 전: The same signature, down to the same skip in the R. Nobody signs their name exactly the same way twice. One of these was traced.
  - 후: The same signature, down to the same skip in the R. Nobody signs their name exactly the same way twice. No pen skips twice in the same place. This one was copied off the other.

- `game:puzzles/p6/links/1/short_en` · R-13
  - 전: A signature traced, ink skip and all
  - 후: A signature copied, ink skip and all

- `game:evidence/ev_forgery/0` · R-13
  - 전: K1: the clinic record is forged (dead clinic, traced signature, pasted letterhead)
  - 후: K1: the clinic record is forged (dead clinic, copied signature, pasted letterhead)

- `game:puzzles/p7/solve/4/say/en` · R-13
  - 전: I wanted it to be someone else's typewriter. It's Richard's, in Richard's study. Somebody sat at this desk and typed the word pregnant next to Rose's name: eight weeks, a dead clinic, a traced signature. That's more than a forgery. It's a weapon aimed at one man, the only one Rose could have turned to, so he'd stop believing his own daughter.
  - 후: I wanted it to be someone else's typewriter. It's Richard's, in Richard's study. Somebody sat at this desk and typed the word pregnant next to Rose's name: eight weeks, a dead clinic, a lifted signature. That's more than a forgery. It's a weapon aimed at one man, the only one Rose could have turned to, so he'd stop believing his own daughter.

- `game:rooms/study/hotspots/1/do/0/then/1/say/en` · R-17
  - 전: ROSE. The 1989 letter and the clipping, back in their folder. Richard kept every paper in order, and never once doubted what was on them.
  - 후: ROSE. The 1987 letter and the clipping, back in their folder. Richard kept every paper in order, and never once doubted what was on them.

- `game:rooms/study/hotspots/1/do/0/then/1/say/ko` · R-17
  - 전: 로즈(ROSE) 폴더. 1989년 편지와 신문 스크랩을 다시 넣어 두었다. 리처드는 서류를 이렇게 가지런히 챙기면서도, 그 내용을 의심해 본 적은 없었다.
  - 후: 로즈(ROSE) 폴더. 1987년 편지와 신문 스크랩을 다시 넣어 두었다. 리처드는 서류를 이렇게 가지런히 챙기면서도, 그 내용을 의심해 본 적은 없었다.

- `game:rooms/study/hotspots/1/do/1/then/2/say/en` · R-17
  - 전: The letter is from the Ridgeway Women's Clinic, 1989. The signature at the bottom is in blue ink.
  - 후: The letter is from the Ridgeway Women's Clinic, 1987. The signature at the bottom is in blue ink.

- `game:rooms/study/hotspots/1/do/1/then/2/say/ko` · R-17
  - 전: 편지는 1989년 리지웨이 여성 클리닉에서 온 것이다. 맨 아래 서명은 파란 잉크다.
  - 후: 편지는 1987년 리지웨이 여성 클리닉에서 온 것이다. 맨 아래 서명은 파란 잉크다.

- `game:board/cards/ev_genuine/en` · R-17
  - 전: 1989: the real letter
  - 후: 1987: the real letter

- `game:board/cards/ev_genuine/ko` · R-17
  - 전: 1989: 진짜 편지
  - 후: 1987: 진짜 편지

- `game:puzzles/p6/docs/1/en` · R-17
  - 전: Clinic letter, 1989 (cabinet)
  - 후: Clinic letter, 1987 (cabinet)

- `game:puzzles/p6/docs/1/ko` · R-17
  - 전: 클리닉 편지, 1989 (캐비닛)
  - 후: 클리닉 편지, 1987 (캐비닛)

- `game:puzzles/p6/fields/d_genuine:date/0` · R-17
  - 전: March 14, 1989
  - 후: March 14, 1987

- `game:puzzles/p6/fields/d_genuine:date/1` · R-17
  - 전: 1989년 3월 14일
  - 후: 1987년 3월 14일

- `game:evidence/ev_genuine/1` · R-17
  - 전: 클리닉 편지, 1989년 3월 14일: '특이 사항 없음', R. 앨든 파란 잉크 서명
  - 후: 클리닉 편지, 1987년 3월 14일: '특이 사항 없음', R. 앨든 파란 잉크 서명

- `game:evidence/ev_genuine/0` · R-17/EN-46
  - 전: Clinic letter, Mar 14 1989: 'nothing to report', signed R. Alden in blue ink
  - 후: Clinic letter, Mar 14, 1987: 'nothing to report,' signed R. Alden in blue ink

- `game:puzzles/p6/near/d_forged:visit_date|d_genuine:date/0` · R-17
  - 전: Two years apart. That alone proves nothing.
  - 후: Four years apart. That alone proves nothing.

- `game:puzzles/p6/near/d_forged:visit_date|d_genuine:date/1` · R-17/KO-27
  - 전: 두 해 차이. 그것만으론 아무것도 증명하지 못한다.
  - 후: 4년 차이. 그것만으론 아무것도 증명하지 못한다.

- `game:tapes/machine/lines/0/en` · R-23
  - 전: Saturday. October twenty-six. Five forty p.m.
  - 후: Saturday. Five forty p.m.

- `game:tapes/machine/lines/0/ko` · R-23
  - 전: 토요일. 10월 26일. 오후 5시 40분.
  - 후: 토요일. 오후 5시 40분.

- `game:tapes/machine/lines/4/en` · R-23
  - 전: Sunday. October twenty-seven. Ten fifteen a.m.
  - 후: Sunday. Ten fifteen a.m.

- `game:tapes/machine/lines/4/ko` · R-23
  - 전: 일요일. 10월 27일. 오전 10시 15분.
  - 후: 일요일. 오전 10시 15분.

- `game:papers/d_bus_stub/ko` · R-28/R-29
  - 전: 레이크쇼어 버스 (LAKESHORE BUS LINES)
승객: R. 말로
출발: 10월 26일 토요일 오후 9:15
출발지: 리지웨이 터미널
행선지: 오하이오주 데이턴
요금: $38.50 지불

차장 펀치 칸: 비어 있음.
  - 후: 레이크쇼어 버스 (LAKESHORE BUS LINES)
승객: R. 말로
출발: 10월 26일 토요일 오후 9:15
출발지: 리지웨이 터미널
행선지: 오하이오주 데이턴
요금: $96.00 지불

운전사 펀치 칸: 비어 있음.

- `slice01:docs/2/blocks/2/text` · R-34
  - 전: 23:58 — Unit dispatched.
  - 후: 23:41 — Unit 3 and ambulance dispatched.

- `game:calls/pete/intro/1/say/en` · R-36
  - 전: Mr. Lund, I'm producing a documentary about the Marlow sisters. May I ask you some questions?
  - 후: Mr. Lund, I'm producing a radio documentary about the Marlow sisters, and I'm recording this call for broadcast. May I ask you some questions?

- `game:calls/pete/intro/1/say/ko` · R-36
  - 전: 룬드 씨, 저는 말로 자매에 관한 다큐멘터리를 제작하고 있습니다. 몇 가지 여쭤봐도 될까요?
  - 후: 룬드 씨, 말로 자매에 관한 라디오 다큐멘터리를 만들고 있습니다. 이 통화는 방송용으로 녹음되고 있습니다. 몇 가지 여쭤봐도 될까요?

- `game:puzzles/p7/hints/0/0` · N9
  - 전: Start with the most common letter in English.
  - 후: Start with a letter that appears many times on both sheets.

- `game:puzzles/p7/hints/0/1` · N9
  - 전: 영어에서 가장 흔한 글자부터.
  - 후: 두 종이에 모두 여러 번 나오는 글자부터 봐.

- `game:rooms/landing/hotspots/2/label_en` · N1
  - 전: Hall closet
  - 후: Linen closet

- `game:rooms/landing/hotspots/2/label_ko` · N1
  - 전: 복도 벽장
  - 후: 2층 벽장

- `game:objectives/obj_upstairs/hints/1/0` · N1
  - 전: The hatch needs something long. The hall closet might have it.
  - 후: The hatch needs something long. The linen closet on the landing might have it.

- `game:objectives/obj_upstairs/hints/1/1` · N1
  - 전: 해치에는 긴 물건이 필요해. 복도 벽장에 있을지도 몰라.
  - 후: 해치에는 긴 물건이 필요해. 2층 계단참 벽장에 있을지도 몰라.

- `game:bills/d_phone_bill/rows/4/ko` · 용어 통일 (보안관서)
  - 전: 보안관 사무소 (Sheriff's Dept.)
  - 후: 보안관서 (Sheriff's Dept.)

