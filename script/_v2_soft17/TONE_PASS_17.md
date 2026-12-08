# 톤 패스 17+ 변경 기록

- 기준: `00_bible.md` 신설 섹션 "Rating and tone (17+)" (국문판 "등급과 톤 (17+)"), `art-brief.md` 0절 "Rating line".
- 백업: `script/_v1_pre17/`, `script_ko/_v1_pre17/` (수정 전 원본, 손대지 않음).
- 바꾸지 않은 것: 플롯, 연표, 단서, 퍼즐 해법, 아이템/핫스팟/플래그/증거 ID, 날짜·숫자, 장 구조, 문서(DOC) 본문, 고정 퍼즐 텍스트(P7 타자 문장, 전화 요금 고지서, 테이프 라벨, 버스 터미널 메시지, 핵심 대사 "I'll take care of it tonight. / She'll be gone by morning.", "On Nine"). 증거 ID·필드 태그 집합이 수정 전과 같음을 스크립트로 확인함.
- 방식: 줄을 늘리지 않고 기존 줄을 고쳐 썼다(행 수 동일). 대부분 한두 문장 덧붙이거나 바꾼 정도라 음성 분량 증가는 작다.
- 국문 사본은 바뀐 줄을 같은 줄 번호로 맞춰 반영했다(영문/국문 변경 줄 수 동일).

## 파일별 변경

| 파일 | 바뀐 줄 | 내용 |
|---|---|---|
| 00_bible.md | 약 21 (신설 섹션 포함) | 인물표 목소리 강화(프로듀서: 세상 물정에 밝고 술을 곁에 둠/훈계 없음, 로즈: 겁날 때만 욕, 릴리: 우는 것보다 서늘한 담담함, 헬렌: 한때 동네의 추문, 험한 말도 조용히, 피트: 술꾼). 톤 규칙 "No gore" 항목 보강. **"Rating and tone (17+)"** 섹션 신설 |
| 01_chapter1 | 9 | NARR·EXAMINE만. 하드보일드 냉소("모두가 동의할 때는 누군가 돈을 받았거나 겁을 먹은 거다") |
| 02_chapter2 | 21 | 피트 룬드 통화 전면 강화(술, 욕, 1976년 연재의 성적 뒷소문은 헬렌에 대해서만), R3 로즈 욕 한 마디, 로즈 유령 C3 대사, 인덱스 카드, NARR 다수 |
| 03_chapter3 | 7 | 위조를 '무기'로 명시하는 NARR, 변호사 편지 냉소, 장 끝 "한잔하겠다" |
| 04_chapter4 | 11 | R2 제이스·로즈 감탄사, 자동응답기(리처드 "몇 잔 했어", 피트의 냄새 맡는 조문), 오카포 부인의 와인 한 잔, NARR |
| 05_chapter5 | 17 | 헬렌 인터뷰 대부분 강화(담배, 남자들, 침대 암시, "호숫가 집의 그 못된 년"), 발견 장면을 절제된 뒷모습으로 서술, 결말 NARR |
| 06_appendix | 1 | call_pete 음향 메모에 "잔 속 얼음 소리" |

## 전후 예시

1. **1장 도입 NARR**
   - 전: The county's version: grief and shame, the older one in trouble, the younger one following her into the lake. Everybody agrees. That is the part I do not like.
   - 후: ... The older one "in trouble", the way small towns say it, ... Everybody agrees. In my experience, when everybody agrees, somebody got paid or somebody got scared.
2. **2장 R3 로즈 (00:58)**
   - 전: Okay. Okay okay okay.
   - 후: Okay. Okay. Shit. Okay.
3. **2장 로즈 유령 (02:05, C3)**
   - 전: A paper with my name. I never... I never...
   - 후: A paper with my name. He believed it before he got to the bottom.
   - (위조 임신을 '부정하는' 대사에서 '아버지에게 쓰인 무기'로 초점을 옮김. 주장 C3 내용은 동일)
4. **2장 피트 [1]**
   - 전: I didn't print it. I printed "shame". Everyone filled in the rest.
   - 후: ... In a town that size you print "shame" and every kitchen table fills in the rest.
5. **2장 피트 [3] 1976년 연재**
   - 전: I wrote that she'd moved it. A jury of one, and the one was me.
   - 후: ... A good-looking widow and a ladder: by Part 3 the town had her in bed with half the volunteer fire department, and I never printed a word to stop it. A jury of one...
6. **3장 타자기 NARR**
   - 전: Somebody sat at this desk and typed a girl into trouble.
   - 후: Somebody sat at this desk and typed a pregnancy onto Rose's name, so that her own father would stop listening to her.
7. **3장 3.4 NARR**
   - 전: She had something. Someone needed her to stop being believed.
   - 후: She had something on somebody. And the fastest way to shut a woman up in a town like this is to make her a scandal. Nobody believes the girl "in trouble". That's what the phrase is for.
8. **4장 R2 후 NARR**
   - 전: A nineteen-year-old on a boathouse phone at midnight. A mother who came down in her coat and said not one word.
   - 후: A nineteen-year-old hosing down a car at midnight, and a man on Nine who wasn't going home. A mother who came down in her coat, took the keys, and said not one word.
9. **5장 헬렌 E6**
   - 전: They were already... I knew.
   - 후: They were already in the reeds. Face down, both of them. Lily still had a fistful of Rose's sleeve. I knew.
10. **5장 헬렌 Layer 2**
    - 전: I had a husband who believed what was put in front of him. I did what a mother does.
    - 후: ... At breakfast, in bed, on paper. I did what a mother does.
11. **5장 마지막 질문**
    - 전: The widow. The stepmother. You people always have a box.
    - 후: The widow. The stepmother. The bitch at the lake house. You people always have a box.
12. **5장 헬렌 등장 지문**
    - 후 추가: Good shoes, lipstick put on in the car. The kind of woman a small town never forgave for being looked at.

## 일부러 부드럽게 둔 것과 이유

- **1장 Dana 테이프 자막, MARK 응답, 문서 3종, 해결 문구, 게이트 메시지, 엔딩 카드:** `godot/data/slice01.json`에 이미 들어가 있는 버티컬 슬라이스 정본이라 손대지 않았다. 바꾸려면 JSON과 함께 고쳐야 한다.
- **모든 DOC 본문(위조 기록, 진짜 편지, 부고, 사고 보고서, 변호사 편지 등):** 단서 텍스트라 동일 유지. 위조 기록의 "Findings: positive. Estimated 8 weeks."도 그대로(임상 문구라 선정성 없음).
- **릴리 유령 대사 전부, 로즈 "Write down what's written down...", 최종 테이프 "Thank you for listening / You told it right":** 자매는 슬픔·증거로만 보여 준다는 원칙. 릴리의 "someone has to tell it right"는 결말에서 인용되므로 고정.
- **헬렌 R2 대사, R3의 헬렌, 자백 클립:** 핵심 증거·S6 내용이라 그대로. 헬렌은 목소리를 높이지 않는다는 설정을 지켜 욕은 마지막 질문 한 번만.
- **가족사진(어린 시절)과 제이스 관련 서술:** 미성년 시절이 걸려 있어 냉소 한 줄 외에 아무것도 더하지 않았다. 제이스는 성인이지만 성적 언급 금지 원칙대로 처리.
- **힌트 문구:** 기능 텍스트라 거의 그대로(4장 힌트의 "A boy's jacket"만 "A young man's jacket"으로; 19세 성인).
- **June Kemp 전화, 결말 epilogue 대부분:** 이미 절제된 톤이 잘 작동해서 유지.

## 사실관계 수정 1건

- 5장 "The Voices" 엔딩 변호사 편지: "two deceased **minors**" → "two deceased **young women**". 자매는 21세·18세 성인이라 원문이 설정과 어긋났고, 미성년 표기는 등급 원칙에도 걸린다. 의도된 변호사의 오기였다면 되돌릴 것.

## 사용자가 판단할 경계선

1. **5장 E6 발견 장면** ("Face down, both of them. Lily still had a fistful of Rose's sleeve."): 해부학 묘사는 없지만 자매 시신을 직접 그린 유일한 줄. 17+ 안이지만 '자매는 슬픔과 증거로만'에 가장 가깝다. 부담되면 "They were already in the reeds." 까지만.
2. **피트의 1976년 뒷소문** ("in bed with half the volunteer fire department")과 **헬렌의 "sleep around in peace"**: 성인 헬렌에 대한 동네의 성적 중상이 명시된다. 허용 범위(성인, 지면 밖)지만 헬렌의 동정 축을 강하게 한다.
3. **헬렌 "At breakfast, in bed, on paper"**, **"Pete liked anything I gave him"**: 헬렌과 피트의 관계를 암시로만 남겼다(플롯 사실로 확정하지 않음). 관계를 원치 않으면 두 번째 문장 삭제.
4. **욕설 강도:** 로즈 "Shit"(국문 "젠장"), 피트 "son of a bitch"(국문 "개자식"), 헬렌 "bitch"(국문 "못된 년"). M 등급 범위이지만, 헬렌의 'never raises her voice' 설정과 맞는지 확인 바람.
5. **3장 "typed a pregnancy onto Rose's name"**: 위조를 무기로서만 말하도록 썼다. '임신'이라는 단어를 NARR에 처음 명시하는 줄이므로 원하면 "typed a scandal onto Rose's name"으로 더 낮출 수 있다.
