# The case board (field notebook). Positions are in the 1056x792 screen; cards are 300x340 images shown at CARD_K.
# links: which claim cards a piece of evidence hangs from. A string is drawn only once both are on the board.
board = {
 "card_k": 0.40, "claim_k": 0.43,
 "claims": {"C1": [36, 300], "C2": [286, 300], "C3": [536, 300], "K1": [800, 300]},
 "cards": {
  "ev_phone_motel":    {"pos": [330, 30],  "rot": -4, "links": ["C1"], "en": "Phone bill, 10/26 19:10", "ko": "전화 요금, 10/26 19:10"},
  "ev_take_care":      {"pos": [446, 40],  "rot": 3,  "links": ["C1", "C2"], "en": "R3: \"tonight\"", "ko": "R3: \"오늘 밤\""},
  "ev_dawn_vs_2340":   {"pos": [562, 26],  "rot": -2, "links": ["C1"], "en": "Dawn? 23:40.", "ko": "새벽? 23:40."},
  "ev_click_water":    {"pos": [678, 42],  "rot": 5,  "links": ["C2"], "en": "Click, water, 01:42", "ko": "딸깍, 물소리, 01:42"},
  "ev_recorder":       {"pos": [794, 28],  "rot": -3, "links": ["C2"], "en": "Rose's recorder", "ko": "로즈의 녹음기"},
  "ev_pete_widow":     {"pos": [910, 44],  "rot": 4,  "links": ["C2"], "en": "1976: the widow", "ko": "1976: 미망인"},
  "ev_pete_photocopy": {"pos": [16, 480],  "rot": 3,  "links": ["C3"], "en": "Pete's photocopy", "ko": "피트의 복사본"},
  "ev_source_helen":   {"pos": [130, 492], "rot": -4, "links": ["C3"], "en": "The friend = Helen", "ko": "친구 = 헬렌"},
  "ev_same_source":    {"pos": [244, 474], "rot": 2,  "links": ["C3"], "en": "Same source, twice", "ko": "같은 출처, 두 번"},
  "ev_genuine":        {"pos": [358, 490], "rot": -3, "links": ["C3"], "en": "1989: the real letter", "ko": "1989: 진짜 편지"},
  "ev_closing":        {"pos": [472, 478], "rot": 4,  "links": ["C3"], "en": "Clinic closed 6/30/90", "ko": "클리닉 폐업 90.6.30"},
  "ev_forgery":        {"pos": [586, 494], "rot": -2, "links": ["C3", "K1"], "en": "FORGED", "ko": "위조"},
  "ev_typewriter":     {"pos": [700, 476], "rot": 3,  "links": ["K1"], "en": "The Royal: e, r, g", "ko": "로열 타자기: e, r, g"},
  "ev_copy_receipt":   {"pos": [814, 492], "rot": -4, "links": ["K1"], "en": "Mill St Copy, 10/24", "ko": "밀 스트리트 복사점, 10/24"},
  "ev_lawyer":         {"pos": [928, 478], "rot": 2,  "links": ["K1"], "en": "The lawyers, 1996", "ko": "변호사들, 1996"},
 },
 "note": [12, 8], "questions_y": 648,
}
