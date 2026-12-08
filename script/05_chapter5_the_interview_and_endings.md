# Chapter 5: The Hearing

**Place:** the study, the living room (desk scene).
**Time:** Sunday.
**Puzzles:** P11 (the road), P12 (the interview), P13 (the broadcast edit).
**Goal:** pay everything off. The final choice answers the stepmother's line.

---

## 5.1 The drawer

*Sunday morning. Gray light. In the study, the producer puts the brass key from Jace's jacket into the small lock. It turns.*

**EXAMINE (opened drawer):** Folded papers. A rubber-banded stack of receipts, a letter opener, a yellowed clipping. Under it all, a spare typewriter ribbon in a paper envelope.
NARR: The drawer she locked, and the jacket her son left behind. Eight years, and nobody ever put the two together. Nobody wanted to.

**DOC d_body_shop**
> DALE'S AUTO BODY
> Oct 21, 1991
> Customer: H. HALE
> 1989 Ford Escort (white): front fender, **right headlight assembly** **[F:headlight]**, paint touch-up
> Total: $412.00   **PAID IN FULL: CASH**   **[F:cash_hale]**

**DOC d_obit (clipping, kept folded)**
> COUNTY COURIER, October 22, 1991
> Walter Kemp, 54, a custodian at Ridge Elementary for twenty-two years, was killed Friday night while riding his bicycle on County Road 9. Sheriff's deputies are asking for any information about the driver.
> He is survived by a daughter, June.

*Dana's box second layer unlocks: **DOC d_county_report**.*

**DOC d_county_report**
> COUNTY SHERIFF'S DEPT. INCIDENT REPORT #91-1042
> Fatal bicycle collision. **County Road 9** near Lake Road **[F:road]**. Approx. 23:15, Friday Oct 18, 1991.
> Victim: Walter Kemp, 54.
> Evidence recovered: fragments of a **right headlight lens** **[F:lens]**, white paint transfer, tire marks.
> Vehicle not identified. **Status: open.**

## 5.2 P11: The road

**Setup:** the evidence board with four sources: the **county report**, the **body-shop receipt**, **R2** (the player replays the key line), and (optional) **Lily's sketch**.

**Required links (any order):**
1. **report: right headlight lens** with **receipt: right headlight assembly**: a white Escort lost a right headlight in the same week.
2. **report: County Road 9** with **R2 line: "On Nine"** *(R2 is added as a tape field the player selects after replaying 01:30)*.

**Bonus link:** **Lily's sketch** (Oct 19: dark headlight, crumpled front) with the receipt. *(ev_lily_sketch)*
**Bonus link:** **cash_hale** with the obituary: *Helen read about the man and paid cash anyway.*

**Resolution (K3):**
> "A man on a bicycle, thrown into the ditch and left there. A white car with a broken headlight. Three days later, a woman paid four hundred and twelve dollars in cash to fix it. And a girl with a tape recorder on the boathouse dock, who knew."
> *(NARR:)* That's the motive. Not shame. Shame was the cover story. The road.
*FLAG: k3_road. Evidence: ev_road. **Interview unlocked.***

**Hints:**
1. "What does the county report say about the car?"
2. "Dale's Auto Body fixed a headlight. Which one, and for whom?"
3. "Rose's tape says 'On Nine.' Which road did the report mention?"

## 5.3 Dusk

*Late afternoon. Gravel. A truck backs out of the drive: Mr. Voss, with a small wave. Then, half an hour later, a different set of headlights. A car door. Steps on the porch. The knock is polite.*

NARR: I didn't call her. I didn't write to her lawyer. I think somebody saw a light in this house.
NARR: I can let her in, or I can let her stand on the porch. She's stood in the cold before.

*The producer opens the door. Helen Hale is in her fifties, in a gray wool coat, hands folded, composed. Good shoes, lipstick put on in the car. The kind of woman a small town never forgave for being looked at. Good perfume, and under it something chemical: the pills. She does not look at the producer. She looks past, at the hall, at the answering machine.*

**HELEN:** You've plugged that in.
**HELEN:** I have a lawyer who tells me not to speak to you. I have a conscience that doesn't. May I smoke? (a beat) No. Of course not. May I sit?

*The study. She sits in Richard's chair. She looks at the typewriter for a long moment.*

## 5.4 P12: The interview

**Setup:** the **interview board**. The player holds the recorder.

### Opening choice

> **[A]** "I'll leave the recorder running."  *(openness +0)*
> **[B]** "I'll put it on the desk where you can see it."  *(openness +1; she notices.)*

**If [B]:** HELEN: You could have hidden it. (a beat) Thank you.
**If [A]:** HELEN: Of course you will. You people always do. (a beat) Go on.

### The rule

The board lists the **evidence** the player holds. Each is presented one at a time. The player may also **just talk** (menu below). Helen has three layers:

| Layer | What she says | Opens when |
|---|---|---|
| 1. The story she tells | The grief-and-shame story | Always |
| 2. The story she believes | Her self-justification | Openness ≥ 2 |
| 3. The story she knows | The road, her son, the choice | Openness ≥ 3 |

**Openness** starts at 0. It rises by presenting evidence **in a respectful order** (below). Presenting a Layer-3 item before openness ≥ 3 is a **misstep**: the first time, she says "Not like that." and openness drops by 1. The second misstep ends the interview ("We're done.").

### Evidence menu

| ID | Evidence | Requires | Effect |
|---|---|---|---|
| **E1** | The forged clinic record (K1) | none | openness +1 |
| **E2** | The typewriter match | E1 | no change; she admits typing it |
| **E3** | "Dawn" vs 23:40 (K2 a) | E1 | openness +1 |
| **E6** | The timeline: two hours on the dock (K2 b) | E3 | openness +1 |
| **E5** | The receipt and the county report (K3) | openness ≥ 3 | Layer 3 |
| **E4** | Rose's tape from the boathouse (R2) | openness ≥ 3 | Layer 3 |

Out-of-order presentation of E2 / E3 / E6 gets a neutral deflection ("Typewriters are common," "I called when I could," etc.) with no penalty.

### The dialogue

**Layer 1: the story she tells (always available, as she settles in)**

HELEN: Rose was a troubled girl. She got herself pregnant, she was ashamed, and the lake took her. Lily went after her. That is what happened. That is what Pete wrote.
PRODUCER: *(options)* **[Ask about Rose]** / **[Ask about Jace]** / **[Say nothing, let her go on]**

*(Ask about Rose.)* HELEN: She was clever. Cleverer than I was comfortable with. She recorded everything. The house was never private. You couldn't pour a drink or have a fight with your husband without it ending up on a cassette.
*(Ask about Jace.)* HELEN: My son is a private man. He lives far away. We do not speak. He sends a card at Christmas with no return address. He drank; I'm told he's stopped. I'm told a lot of things. *(Her hands tighten, once.)*
*(Let her go on.)* HELEN: People need a story to survive a thing like this. I gave them a simple one. A town will swallow anything simple.

**E1: The forged record**

HELEN: *(goes quiet. Reads it. Puts it down.)* Where did you find that?
PRODUCER: The clinic closed in June of 1990.
HELEN: I know when the clinic closed. *(A pause.)* Anyone could have checked. Nobody did. Do you know why? Because it was a sad story, and nobody checks a sad story. Least of all a man. Show a man his daughter's name next to the word pregnant and he stops reading. Richard read it twice and never once looked at the date.
*(openness +1)*

**E2: The typewriter** *(requires E1)*

HELEN: Richard's Royal. He typed his invoices on it. *(She looks at the machine.)* I typed it. In this chair. I want you to know I typed it slowly.

**E3: "Dawn" vs 23:40** *(requires E1)*

HELEN: "At dawn." Pete asked me when I found them and I said dawn, because it sounded like waking. Pete liked it. Pete liked anything I gave him. I gave him a great deal that week; you'll have worked out what. He wrote "dawn". *(A pause.)* I called when I could.
*(openness +1)*

**E6: The timeline** *(requires E3)*

PRODUCER: Rose's watch stopped at four minutes past nine. You left the church at nine-thirty. The sheriff's log has your call at twenty to twelve. Nearly two hours. And Lily says the moon was on your face.
HELEN: ...Lily said that?
PRODUCER: On a tape.
HELEN: *(very quietly)* I stood there. I counted the minutes. I thought, if I call, the sheriff comes, and the sheriff asks where Jace is. *(She closes her eyes.)* They were already in the reeds. Face down, both of them. Lily still had a fistful of Rose's sleeve. When I turned Rose over her mouth was full of weed and her lips were blue. I knew. I knew when I came down the path. *(A pause.)* I took one of my pills. Then I stood there till the moon came up.
*(openness +1)*

**Layer 2: the story she believes (when openness ≥ 2, she volunteers)**

HELEN: I have told myself for eight years that I was protecting a family. I had one son and two stepdaughters who didn't want me. I had a husband who believed what was put in front of him, and couldn't do much else by then. Not at the bank, not in bed. I did what a mother does.
PRODUCER: *(options)* **[Ask what she was protecting]** / **[Ask about the bus]**

*(Ask what she was protecting.)* HELEN: I had already lost one husband to a headline. I had read what you people write. Pete Lund had a box ready for me in 1976, the widow, and he kept it in a drawer for fifteen years. In seventy-six they had me pushing Frank off that ladder so I could f[censor]uc[/censor]k the fire department in peace. I knew what the next box would be.
*(Ask about the bus.)* HELEN: It was meant to be Dayton. Carol's. Rose would have been angry for a year and then she'd have gone back to school. That's all I wanted. *(She looks at her hands.)* I wanted her out of the room where my son could be ruined. Out of the house, out of the county, out of earshot.

**Layer 3: the story she knows (requires openness ≥ 3)**

**E5: Receipt + county report**

HELEN: Jace had been drinking since four. He came home with that man's hair in the grille, and I held the flashlight while he scrubbed. Walter Kemp had a daughter. June. I read it in the paper over coffee, every word, the way you read about a stranger. *(A pause.)* I paid cash for the fender. Dale asked me no questions. That's what cash is for.

**E4: R2, the boathouse tape** *(the producer plays the clip; the boy's voice fills the study)*

HELEN: *(She does not move for a long time.)* That's him. He sounds eleven.
HELEN: I said "not one word." Rose heard it. That's the thing. *She heard it.* That's the thing I have to carry into the next room.
PRODUCER: Rose was going to the sheriff on Monday.
HELEN: Yes.
PRODUCER: And Lily?
HELEN: *(her voice breaks, finally)* Lily was eighteen. She went down the path in her socks.

**The final question (after any Layer-3 item)**

HELEN: You'll put me in a box, won't you. The widow. The stepmother. The cold b[censor]itc[/censor]h who f[censor]ucke[/censor]d the reporter. You people always have a box.
HELEN: What will you put on the air?
*(The board offers three replies; each is recorded in `interview_reply`:)*
> **[1]** "Only what I can prove."   *(openness +0; flag: reply_proof)*
> **[2]** "I don't know yet."   *(flag: reply_unknown)*
> **[3]** "What you tell me to."   *(Helen: "No. That's what I did to Pete." She looks at the player for the first time. flag: reply_obey, which gives a small shame beat in the epilogue.)*

### The admission clip

**If openness ≥ 4 (recorder visible, E1, E3, E6 all presented):**
HELEN: Put it on. All of it. I'm tired of being the widow. *(She leans toward the recorder.)* My name is Helen Hale. I typed a false record about my stepdaughter. I covered for my son. I stood on that dock for an hour. I would like you to say that I said so.
*FLAG: admission_clip. Segment S6 becomes available in P13.*

**If openness is 3:** HELEN: Turn it off. *(Quietly)* You've had enough of me for one night. Most men do. *(No clip.)*
**If the interview ended early:** HELEN stands, buttons her coat. "You'll forgive me. Or you won't, and you'll put that on the radio too." She leaves; her car starts. *(No clip. Layer-3 evidence may not have been heard.)*

### After the interview

*She gets up slowly. At the door, she stops.*
HELEN: I don't suppose they'll let me hear it before it airs.
PRODUCER: *(options)* **[Yes, I'll play it for you.]** / **[No.]** / **[I haven't decided.]**
*(No effect on the ending; a different goodbye line each.)*

*The car backs out. The headlights sweep across the study window and go out.*

## 5.5 P13: The broadcast

**Setup:** the desk scene, night. A long tape edit: the producer has **eight possible segments** and a **26-minute slot**. The deck becomes a **two-deck editor**: the player selects up to **six** segments (max 24 minutes) and orders them.

| ID | Segment | Runtime | Verified? | Notes |
|---|---|---|---|---|
| **S1** | The Forged Record | 4 | **Yes (K1)** | Clinic closed; typewriter match |
| **S2** | Dawn and 23:40 | 3 | **Yes (K2)** | Log, moon, the hour on the dock |
| **S3** | The Tape from the Boathouse (R2) | 4 | **Yes** | Rose's own recording, found in her hiding place |
| **S4** | The Car on County Road 9 | 3 | **Yes (K3)** | Report, receipt |
| **S5** | The Bus Ticket | 3 | **Yes (K4)** | Phone bill, the depot, the stub |
| **S6** | Helen's Statement | 5 | Yes | **Only if the admission clip exists** |
| **S7** | The Sisters' Voices | 4 | **No** | The ghost fragments on R3 and the Walkman |
| **S8** | Pete Lund's Call | 4 | **Yes** | The confession about "a close family friend" |

*(Segments for facts the player did not verify are greyed out.)*

**Rules:**
- **FULL TRUTH:** includes **S1, S2, S5**, plus **S3 or S4**, and **not S7**.
- **HALF STORY: "The Tidy Story":** missing any of S1, S2, S5, or neither S3 nor S4.
- **HALF STORY: "The Voices":** includes S7. *(The sisters wanted it told right, and not told by them.)*

**If S3 or S4 is chosen, a naming prompt appears:**
> **Name the driver on air?**
> **[Name Jace Hale]** / **[Say "the driver"]**

**Hints:**
1. "Four things have been verified. Which segments are those?"
2. "Some of what you heard can't be proved. Leave it out of the argument."
3. "Pick the facts, not the feelings."

## 5.6 The broadcast

*Thursday. A radio studio. A red ON AIR light. The producer's voice, a little thinner than it sounded in the house.*

**NARR:** On the night I sat at Richard Marlow's desk, I wrote the ending before I read the file. That's not true. I wrote it after, and I wrote it three times, and I kept the one I could stand behind.

### Epilogue variants

**FULL TRUTH:**

*The phone at the station rings the moment the broadcast ends. A woman's voice.*
JUNE KEMP: I heard the part about the road. I didn't know whether I'd heard right. My father rode that road for thirty years. They told me it was quick. The deputy said he lay in that ditch till a milk truck saw his reflector at five in the morning. That isn't quick. *(A pause.)* Thank you for saying his name.

- **If "Name Jace Hale":** NARR: By Thursday morning the sheriff's office had reopened report 91-1042. On Friday a man of twenty-seven walked into a sheriff's office in another state and asked to make a statement. Sober, his lawyer said, for the first time in eight years. *(Helen's lawyer files a letter of protest. It is not answered.)*
- **If "Say 'the driver'":** NARR: I didn't name him. The county didn't need me to. The report was open by noon, and the receipt, and the tape, were already on a desk. Walter Kemp's daughter says a name should have been said. I think she's right. I think I was also right. I've stopped trying to decide which of those is the one I can live with.
- **If S6 (Helen's statement) aired:** NARR: I played it for Helen the night before it ran. She listened to the whole thing with her coat on. When it ended she said, "That's me. That is, exactly, me." She did not ask me to take anything out.
- **If reply_obey:** NARR: I told her I'd put on what she told me to. I didn't. I still think about the look she gave me.

*Final scene:* **the lake house, a week later.** Beth, in a sweater, is closing the shutters. The producer stands in the study with the recorder, the last of the afternoon in the window. The tape begins to play on its own.

**TAPE (final), clear. g = 0.00:**
> ROSE: Thank you for listening.
> LILY: You told it right.

*The temperature returns to normal. The deck clicks off by itself. The room is just a room.*

**HALF STORY: "The Tidy Story":**

*The broadcast is clean and lacks one thing. The phone rings. It is Pete Lund.*
PETE: It's good. It's very good. *(a pause)* It's missing the road. Isn't it.
NARR: Helen's lawyer never wrote. There was nothing to write about. The county closed the file for the second time. I told myself I'd done what I could with what I could prove. That is what everyone says, in the drawers where they keep the boxes, usually with a drink in their hand.

*Final scene:* the lake house. Tape on. Static. Subtitles glitch (g ≈ 0.80):
> ROSE: —ank you for— —ening.
> LILY: —ou —old it—
*The deck clicks off. The room is still cold.*

**HALF STORY: "The Voices":**

*The broadcast ends. The phones do not ring. The next day, the station gets a letter from Whitcomb & Pryor, the same lawyer who wrote to Dana: "The material includes an unattributed, unverifiable recording purporting to be the voices of two deceased young women." The series is pulled.*
NARR: I put the girls' voices on the air. They never asked me to. Lily said it out loud: *someone has to tell it right.* Right isn't loud. It's checked.

*Final scene:* the lake house. The deck clicks. Static. A last line, almost clear:
> LILY: —you didn't have to use us—
*The deck clicks off.*

## 5.7 Credits card

> **THE LISTENING ROOM**
> *What's written down. What isn't.*
> (end of game)
