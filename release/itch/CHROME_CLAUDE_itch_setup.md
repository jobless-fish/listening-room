# itch.io 페이지 설정 지시서: THE LISTENING ROOM

> **사용자 메모**: 크롬의 Claude(Claude in Chrome) 사이드 패널을 열고, 이 파일을 첨부하거나 내용을 통째로 붙여 넣은 뒤
> "이 지시서대로 itch.io 페이지를 설정해 줘"라고 말하세요. 시작하기 전에 itch.io에 로그인해 두세요.
> 업로드할 파일은 내려받은 키트 폴더(`release/itch/`)와 게임 zip에 있습니다.

---

## 0. Claude에게: 역할과 규칙

너는 사용자의 크롬에서 itch.io 개발자 대시보드를 조작해, 게임 **THE LISTENING ROOM**의 페이지를 처음부터 설정한다.
사용자는 이미 itch.io에 로그인해 있다. 사용자와는 **한국어**로 대화한다.

**반드시 지킬 것**
1. **공개하지 않는다.** Visibility는 끝까지 **Draft**로 둔다. Public 전환은 사용자가 직접 확인하고 한다.
2. **계정은 건드리지 않는다.** 계정 설정, 결제·지급(Payment / Payout) 설정, 세금 정보, 비밀번호, 이메일, 연결된 계정은 열거나 바꾸지 않는다.
3. **다른 프로젝트는 건드리지 않는다.** 이 프로젝트 외의 것은 수정하거나 삭제하지 않는다.
4. **값을 지어내지 않는다.** 이 문서에 없는 칸은 기본값 그대로 두고, 꼭 정해야 하면 사용자에게 묻는다.
5. **파일 업로드는 사용자가 한다.** 업로드 버튼(파일 선택 창)에 이르면 멈추고, 어떤 파일을 고를지 아래 표의 파일 이름으로 알려 준 뒤 사용자가 다 골랐다고 말할 때까지 기다린다.
6. 화면이 이 문서와 다르면(메뉴 이름이 바뀌었거나 칸이 없으면) 가장 가까운 항목을 쓰고, 무엇을 대신 했는지 사용자에게 말한다.
7. 단계마다 **Save**를 누르고, 무엇을 했는지 한두 줄로 보고한다. 저장 오류가 나면 오류 문구를 그대로 사용자에게 보여 준다.

---

## 1. 업로드할 파일 (사용자 컴퓨터에 있음)

| 파일 | 어디에 | 비고 |
|---|---|---|
| `TheListeningRoom_v1.0_windows.zip` | Uploads | 게임 (약 82 MB) |
| `cover.png` | Cover image | 1260×1000, 630×500 비율 |
| `screenshots/01_title.jpg` … `19_chapter3_card.jpg` | Screenshots | 번호 순서대로. 15~17(악몽 장면)은 사용자가 원할 때만 |
| `banner.png` | Edit theme → Banner | 1920×540. 너무 크게 보이면 `banner_960.png`(960×270)로 바꾼다 |
| `background_tile.png` | Edit theme → Background | 600×550, 이어 붙여도 이음새가 보이지 않는 타일 |

---

## 2. 새 프로젝트 만들기

itch.io 오른쪽 위 메뉴 → **Dashboard** → **Create new project**.
이미 같은 이름의 Draft 프로젝트가 있으면 새로 만들지 말고 사용자에게 그것을 이어서 고칠지 묻는다.

| 항목 | 값 |
|---|---|
| Title | `THE LISTENING ROOM` |
| Project URL | `the-listening-room` (이미 쓰이고 있으면 사용자에게 다른 주소를 묻는다) |
| Short description or tagline | `The tapes nobody aired. One weekend in an empty house. Two sisters who died at the lake in 1991.` |
| Classification | Games |
| Kind of project | Downloadable |
| Release status | Released |
| Pricing | **$0 or donate**. Suggested donation은 기본값 그대로 둔다 |

### 2-1. Uploads
1. **Upload files**를 누르기 직전에 멈추고, 사용자에게 `TheListeningRoom_v1.0_windows.zip`을 고르라고 말한다.
2. 업로드가 끝나면 그 파일 줄에서 플랫폼 **Windows**에만 체크한다.
3. 파일 이름을 바꿀 수 있으면 표시 이름을 `The Listening Room v1.0 (Windows)`로 한다.

### 2-2. Description (설명)
1. Description 편집기 도구 막대의 **`<>`**(HTML) 버튼을 눌러 HTML 보기로 바꾼다.
2. 안에 있는 내용을 모두 지우고, 아래 **[설명 HTML]** 블록의 내용을 그대로 붙여 넣는다. 블록을 감싼 ``` 줄은 넣지 않는다.
3. 다시 일반 보기로 돌아가지 말고(편집기가 태그를 바꿀 수 있다) 그대로 저장한다. 저장 뒤 페이지 미리보기에서 제목(h2)과 목록이 제대로 보이는지 확인한다.

### 2-3. Details
| 항목 | 값 |
|---|---|
| Genre | Adventure |
| Tags (최대 10개) | `noir`, `mystery`, `horror`, `point-and-click`, `detective`, `investigation`, `atmospheric`, `narrative`, `story-rich`, `korean` |
| AI generation disclosure | **Yes**. 종류는 Graphics, Sound, Text and dialogue, Code에 모두 체크 |
| Community | Comments |
| Visibility & access | **Draft** |

메타데이터 칸(More information / Metadata)이 있으면 다음 값을 넣는다. 없는 칸은 건너뛴다.
- Languages: English, Korean
- Inputs: Mouse, Keyboard
- Accessibility: Subtitles만 체크한다 (그 밖의 항목은 체크하지 않는다)
- Made with: Godot
- Average session: **사용자에게 묻는다** (직접 플레이한 시간)
- 연령·성인 콘텐츠 관련 칸이 있으면 직접 고르지 말고, 무엇이 있는지 사용자에게 보여 주고 고르게 한다.
  (이 게임은 17세 이상 안내를 설명문에 적어 두었다. 성적인 내용은 없다.)

### 2-4. 이미지
1. **Cover image**: 업로드 직전에 멈추고 사용자에게 `cover.png`를 고르라고 말한다. 자르기(crop) 화면이 뜨면 전체가 들어가게 둔다(비율이 이미 맞다).
2. **Screenshots**: 사용자에게 `screenshots/` 폴더의 JPG를 **번호 순서대로** 고르라고 말한다.
   15~17(악몽 장면)을 넣을지 먼저 묻는다. 올린 뒤 순서가 섞였으면 끌어서 01, 02, 03… 순서로 맞춘다.
3. 아래쪽 **Save**를 누른다.

---

## 3. 페이지 꾸미기 (Edit theme)

저장 뒤 **View page**로 페이지를 열면 위쪽 막대에 **Edit theme**가 보인다(대시보드에는 없다).

| 항목 | 값 |
|---|---|
| Banner | 업로드 직전에 멈추고 사용자에게 `banner.png`를 고르게 한다. 올린 뒤 배너가 칼럼보다 크게 넘치거나 흐리게 보이면 `banner_960.png`로 바꾼다 |
| Background image | `background_tile.png`. 반복은 **타일(Repeat / tile)**, 위치는 가운데 위(top center) |
| BG (페이지 배경색) | `#0C0B0A` |
| BG2 (가운데 칼럼 배경색) | `#0C0B0A` |
| Text (글자) | `#F0EBDC` |
| Link (링크) | `#E5484F` |
| Button (버튼) | `#CE121C` (버튼 글자색 칸이 있으면 `#F0EBDC`) |
| Header font (제목 글꼴) | 목록에 **Special Elite**가 있으면 그것, 없으면 **Courier Prime**, 그것도 없으면 다른 타자기체(monospace) |
| Body font (본문 글꼴) | 기본값 그대로 (읽기 쉬운 글꼴) |
| Layout | 두 칸(설명 왼쪽, 스크린샷 오른쪽)이 기본이면 그대로 둔다 |

색 칸은 칸 이름이 조금 달라도 위 역할(배경, 안쪽 칼럼, 글자, 링크, 버튼)에 맞춰 넣는다. **Save theme**를 누른다.

---

## 4. 마무리 확인 후 사용자에게 보고

다음을 확인하고 결과를 한국어로 짧게 보고한다.
1. 페이지에 배너, 설명(영어 뒤에 한국어), 스크린샷이 보인다.
2. 다운로드 버튼 옆에 "Name your own price"(후원) 문구가 보이고, 파일에 Windows 표시가 있다.
3. Visibility가 **Draft**다.
4. Draft 페이지 주소(사용자에게만 보이는 링크)를 알려 준다.

그리고 사용자가 직접 할 일을 다음 순서로 알려 준다.
- 페이지에서 zip을 직접 내려받아 새 폴더에 풀고 실행해 본다. Windows SmartScreen 경고가 뜨면 '추가 정보' → '실행'을 누른다.
- 후원금을 받으려면 계정의 **Payment settings**를 직접 정한다. 이때 세금 정보 입력을 요구할 수 있다.
- 다 괜찮으면 직접 **Visibility & access → Public**으로 바꿔 공개한다.

---

## [설명 HTML]

```html
<p>November 1999. You produce radio documentaries, and the phone rings.<br>
The Marlow house on Lake Road has been sold. On Monday morning everything left inside goes to the dump.<br>
In the living room there is still a box of tapes left by Dana, the producer who took up the same story three years ago and was made to drop it.</p>
<p>In the fall of 1991, the sisters Rose and Lily died at the lake.<br>
The paper called it grief and shame, and everyone agreed.<br>
<strong>So why did someone pay lawyers to keep it that way?</strong></p>
<p>Spend the weekend in the empty house. Listen to what was left on tape. Lay the papers next to it.<br>
What's written down. What isn't.</p>
<h2>Features</h2>
<ul>
<li><strong>Detective work by ear.</strong> Rewind, stop, pull a voice out of the noise, play it backwards.</li>
<li><strong>Find what doesn't match.</strong> Catch the places where the tapes and the papers disagree and pin them to the board.</li>
<li><strong>Ink noir.</strong> Black-and-white ink with a single accent colour.</li>
<li><strong>An old tale, retold.</strong> The Korean classic "Janghwa Hongryeon jeon" (Rose and Lily), moved to 1990s America.</li>
<li>English and Korean (English by default; pick Korean on the title screen), save from the Esc menu plus an autosave at each chapter, volume settings, a reduced-flashing option, subtitles that wait for a click if you like.</li>
<li>Stuck? The notebook (N) has hints that say a little more each time.</li>
</ul>
<h2>Controls</h2>
<p>Mouse. Keys 1-4 (items), N/Tab (notebook), F11 (fullscreen), Esc (menu: save, settings, main menu). The language is chosen on the title screen.<br>
<strong>Best with headphones.</strong></p>
<h2>Content notice (17+)</h2>
<p>Death (two sisters drowned), a death framed as suicide, a forged pregnancy record, violence and cover-up inside a family, ghosts and horror scenes, sudden loud sounds, flashing effects, drinking and smoking, strong language.<br>
If you are sensitive to flashing light, set FLASHING to REDUCED in the settings.</p>
<h2>Install</h2>
<p>Unzip and run <strong>TheListeningRoom.exe</strong>. If Windows says "Windows protected your PC", click "More info", then "Run anyway". It appears because this is an unsigned game made by one person.</p>
<p>The game is free. If you enjoyed it, a donation helps make the next one.</p>
<h2>AI disclosure</h2>
<p>The code, writing and art of this game were made with the help of AI (Anthropic's Claude); the music was made with Suno. Sound effects are from Pixabay. Full credits are in the game (CREDITS) and in LICENSES.txt.</p>
<p>Made by jobless-fish</p>
<hr>
<h2>한국어 안내</h2>
<p>1999년 11월, 라디오 다큐멘터리 프로듀서인 당신에게 전화가 걸려 온다.<br>
레이크 로드의 말로 가(家)가 팔렸다. 월요일 아침이면 집 안에 남은 것은 모두 쓰레기장으로 간다.<br>
그 집 거실에는 3년 전 같은 사건을 취재하다 손을 뗀 프로듀서 다나의 테이프 상자가 아직 남아 있다.</p>
<p>1991년 가을, 로즈와 릴리 자매가 호수에서 죽었다.<br>
신문은 슬픔과 수치심 때문이라고 썼고, 모두가 그 말을 믿었다.<br>
<strong>그렇다면 누군가는 왜 변호사까지 사서 그 이야기를 덮으려 했을까.</strong></p>
<p>주말 동안 빈 집에서 남겨진 테이프를 듣고 서류를 맞춰 보라.<br>
무엇이 적혀 있고, 무엇이 적혀 있지 않은지.</p>
<h3>특징</h3>
<ul>
<li><strong>듣는 추리.</strong> 테이프를 되감고 멈추고, 잡음 속 목소리를 되살리고, 거꾸로 돌려 본다.</li>
<li><strong>어긋남 찾기.</strong> 녹음과 서류가 서로 맞지 않는 곳을 찾아 증거 보드에 붙인다.</li>
<li><strong>잉크 누아르.</strong> 흑백 잉크에 한 가지 강조색만 쓴 화면.</li>
<li><strong>고전을 다시 쓰다.</strong> 한국 고전 「장화홍련전」을 1990년대 미국으로 옮긴 이야기.</li>
<li>영어와 한국어 지원 (기본은 영어, 타이틀 화면에서 한국어 선택), 언제든 Esc 메뉴에서 저장 + 장마다 자동 저장, 음량 설정, 화면 번쩍임 줄이기, 자막 자동 넘김 켬/끔.</li>
<li>막히면 수첩(N)의 힌트가 조금씩 더 자세히 알려 줍니다.</li>
</ul>
<h3>조작</h3>
<p>마우스. 단축키 1~4(아이템), N/Tab(수첩), F11(전체 화면), Esc(메뉴: 저장, 설정, 메인 메뉴로). 언어는 타이틀 화면에서 고릅니다.<br>
<strong>권장: 헤드폰.</strong></p>
<h3>이용 안내 (17세 이상)</h3>
<p>죽음(물에 빠져 죽은 자매), 자살로 꾸며진 사건, 위조된 임신 기록을 둘러싼 이야기, 가족 간의 폭력과 은폐, 유령과 공포 연출, 갑작스러운 큰 소리, 번쩍이는 화면 효과, 음주와 흡연, 욕설이 나옵니다.<br>
빛에 민감하다면 설정에서 '화면 번쩍임'을 '줄임'으로 바꾸세요.</p>
<h3>설치</h3>
<p>압축을 풀고 <strong>TheListeningRoom.exe</strong>를 실행합니다. Windows가 "PC 보호" 창을 띄우면 '추가 정보' → '실행'을 누르세요. 개인이 만든 서명 없는 게임이라 나오는 경고입니다.</p>
<p>이 게임은 무료입니다. 재미있게 하셨다면 후원해 주세요. 다음 작품을 만드는 데 쓰입니다.</p>
<p><strong>AI 사용 고지:</strong> 이 게임의 코드, 글, 그림은 AI(Anthropic의 Claude)의 도움을 받아 만들었고, 음악은 Suno로 만들었습니다. 효과음은 Pixabay에서 가져왔습니다. 자세한 내용은 게임 안 '만든 사람들'과 LICENSES.txt에 있습니다.</p>
<p>만든 사람: jobless-fish</p>
```
