# itch.io 올리기 안내 (더 리스닝 룸 1.0)

준비물 (이 폴더와 `build/`)
- `build/TheListeningRoom_v1.0_windows.zip`: 올릴 게임 파일 (exe + README.txt + LICENSES.txt)
- `cover.png`: 커버 이미지 (1260×1000, itch 권장 비율 630×500의 두 배라 고해상도 화면에서도 선명합니다). `cover_630x500.png`는 실제 페이지 크기로 확인하는 용도입니다.
- `screenshots/`: 스크린샷
- `page_ko.md`, `page_en.md`: 페이지 문구. `description.html`: 같은 문구를 영어 뒤 한국어 순서로 묶은 설명란용 HTML
- `banner.png`(1920×540)와 `banner_960.png`(960×270): 페이지 위쪽 배너. `background_tile.png`: 페이지 배경 타일
- `CHROME_CLAUDE_itch_setup.md`: 크롬의 Claude에게 이 설정을 맡길 때 주는 지시서 (파일 선택만 직접 하면 됩니다)

## 1. 프로젝트 만들기
1. itch.io에 로그인하고 오른쪽 위 메뉴에서 **Dashboard**로 들어가 **Create new project**를 누릅니다.
2. 다음처럼 채웁니다.

| 항목 | 값 |
|---|---|
| Title | THE LISTENING ROOM |
| Project URL | 예: `the-listening-room` |
| Short description or tagline | `page_en.md` 또는 `page_ko.md`의 짧은 소개 |
| Classification | Games |
| Kind of project | Downloadable |
| Release status | Released |
| Pricing | **$0 or donate** (권장 후원액은 기본값 $2 그대로 둬도 됩니다. 받는 사람은 "No thanks, just take me to the downloads"를 눌러 무료로 받을 수 있습니다.) |

## 2. 파일 올리기 (Uploads)
1. **Upload files**로 `TheListeningRoom_v1.0_windows.zip`을 올립니다.
2. 올린 파일 옆의 플랫폼에서 **Windows**에 체크합니다.

## 3. 상세 정보 (Details)
- **Description**: 편집기의 `<>`(HTML) 버튼을 누르고 `description.html` 내용을 통째로 붙여 넣습니다 (영어 뒤에 한국어).
- **Genre**: Adventure (또는 Puzzle)
- **Tags** (최대 10개 예시): noir, mystery, horror, point-and-click, detective, investigation, atmospheric, narrative, story-rich, korean
- **AI generation disclosure**: **Yes**로 두고 Graphics, Sound(음악), Text and dialogue, Code에 모두 체크합니다.
  (itch.io는 AI를 쓴 뒤 손으로 고친 경우도 표시하도록 요구합니다.)
- 메타데이터 (있으면): Languages: Korean, English / Inputs: Mouse, Keyboard / Accessibility: Subtitles /
  Made with: Godot / Average session: A few hours (직접 플레이한 시간에 맞게 고르세요)
- **Community**: 댓글(Comments)을 켜 두면 버그 제보를 받기 좋습니다.

## 4. 이미지
- **Cover image**: `cover.png`를 올립니다. 비율이 630×500과 같아서 잘리지 않습니다.
- **Screenshots**: `screenshots/` 안의 영어판 19장 (1584×1188 JPG, 아트워크 위주). 번호 순서대로 올리기를 권합니다.
  itch 페이지 옆에는 앞의 몇 장만 크게 보이므로 01~08이 가장 중요합니다.
  01 타이틀 · 02 집 · 03 현관 · 04 2층 복도(대사) · 05 다락방 · 06 바느질 통 쪽지 · 07 가족사진 · 08 릴리의 방
  09 서재 · 10 밤의 선착장 · 11 보트하우스 · 12 부엌 · 13 흰 차 · 14 워크맨 · 15~17 악몽 장면 · 18~19 장 카드
  공포 장면을 빼고 싶다면 15~17은 올리지 않아도 됩니다. (원본 PNG는 따로 보낸 묶음 zip에 있습니다.)
- **Edit theme** (페이지를 연 상태에서 위쪽 막대에 나옵니다):
  - Banner: `banner.png` (크게 넘쳐 보이면 `banner_960.png`)
  - Background: `background_tile.png`, 반복은 타일
  - 색: 배경과 가운데 칼럼 `#0C0B0A`, 글자 `#F0EBDC`, 링크 `#E5484F`, 버튼 `#CE121C`
  - 제목 글꼴: Special Elite (없으면 Courier Prime)

## 5. 공개 전 확인
1. **Visibility & access**를 먼저 **Draft**로 두고 저장합니다.
2. 페이지 미리보기에서 zip을 직접 받아 다른 폴더에 풀고 실행해 봅니다.
   (처음 실행하면 Windows SmartScreen 경고가 뜰 수 있습니다: '추가 정보' → '실행')
3. 문제가 없으면 **Public**으로 바꿔 공개합니다.

## 6. 공개 뒤
- 버전을 고칠 때는 같은 페이지에서 zip을 새 파일로 바꾸거나, butler(itch.io 업로드 도구)로 올립니다.
- 후원금을 실제로 받으려면 계정 설정의 **Payment settings**에서 받는 방식(PayPal·Stripe로 바로 받기, 또는 itch.io가 모아 두었다가 지급)을 정해야 합니다. 이때 세금 정보 입력(tax interview)을 요구할 수 있습니다.
