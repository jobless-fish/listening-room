# THE LISTENING ROOM — 인물 관계도 (참고용, 게임 미포함)

```mermaid
flowchart LR
  %% ───────── 1991 · 호숫가 집 ─────────
  subgraph HOUSE["1991 · 호숫가 집 (말로-헤일 가족)"]
    direction TB
    RICHARD["리처드 말로<br/>아버지 · 1981년 상처<br/>위조 기록을 믿음<br/>1997 뇌졸중, 요양 중"]
    ANNE["앤 말로<br/>친모 · 1981 사망"]
    HELEN["헬렌 헤일<br/>계모 · 40대<br/>첫 남편 프랭크(1975 사망)<br/>말로 성을 쓰지 않음"]
    JACE["제이스 헤일<br/>헬렌의 아들 · 19<br/>화면에 나오지 않음"]
    ROSE["로즈 말로<br/>언니 · 21 · 학생 기자<br/>† 10/26 21:04"]
    LILY["릴리 말로<br/>동생 · 18 · 그림<br/>† 10/26 ~21:10"]
  end

  ANNE ---|부부| RICHARD
  RICHARD ===|1983 재혼| HELEN
  ANNE -.->|친딸| ROSE
  ANNE -.->|친딸| LILY
  HELEN -.->|아들| JACE
  ROSE ---|자매| LILY

  HELEN -->|진료 기록 위조<br/>버스로 데이턴에 보내려 함| ROSE
  HELEN -->|뺑소니 은폐<br/>'한마디도 하지 마'| JACE
  HELEN -->|위조 기록을 보여 줌| RICHARD
  JACE -->|터미널 대신 보트하우스로<br/>선착장 말다툼 · 밀었는지 불명| ROSE
  ROSE -->|R2 테이프로 녹음<br/>월요일 보안관에게 갈 예정| JACE
  LILY -->|창가에서 목격<br/>뒤따라 물에 들어감| ROSE
  LILY -.->|스케치 10/19 · 10/26| JACE

  %% ───────── 도로 사건 ─────────
  subgraph ROAD["10/18 · 카운티 로드 9번"]
    direction TB
    KEMP["월터 켐프 · 54<br/>초등학교 관리인<br/>자전거 · 뺑소니 사망"]
    JUNE["준 켐프<br/>켐프의 딸"]
    DALE["데일 자동차 정비소<br/>현금 $412"]
  end
  JACE ==>|음주운전으로 치고 달아남| KEMP
  KEMP -.->|딸| JUNE
  HELEN -->|우측 헤드라이트 수리비 현금 지불| DALE

  %% ───────── 동네 ─────────
  subgraph TOWN["동네"]
    direction TB
    PETE["피트 룬드<br/>카운티 쿠리어 기자<br/>1976 '미망인' 연재<br/>1991 '새벽' 기사"]
    OKAFOR["오카포 부인<br/>교회 친구 · 포틀럭 증인"]
    VOSS["보스 씨<br/>관리인 · 집을 지켜봄"]
    CAROL["캐롤 이모<br/>데이턴"]
    LAWYER["휘트콤 & 프라이어<br/>헬렌의 변호사"]
  end
  HELEN <-->|그 주 관계 · 기사의 '가까운 가족의 친구'| PETE
  OKAFOR -.->|21:30 떠났다고 증언| HELEN
  VOSS -.->|불빛을 알림| HELEN
  HELEN -.->|로즈를 보내려던 곳| CAROL
  LAWYER -.->|대리| HELEN

  %% ───────── 1996–1999 · 조사 ─────────
  subgraph NOW["1996–1999 · 조사"]
    direction TB
    PRODUCER["프로듀서 (나)<br/>1999 · 라디오 다큐<br/>'적힌 것. 적히지 않은 것.'"]
    DANA["다나 오르티즈<br/>1996 취재 · 변호사 편지로 중단<br/>테이프와 상자"]
    BETH["베스<br/>리처드의 조카<br/>위임권 · 집 열쇠"]
  end
  BETH -->|집 열쇠| PRODUCER
  DANA -->|상자 · 테이프 1·2 · 검시관 메모| PRODUCER
  LAWYER -->|항의 편지 → 중단| DANA
  PRODUCER -->|전화| PETE
  PRODUCER -->|인터뷰 · 방송| HELEN
  JUNE -.->|방송 후 전화 · 전체 진실 엔딩| PRODUCER
  ROSE -.->|유령 · 테이프| PRODUCER
  LILY -.->|유령 · 워크맨| PRODUCER

  classDef dead fill:#1a1a1a,stroke:#c8202a,color:#efe9d8;
  classDef family fill:#efe9d8,stroke:#0d0c0b,color:#0d0c0b;
  classDef red fill:#c8202a,stroke:#0d0c0b,color:#efe9d8;
  class ROSE,LILY,KEMP,ANNE dead;
  class RICHARD,JACE family;
  class HELEN red;
```

**읽는 법**
- 굵은 선(`==`): 결혼, 직접적인 가해
- 실선 화살표: 행동, 은폐
- 점선: 혈연, 증언, 간접적인 관계
- 검은 칸(붉은 테두리): 사망자 / 붉은 칸: 헬렌

**원작 대응**

| 원작 | 이 작품 |
|---|---|
| 장화 | 로즈 |
| 홍련 | 릴리 |
| 배 좌수 | 리처드 |
| 허씨 | 헬렌 |
| 장쇠 | 제이스 |
| 원혼을 듣는 부사 | 프로듀서 |
