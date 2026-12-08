# Dream 1 (interlude after 3.6): "The Tape Under the Water". The dream is the inside of a tape: a reel lying in a
# black lake like an island, the ribbon unspooled across the water past five stations. Each station is a different
# way of listening. Solving one opens a red lotus (홍련) on the water there; five, and the lake gives up Lily's door.
def D(en, ko, who="narr"): return {"say": {"who": who, "en": en, "ko": ko}}

dream = {
 "title": {"en": "INTERLUDE · THE TAPE UNDER THE WATER", "ko": "막간 · 물 아래의 테이프"},
 "intro": [
  D("I don't remember falling asleep at his desk. I remember the ribbon. It kept coming off the reel, and I kept letting it.",
    "그의 책상에서 잠든 기억은 없다. 기억나는 건 리본뿐이다. 릴에서 자꾸 풀려 나왔고, 나는 자꾸 그냥 두었다."),
  D("Five places along the tape. Something waits at each one, the way a sound waits on a tape: until somebody plays it.",
    "테이프를 따라 다섯 군데. 저마다 뭔가가 기다리고 있다. 소리가 테이프 위에서 기다리듯이. 누가 틀어 줄 때까지."),
 ],
 "back": {"en": "BACK TO THE WATER", "ko": "물 위로"},
 "hint": {"en": "LISTEN AGAIN", "ko": "다시 듣기"},
 "stations": {
  "reverse": {
   "open": [D("The water falls up off the dock. Everything here plays backwards. The counter says three minutes ten.",
              "선착장에서 물이 위로 떨어진다. 여기선 모든 게 거꾸로 재생된다. 카운터는 3분 10초.")],
   "hint": D("Rewind to where the tape caught something it shouldn't have, a minute forty-two. Then play that part backwards, at speed. Not fast. Exactly.",
             "테이프가 잡지 말았어야 할 걸 잡은 곳까지 되감는다. 1분 42초. 그 부분을 거꾸로, 제 속도로. 빠르게 말고. 정확히."),
   "phrase": "LOOK UNDER THE BOATHOUSE",
   "solved": [D("Look under the boathouse.", "보트하우스 밑을 봐.", "rose_ghost"),
              D("Her voice, backwards, at the exact second of the click and the water. Under the boathouse.",
                "그녀의 목소리. 거꾸로. 딸깍 소리와 물소리가 난 바로 그 초에. 보트하우스 밑.")],
   "ui": {"en": ["REWIND ×2", "REWIND", "STOP", "PLAY", "FAST ×2"], "ko": ["되감기 ×2", "되감기", "정지", "재생", "빨리 ×2"]}},
  "splice": {
   "open": [D("Strips of tape float like cut ribbon, words on them in Helen's voice. In the reel there is a gap exactly one sentence long.",
              "잘린 리본처럼 테이프 조각들이 떠 있다. 헬렌의 목소리로 된 단어들. 릴에는 딱 한 문장 길이의 빈 구간이 있다.")],
   "hint": D("Fill the gap exactly, in the order she said it. The dream keeps handing me HER. Measure it before I believe it.",
             "그녀가 말한 순서대로, 빈 구간을 정확히 채운다. 꿈은 자꾸 HER를 내민다. 믿기 전에 길이부터 잴 것."),
   "words": [["I'LL", 14], ["TAKE", 16], ["CARE", 16], ["OF", 8], ["IT", 8], ["TONIGHT", 24], ["HER", 15], ["SHE", 13]],
   "target": ["I'LL", "TAKE", "CARE", "OF", "IT", "TONIGHT"],
   "too_long": D("Too long. It won't go in. I wanted it to.", "너무 길다. 들어가지 않는다. 들어가길 바랐는데."),
   "her": D("HER doesn't fit. It's a breath longer than anything she said.", "HER는 맞지 않는다. 그녀가 한 어떤 말보다 숨 한 번만큼 길다."),
   "wrong_order": D("The gap's full, but the words are in the wrong mouth. That's not the order she said them in.",
                    "빈 구간은 찼는데, 단어들이 엉뚱한 입에 들어가 있다. 그녀가 말한 순서가 아니다."),
   "solved": [D("I'll take care of it tonight.", "오늘 밤 내가 처리할게.", "helen_muffled"),
              D("It. Not her. The tape doesn't care what I want it to say.", "그것. 그녀가 아니라. 테이프는 내가 뭘 듣고 싶은지 신경 쓰지 않는다.")]},
  "breath": {
   "open": [D("A clock under the water, stopped at ten past seven: the call to the motel. It only runs while I hold my breath.",
              "물속의 시계. 7시 10분에 멈춰 있다. 모텔로 건 전화 시각. 내가 숨을 참는 동안에만 간다.")],
   "hint": D("Hold to go under, let go to breathe. Twenty to midnight. Go past it and the lake takes the hours back.",
             "누르고 있으면 가라앉고, 놓으면 숨을 쉰다. 자정 20분 전. 지나치면 호수가 시간을 도로 가져간다."),
   "target": 1420, "start": 1150,
   "over": D("Too far. The lake takes it back, all the way to ten past seven.", "너무 멀리 갔다. 호수가 7시 10분까지 도로 가져간다."),
   "air": D("I have to breathe.", "숨을 쉬어야 한다."),
   "solved": [D("Twenty to midnight. The sheriff's log, not dawn. Four and a half hours between the motel call and the phone call to the sheriff.",
                "자정 20분 전. 새벽이 아니라 보안관 일지의 시각. 모텔 통화와 보안관 신고 사이에 네 시간 반.")]},
  "threads": {
   "open": [D("Pins on a raft, thread knotted between them. Rose's sewing tin, grown large. No thread may cross another.",
              "뗏목 위의 핀들, 그 사이에 엉킨 실. 크게 자라난 로즈의 반짇고리. 실이 서로 교차하면 안 된다.")],
   "hint": D("Drag the pins. Start with the one that holds the most thread, and give it room.",
             "핀을 끈다. 실이 가장 많이 걸린 핀부터. 자리를 넓게 내줄 것."),
   "solved": [D("Untangled, it's a house. Five walls and one window, and the window is lit.",
                "풀고 나니 집이다. 벽 다섯 개와 창 하나. 그리고 그 창엔 불이 켜져 있다.")]},
  "windows": {
   "open": [D("The house on the far shore, upside down in the lake. Touch a window in the water and its neighbours change with it.",
              "건너편 기슭의 집이 호수에 거꾸로 비친다. 물속의 창 하나를 건드리면 이웃한 창들도 같이 바뀐다.")],
   "hint": D("One window should be lit. Hers: top right, from the shore. The water turns everything over.",
             "켜져 있어야 할 창은 하나. 그녀의 창. 기슭에서 보면 오른쪽 위. 물은 모든 걸 뒤집는다."),
   "target": [0, 2],
   "solved": [D("One window. Red, like a recording light.", "창 하나. 녹음 중 표시등처럼 빨갛다.")]},
 },
 "finale": [
  D("Five flowers on black water. The lake opens like a mouth.", "검은 물 위에 꽃 다섯 송이. 호수가 입처럼 벌어진다."),
 ],
 "door": {"en": "LILY: KNOCK", "ko": "릴리: 노크할 것"},
 "knock": [
  D("I knock.", "노크한다."),
  D("Nobody answers. The water is very cold, and it is coming in under the door.", "대답은 없다. 물은 아주 차갑고, 문 밑으로 스며들고 있다."),
 ],
}

seq["dream_1"] = [
  {"black": True}, {"dream": "d1"}, {"black": True},
  {"seq": "ch4_start"},
]
