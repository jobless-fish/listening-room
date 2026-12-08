# Appendix: Assets, Flags, Hints, UI Text

## A. Audio asset list (record or source these)

All voice is **distorted fragments**. Every line is also a subtitle. Placeholder first, final later.

| ID | Used in | Content | Length | Notes |
|---|---|---|---|---|
| tape_dana_01 | Ch1 (P1) | Dana's narration (12 cues) | 2:30 | Hidden: click+water at 01:42. Decoy: creak at 00:58. Gate at 02:00. |
| tape_dana_02 | Ch4 (P8) | Dana + Mrs. Okafor, 5 lines | 1:00 | Church-hall room tone |
| tape_r3 | Ch2 (P4) | Rose's hallway recording (restored), then Rose (ghost) 6 fragments | 2:40 | Warped source; speed and hiss controls |
| tape_r2 | Ch4 | Boathouse, Oct 18: Rose, Jace, Helen | 3:02 | Clean; strong ambience |
| tape_lily_walkman | Ch4 | 3 songs (royalty-free placeholders), then Lily (ghost) 6 fragments | 5:00 | Songs are cheap-sounding; replace with licensed or original music |
| tape_answering_machine | Ch4 (P10) | 3 messages | 1:00 | Machine voice for stamps |
| call_pete | Ch2 | Pete Lund on the phone, 4 answers + open/close | 4:00 | Phone filter; ice in a glass |
| interview_helen | Ch5 | Helen, the study, ~40 lines | 8:00 | Quiet; no raised voice; profanity delivered flat |
| broadcast_final | Ch5 | The producer's on-air voice, plus segment audio | 2:00 | Radio compression |
| sfx_room | everywhere | Room tones for 10 spaces, door creaks, water, wind | n/a | Hiss + breath-fog on ghost fragments |

## B. Documents (all text is in the chapter files)

| ID | Chapter | Fields |
|---|---|---|
| d_note_dana | 1 | none |
| d_series_1976 | 1 | source |
| d_story_1991 | 1 | found_dawn, source |
| d_blotter | 1 | call_2340 |
| d_phone_bill | 2 | bus_call, motel_call |
| d_forged | 3 | visit_date, signature, copy_border |
| d_genuine | 3 | signature |
| d_clinic_closing | 3 | closing_date |
| d_copy_receipt | 3 | none |
| d_lawyer_letter | 3 | none |
| d_bus_stub | 4 | none |
| d_almanac | 4 | moonrise |
| d_body_shop | 5 | headlight, cash_hale |
| d_obit | 5 | none |
| d_county_report | 5 | road, lens |

## C. Flags and evidence ids

| Flag | Set by |
|---|---|
| contradiction_dawn | P2 (required) |
| answering_machine_seen | Ch1 hall |
| ch1_done .. ch4_done | end of each chapter |
| k1_forgery | P6 |
| k1b_typewriter | P7 |
| c1_verified | P5 |
| bus_question_open | P5 side finding |
| pete_called | Ch2 phone call |
| r2_heard | Ch4 |
| k4_bus | P10 |
| k2_arrival | P8 |
| k3_road | P11 |
| interview_open_level (0..4) | P12 |
| admission_clip | P12 (openness ≥ 4) |
| interview_reply | P12 final question |
| ending_full / ending_tidy / ending_voices | P13 |
| named_jace | P13 prompt |

| Evidence id | Title (as shown on the board) |
|---|---|
| ev_click_water | Click and water on the tape, 01:42 (not in the transcript) |
| ev_dawn_vs_2340 | Helen said dawn; the sheriff's log says 23:40 |
| ev_same_source | Both articles cite "a close family friend" |
| ev_recorder | Rose's recorder, hidden in her mother's tin |
| ev_take_care | "I'll take care of it tonight. She'll be gone by morning." |
| ev_phone_motel | Helen's 19:10 call to the Lakeview Motor Inn |
| ev_pete_photocopy | Helen gave Pete a photocopy of a clinic record |
| ev_source_helen | "A close family friend" was Helen herself |
| ev_pete_widow | The 1976 series; cleared in three weeks, printed on page nine |
| ev_forgery | The clinic record is a forgery |
| ev_typewriter | The forgery was typed on the study typewriter |
| ev_copy_receipt | Mill Street Copy, Oct 24, 1991, 4:12 PM |
| ev_lily_sketch | Lily's sketch: a car with a crumpled front end, Oct 19 |
| ev_keys | Jace's keys (one opens the study drawer) |
| ev_bus_stub | An unpunched ticket for R. Marlow, 9:15 PM |
| ev_almanac | Moonrise 8:05 PM, Sat Oct 26 |
| ev_r2 / ev_r2_content | Rose's boathouse tape, Oct 18 |
| ev_take_care_resolved | "Take care of it" meant the bus |
| ev_timeline | Helen reached the dock after 21:42 and waited until 23:40 |
| ev_road | The car on County Road 9 |

## D. Hint system

The notebook gives hints in **three tiers**: nudge, clue, solution. Each tier appears after a short wait (45 seconds) or a click. The solution tier is optional and costs nothing; there is no score. Hints for each puzzle are written under that puzzle in the chapter files.

## E. Notebook (the producer's UI)

Claims are entered automatically when a ghost says them:

| Claim | Status at the end |
|---|---|
| C1 Helen was on the phone that night | Verified (P5) |
| C2 Helen sent Rose to the lake | False as stated; true in a way Rose couldn't know (P10) |
| C3 They put a paper in front of Dad | Verified (P6): the forged record |
| C4 Helen was on the dock when they went in | False (P8) |
| C5 The hall clock struck nine | Accepted as the time anchor |
| C6 The moon was on Helen's face | Consistent (moonrise 20:05); corroborates Lily, proves nothing alone |
| C7 There was a car on the road | Verified (P11) |

## F. UI strings (English)

| Where | Text |
|---|---|
| Deck | PLAY, STOP, REW, FF, MARK |
| Board | EVIDENCE BOARD, FLAG CONTRADICTION |
| Wrong pair | Those two don't contradict each other. Not that I can see. |
| Duplicate | Already flagged. |
| Empty selection | Select two passages first. |
| Gate | The tape won't go further. Dana stopped here. I should go through her box first. |
| Hint, tier 1 | A small nudge. |
| Hint, tier 2 | A clearer clue. |
| Hint, tier 3 | The answer. |
| Chapter card | CHAPTER n: TITLE (white on black, 2 s) |
| End | THE LISTENING ROOM |

## G. Length check

| Chapter | Puzzles | Estimated play time |
|---|---|---|
| 1 | P1, P2 | 15 to 20 min (the vertical slice) |
| 2 | P3, P4, P5 + Pete's call | 30 to 35 min |
| 3 | P6, P7 | 20 to 25 min |
| 4 | P9, P10, P8 + tapes | 35 to 40 min |
| 5 | P11, P12, P13 + epilogue | 30 to 35 min |
| **Total** | 13 | **about 2.5 to 3 hours** (the top of the target range) |

Cut first if behind: P9's garage decoy, P7's copy-shop receipt, the optional bonus links in P11, S8 (Pete's segment).
