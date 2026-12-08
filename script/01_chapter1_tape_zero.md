# Chapter 1: Tape Zero

**Place:** lake house entry, hall, living room (the desk scene in the vertical slice lives here).
**Time:** Friday afternoon, November 12, 1999.
**Puzzles:** P1 (cassette), P2 (documents).
**Goal:** teach the loop. Listen, compare, flag. End on the sound in the house.

---

## 1.1 Arrival

*Black. Wind. A car door. Gravel. A key in a lock that has not turned in years.*

NARR: Field notes. Friday, November twelfth, nineteen ninety-nine. The Marlow house, Lake Road. Beth, Richard Marlow's niece, mailed me the key. She said the house has been closed since the fall of ninety-one. She did not say it would be this f[censor]ucki[/censor]ng cold. People who mail you a key never do.

NARR: Two sisters. Rose, twenty-one. Lily, eighteen. The county's version: grief and shame. The older one knocked up and ashamed, according to a clinic paper nobody ever checked; the younger one following her into the lake. Everybody agrees. In my experience, when everybody agrees, somebody got paid, somebody got laid, or somebody got scared.

NARR: Three of us have touched this story. One wrote it, one started to dig and got a lawyer's letter for her trouble, and I am the third. My rule is the same as always. What's written down. What isn't.

**EXAMINE (front door):** A brass key, cold to the touch. The mat says WELCOME in letters worn almost smooth. Nobody here has meant it in years.

## 1.2 The hall

*The player can look around the entry before the living room opens. All of it is optional flavor; none is a puzzle.*

**EXAMINE (answering machine, on the side table):** An old beige answering machine. The cord is coiled beside it, unplugged. A label on the base, in a careful hand that must be Beth's: **DO NOT ERASE. B.**
NARR: Somebody wanted this kept. Somebody always does. Not tonight. I don't have power to spare.
*FLAG: answering_machine_seen. (Used in Chapter 4, P10.)*

**EXAMINE (coat hooks):** Three hooks. A girl's yellow raincoat, a man's overcoat gone gray with dust, and an empty hook that has a clean circle on the wall behind it.

**EXAMINE (family photograph, hallway):** Two girls on a dock, about ten and thirteen, squinting, holding fishing rods. Behind them a boy of about eleven stands a little apart, not looking at the camera.
NARR: A boy at the edge of every picture. Nobody told me about a boy. In a family story, the one nobody mentions is usually the one it's about.

**EXAMINE (stairs):** The third step creaks. A strip of cold air comes down from above.
NARR: Upstairs later. Tapes first.

## 1.3 The living room

*A coffee table. On it, a cardboard banker's box with a masking-tape label, and beside it a portable cassette deck. A note is taped to the lid.*

**DOC d_note_dana (the note):**

> To whoever picks this up,
> I have left everything I have. It isn't much, and it isn't finished. Listen to tape one before you open the box. The order matters.
> Don't call Whitcomb & Pryor. I did.
> — D.O.

NARR: Dana Ortiz. She started this in ninety-six. I have heard her work. She was good. Then she stopped. Smart or scared; from here they look the same.

*The player sits at the desk scene. The deck has one tape in it, labeled in Dana's hand: **TAPE 1: MARLOW (OCT '96)**.*

## 1.4 P1: Tape one

**Setup:** the cassette deck, Dana's typed transcript, a MARK button.
**Tutorial prompts (in order):**
1. "PLAY starts the tape. The counter is at the top."
2. "Dana typed a transcript of this tape. Read it while it runs."
3. "REW and FF let you go back. MARK saves the place."

**TAPE tape_dana_01** (the same text and timings as `data/slice01.json`; this is the canon):

| Time | SUB | g |
|---|---|---|
| 00:00 to 00:07 | This is Dana Ortiz. Tape one. The Marlow house, October. | 0.05 |
| 00:08 to 00:16 | Two sisters, Rose and Lily. Five years now. Everyone agrees on the story. | 0.10 |
| 00:18 to 00:27 | Pete Lund wrote it. A knocked-up girl, grief and shame. Tidy. Too f[censor]ucki[/censor]ng tidy. | 0.15 |
| 00:30 to 00:40 | The house is cold. Mrs. Hale won't see me. Her lawyer says if I try, he'll sue me down to my fillings. | 0.20 |
| 00:42 to 00:52 | I'm in the kitchen. Nothing here but the clock and the water pipes. | 0.25 |
| 00:56 to 01:02 | Door's loose. Wind, probably. | 0.30 |
| 01:04 to 01:18 | Rose recorded everything. Her professor said so. Where did those tapes go? | 0.30 |
| 01:20 to 01:36 | I keep a list. What's written down. What isn't. The paper says one thing. | 0.35 |
| 01:38 to 01:52 | Did you hear that? No. Nothing. Jesus Christ. Keep going. | 0.60 |
| 01:54 to 01:59 | Okay. Let me look at the papers again. | 0.20 |
| *gate at 02:00* | | |
| 02:02 to 02:14 | I'm stopping here. They sent a letter. A lawyer's letter. I can't afford to be right. | 0.25 |
| 02:16 to 02:30 | There's something in the house. I think it's still listening. | 0.50 |

**The typed transcript** (Dana's page): exactly the lines in `slice01.json`, with `[door creaks]` at 00:58. It does **not** list the sound at 01:42.

**Hidden sound (01:42, window 1.2 s):** a small plastic click, then water.
**Decoy (00:58, window 1.5 s):** the door creak; it is in the transcript.

**MARK responses:**
- On the creak: "The creak. Dana already noted it in her transcript."
- On the click: "A small plastic click. Then water. It isn't in her transcript. A recorder switching on, somewhere close." *Evidence: ev_click_water.*
- Elsewhere: "Marked <time>. Nothing out of place here."

**Hints (shown by the notebook, one at a time):**
1. "Dana typed what she heard. Is there anything on the tape that she didn't type?"
2. "Listen near 01:40. Her voice stops, but the tape doesn't."
3. "MARK at about 01:42. A click, then water."

**NARR (after ev_click_water):** She heard it and didn't type it. Or she did hear it and decided it was nothing. People do that with the sounds that frighten them. I've done it. You keep the tape and lose the sound.

**Gate message (tape stops at 02:00):** "The tape won't go further. Dana stopped here. I should go through her box first."

## 1.5 P2: Dana's box

*The player opens the box. Tabs: 1976 series, 1991 story, Sheriff's log. (Other items in the box are locked for later chapters: lawyer's letter, county report. They appear when their chapters begin.)*

**DOC d_series_1976**
> COUNTY COURIER, March 4, 1976
> THE WIDOW HALE, Part 2: by Pete Lund
> Neighbors say the widow Helen Hale kept to herself after the accident.
> "She never cried. Not once," said a close family friend. **[F:source]**
> The county has declined to reopen the matter.

**DOC d_story_1991**
> COUNTY COURIER, October 31, 1991
> A Family's Grief: by Pete Lund
> Rose and Lily Marlow were found in the lake behind the family home.
> "I found them at dawn," said stepmother Helen Hale. **[F:found_dawn]**
> A close family friend described the household as "a house in mourning." **[F:source]**
> Sheriff's officials called the deaths a tragedy.

**DOC d_blotter**
> SHERIFF'S LOG, copy, page 14
> Saturday, October 26, 1991
> 22:05: Noise complaint, Route 9. Unfounded.
> 23:40: Call received from lakeside residence, Marlow. Reporting party: H. Hale. **[F:call_2340]**
> 23:58: Unit dispatched.

**Solution (required):** link **found_dawn** (1991 story) with **call_2340** (log). *FLAG: contradiction_dawn. Evidence: ev_dawn_vs_2340.*
**Resolution:** "Helen told the paper she found them at dawn. The sheriff's log has her calling it in at 23:40. Somebody's lying, and it isn't the log. Where the hell was she in between? The tape can go on now."
**Optional:** link the two **source** lines. *Evidence: ev_same_source.*
**Resolution:** "Same phrase, fifteen years apart: 'a close family friend'. One source for the Hale family, never named. Either Pete was lazy or somebody was feeding him."

**Wrong pair feedback:** "Those two don't contradict each other. Not that I can see."

**Hints:**
1. "The paper and the log should agree about one night. Do they?"
2. "Look at *when* each document says Helen found them."
3. "Link 'I found them at dawn' to the 23:40 call."

## 1.6 The tape goes on

*Gate opens. The player lets the tape run from 02:00.*

**TAPE tape_dana_01, 02:02 to 02:30** (see table above).

*At 02:16, the click-and-water sound returns, louder, with a second sound under it: a very small rhythmic tapping, like a pen on a table.*
*At 02:30 the tape ends. The deck's motor keeps whirring for two seconds after the tape has finished.*

NARR: Dana stopped here. She wrote that something in the house was listening. I'd put that down to stress and cheap wine, except it isn't what she said. She said it *still* was.

**Ending card (end of the vertical slice):**
> TO BE CONTINUED
> Dana's tape ends. The click and the water come again, closer.
> Something in the house is still recording.

## 1.7 Chapter 1 end (full game)

*In the full game the card does not appear. The deck's counter, stopped at 02:30, begins to tick forward on its own. From upstairs, a faint click.*

NARR: Upstairs.
*FLAG: ch1_done. Unlocks: Rose's room.*
