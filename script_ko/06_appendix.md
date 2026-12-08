# 부록: 에셋, 플래그, 힌트, UI 텍스트 (Appendix: Assets, Flags, Hints, UI Text)

## A. 오디오 에셋 목록 (녹음하거나 확보할 것)

모든 음성은 **왜곡된 조각**이다. 모든 대사는 자막으로도 표시된다. 먼저 임시본, 나중에 최종본.

| ID | 사용처 | 내용 | 길이 | 비고 |
|---|---|---|---|---|
| tape_dana_01 | 1장 (P1) | 다나의 내레이션 (12개 큐) | 1:22 | 숨김: 00:49에 딸깍 소리와 물소리. 미끼: 00:29~00:31에 문이 삐걱이다 쾅 닫힘. 관문은 01:00. |
| tape_dana_02 | 4장 (P8) | 다나 + 오카포 부인, 5개 대사 | 1:00 | 교회 강당의 룸 톤 |
| tape_r3 | 2장 (P4) | 로즈의 복도 녹음(복원본), 이어서 로즈(유령) 6개 조각 | 2:40 | 변형된 원본; 속도와 히스 조절 기능 |
| tape_r2 | 4장 | 보트하우스, 10월 18일: 로즈, 제이스, 헬렌 | 3:02 | 깨끗함; 강한 앰비언스 |
| tape_lily_walkman | 4장 | 노래 3곡(무료 이용 가능한 임시 음원), 이어서 릴리(유령) 6개 조각 | 5:00 | 노래는 싸구려처럼 들림; 라이선스 음악이나 자체 제작 음악으로 교체 |
| tape_answering_machine | 4장 (P10) | 메시지 3건 | 1:00 | 타임스탬프용 기계 음성 |
| call_pete | 2장 | 전화 속 피트 룬드, 4개 답변 + 시작/마무리 | 4:00 | 전화 필터; 잔 속 얼음 소리 |
| interview_helen | 5장 | 헬렌, 서재, 약 40개 대사 | 8:00 | 조용함; 언성을 높이지 않음; 욕설도 평평하게 |
| broadcast_final | 5장 | 프로듀서의 방송 음성, 세그먼트 오디오 포함 | 2:00 | 라디오 압축 |
| sfx_room | 전 구역 | 10개 공간의 룸 톤, 문 삐걱거림, 물, 바람 | 해당 없음 | 유령 조각에는 히스 + 입김 효과 |

## B. 문서 (모든 텍스트는 각 장 파일에 있음)

| ID | 장 | 필드 |
|---|---|---|
| d_note_dana | 1 | 없음 |
| d_series_1976 | 1 | source |
| d_story_1991 | 1 | found_dawn, source |
| d_blotter | 1 | call_2340 |
| d_phone_bill | 2 | bus_call, motel_call |
| d_forged | 3 | visit_date, signature, copy_border |
| d_genuine | 3 | signature |
| d_clinic_closing | 3 | closing_date |
| d_copy_receipt | 3 | 없음 |
| d_lawyer_letter | 3 | 없음 |
| d_bus_stub | 4 | 없음 |
| d_almanac | 4 | moonrise |
| d_body_shop | 5 | headlight, cash_hale |
| d_obit | 5 | 없음 |
| d_county_report | 5 | road, lens |

## C. 플래그와 증거 ID

| 플래그 | 설정 시점 |
|---|---|
| contradiction_dawn | P2 (필수) |
| answering_machine_seen | 1장 복도 |
| ch1_done .. ch4_done | 각 장 종료 시 |
| k1_forgery | P6 |
| k1b_typewriter | P7 |
| c1_verified | P5 |
| bus_question_open | P5 부수 발견 |
| pete_called | 2장 전화 통화 |
| r2_heard | 4장 |
| k4_bus | P10 |
| k2_arrival | P8 |
| k3_road | P11 |
| interview_open_level (0..4) | P12 |
| admission_clip | P12 (개방도 ≥ 4) |
| interview_reply | P12 마지막 질문 |
| ending_full / ending_tidy / ending_voices | P13 |
| named_jace | P13 확인창 |

| 증거 ID | 제목 (보드에 표시되는 대로) |
|---|---|
| ev_click_water | 테이프의 딸깍 소리와 물소리, 00:49 (녹취록에는 없음) |
| ev_dawn_vs_2340 | 헬렌은 새벽이라고 했다; 보안관서 일지에는 23:40 |
| ev_same_source | 두 기사 모두 "가까운 가족의 친구"를 인용 |
| ev_recorder | 로즈의 녹음기, 어머니의 양철통에 숨겨져 있었다 |
| ev_take_care | "오늘 밤 내가 처리할게. 아침이면 그 애는 없을 거야." |
| ev_phone_motel | 헬렌이 19:10에 레이크뷰 모터 인(Lakeview Motor Inn)에 건 전화 |
| ev_pete_photocopy | 헬렌이 피트에게 진료소 기록의 복사본을 건넸다 |
| ev_source_helen | "가까운 가족의 친구"는 헬렌 본인이었다 |
| ev_pete_widow | 1976년 시리즈; 3주 만에 무혐의, 9면에 게재 |
| ev_forgery | 진료소 기록은 위조다 |
| ev_typewriter | 위조문은 서재의 타자기로 쳤다 |
| ev_copy_receipt | 밀 스트리트 복사점(Mill Street Copy), 1991년 10월 24일, 오후 4:12 |
| ev_lily_sketch | 릴리의 스케치: 앞부분이 찌그러진 자동차, 10월 19일 |
| ev_keys | 제이스의 열쇠(하나는 서재 서랍을 연다) |
| ev_bus_stub | R. 말로 앞으로 된, 펀치되지 않은 승차권, 오후 9:15 |
| ev_almanac | 월출 오후 10:50, 10월 26일 |
| ev_r2 / ev_r2_content | 로즈의 보트하우스 테이프, 10월 18일 |
| ev_take_care_resolved | "처리한다"는 버스를 뜻했다 |
| ev_timeline | 헬렌은 21:42 이후 선착장에 도착해 23:40까지 기다렸다 |
| ev_road | 카운티 로드 9번 도로의 자동차 |

## D. 힌트 시스템

수첩은 **세 단계**로 힌트를 준다: 살짝 알려주기(nudge), 단서(clue), 해답(solution). 각 단계는 짧은 대기(45초) 또는 클릭 후에 나타난다. 해답 단계는 선택 사항이며 아무 대가가 없다; 점수는 없다. 각 퍼즐의 힌트는 장 파일의 해당 퍼즐 아래에 적혀 있다.

## E. 수첩 (프로듀서의 UI)

주장은 유령이 말하면 자동으로 기입된다:

| 주장 | 최종 상태 |
|---|---|
| C1 헬렌은 그날 밤 전화 중이었다 | 검증됨 (P5) |
| C2 헬렌이 로즈를 호수로 보냈다 | 표현 그대로는 거짓; 로즈가 알 수 없었던 방식으로는 참 (P10) |
| C3 사람들이 아빠 앞에 종이 한 장을 들이밀었다 | 검증됨 (P6): 위조된 기록 |
| C4 그들이 물에 들어갔을 때 헬렌은 선착장에 있었다 | 거짓 (P8) |
| C5 복도 시계가 아홉 시를 쳤다 | 시간의 기준점으로 인정 |
| C6 달빛이 헬렌의 얼굴에 비치고 있었다 | 검증됨 (월출 22:50); 헬렌이 기다렸음을 시사 |
| C7 도로에 자동차가 있었다 | 검증됨 (P11) |

## F. UI 문자열 (영어)

| 위치 | 텍스트 |
|---|---|
| 덱 | PLAY, STOP, REW, FF, MARK |
| 보드 | EVIDENCE BOARD, FLAG CONTRADICTION |
| 잘못된 짝 | Those two don't contradict each other. Not that I can see. |
| 중복 | Already flagged. |
| 선택 없음 | Select two passages first. |
| 관문 | The tape won't go further. Dana stopped here. I should go through her box first. |
| 힌트, 1단계 | A small nudge. |
| 힌트, 2단계 | A clearer clue. |
| 힌트, 3단계 | The answer. |
| 장 카드 | CHAPTER n: TITLE (검은 바탕에 흰 글씨, 2초) |
| 엔딩 | THE LISTENING ROOM |

## G. 분량 점검

| 장 | 퍼즐 | 예상 플레이 시간 |
|---|---|---|
| 1 | P1, P2 | 15~20분 (버티컬 슬라이스) |
| 2 | P3, P4, P5 + 피트의 전화 | 30~35분 |
| 3 | P6, P7 | 20~25분 |
| 4 | P9, P10, P8 + 테이프 | 35~40분 |
| 5 | P11, P12, P13 + 에필로그 | 30~35분 |
| **합계** | 13 | **약 2.5~3시간** (목표 범위의 상단) |

일정이 늦어지면 먼저 잘라낼 것: P9의 차고 미끼, P7의 복사점 영수증, P11의 선택적 보너스 연결, S8(피트의 세그먼트).
