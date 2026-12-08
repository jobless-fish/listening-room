# Chapter 3: The Frame

**Place:** the study, the kitchen drawer.
**Time:** Saturday morning.
**Puzzles:** P6 (the forged record), P7 (the typewriter).
**Goal:** prove the "paper" was forged, and by whom.

---

## 3.1 The study

*Saturday. A thin gray daylight. The study is the warmest room in the house, because it faces east.*

**EXAMINE (study, first look):** A heavy oak desk. A black **Royal** typewriter under a cloth cover. A filing cabinet, drawers labeled MEDICAL, TAXES, HOUSE. A wall calendar for October 1991, turned to the right month. One desk drawer is locked and has a small brass lock, too small for the cabinet's key.
NARR: A man who kept things in order. Medical, taxes, house. A man who believed what was put in front of him, in order, and never asked who put it there.

**EXAMINE (locked drawer):** "Locked. A small key, I'd think."
*(Opens in Chapter 5 with the key from Jace's jacket.)*

**EXAMINE (filing cabinet, MEDICAL):** Folders for Richard, Anne, Rose, Lily. In **ROSE** there is a single letter on printed letterhead, and a folded clipping.

## 3.2 P6: The forged record

**Documents available:** the forged record (in Dana's box; Dana got a copy from Pete Lund's files in 1996), the genuine letter (cabinet), the closing notice (cabinet folder).

**DOC d_forged**
> RIDGEWAY WOMEN'S CLINIC
> 214 Mill Street
> Patient: Rose A. Marlow     DOB: 04/02/1970
> Date of visit: **October 9, 1991**   **[F:visit_date]**
> Findings: positive. Estimated 8 weeks.
> Physician: **R. Alden, M.D.**   **[F:signature]**
> (copy)   *(The letterhead sits inside a faint gray rectangle.)* **[F:copy_border]**

**DOC d_genuine**
> RIDGEWAY WOMEN'S CLINIC
> 214 Mill Street, Suite B
> March 14, 1989
> Dear Mr. Marlow,
> Rose's routine visit is complete and there is nothing to report. Please schedule her next appointment at the front desk.
> Sincerely,
> *R. Alden, M.D.* *(signature in blue ink)* **[F:signature]**

**DOC d_clinic_closing**
> COUNTY COURIER, May 29, 1990
> Ridgeway Women's Clinic to Close June 30
> Dr. Ruth Alden, who has served the county for twenty-six years, announced her retirement. **[F:closing_date]** The clinic at 214 Mill Street will close its doors on June 30.

**The anomalies (find at least three; there are four):**

| # | Anomaly | How the player finds it |
|---|---|---|
| A1 | **The clinic closed June 30, 1990. The visit is dated October 9, 1991.** | Link *visit_date* with *closing_date* |
| A2 | **The signature is identical to the 1989 letter's, down to the same ink skip in the R.** Real signatures are never the same twice. | Link the two *signature* fields |
| A3 | **A faint gray rectangle surrounds the letterhead:** the edge of a pasted original in a photocopy. | Select *copy_border* (a one-click "inspect" action) |
| A4 | **The typing has a worn e.** | Leads to P7 |

**Solution (K1):** flag A1, A2, A3. *FLAG: k1_forgery. Evidence: ev_forgery.*
**Resolution:** "A clinic that had been closed for sixteen months. A signature traced from a letter in this very cabinet. Somebody pasted a real letterhead onto a page and typed the rest. Cheap work. It only had to fool one man for one afternoon."

**Hints:**
1. "Compare the forged record with what the clinic really sent."
2. "Check the dates against the closing notice."
3. "Two signatures. Are they alike in a way real ones aren't?"

**NARR:** Pete said Helen handed him a photocopy. A photocopy of a copy. He never asked to see the original because there was no original. Nobody asks a grieving mother for the original. She counted on that.

## 3.3 P7: The typewriter

**Setup:** the study typewriter. The player types a test sentence (a fixed one, chosen from three options: *The quick brown fox jumps over the lazy dog.*, *Pack my box with five dozen liquor jugs.*, *How quickly daft jumping zebras vex.*). The result shows on a sheet next to the forged record, magnified.

**Defects (find all three):**
1. **Worn e:** the loop of the *e* is filled in on both sheets.
2. **Jumping r:** the *r* sits a hair above the baseline.
3. **Broken g:** the tail of the *g* is missing.

**Interaction:** a magnifier tool. The player clicks matching letters in both samples and the notebook lists the matches. **Three matches solve it.**

**Resolution:** "Same machine. This machine."
*FLAG: k1b_typewriter. Evidence: ev_typewriter.*

**NARR:** I wanted it to be someone else's typewriter. It's Richard's, in Richard's study. Somebody sat at this desk and typed the word pregnant next to Rose's name: eight weeks, a dead clinic, a traced signature. That's not a document. That's a gun, aimed at the one man whose word mattered, so he'd stop listening to his own daughter.

**Extra find (kitchen drawer):** **DOC d_copy_receipt**
> MILL STREET COPY
> Oct 24 1991  4:12 PM
> 3 copies  .10 ea  .30
> *Thank you!*
*Evidence: ev_copy_receipt.* NARR: Thursday, October twenty-fourth. Two days before the argument with Richard, and two days before the lake.

## 3.4 What Rose knew

*The notebook shows what the two documents imply.*

- The forgery was made **Oct 24**.
- Rose circled **Oct 18** and put a star on **Oct 23**.
- On Oct 25 she hid the recorder.
- Rose's own words: "There was a car on the road, in October."

NARR: She had something on somebody. And the fastest way to shut a woman up in a town like this is to put the word pregnant next to her name. Nobody believes the knocked-up girl. Nobody even lets her finish a sentence.

## 3.5 Dana's lawyer's letter

*A tab in Dana's box unlocks, containing the letter from Whitcomb & Pryor.*

**DOC d_lawyer_letter**
> WHITCOMB & PRYOR, Attorneys at Law
> November 18, 1996
> Dear Dana Ortiz:
> We represent Mrs. Helen Hale. It has come to our attention that you intend to broadcast material concerning her family. Any broadcast that implies wrongdoing by Mrs. Hale will be treated as defamation. Mrs. Hale has suffered enough.
> Sincerely,
> A. Whitcomb

**NARR:** "Mrs. Hale has suffered enough." Nobody has said she hasn't. They bill by the hour for sentences like that.

## 3.6 Chapter 3 end

*The cloth over the typewriter slides to the floor. On the sheet in the roller, which was blank, there are now typed words: a single line, with the worn e:*

> she did not know

*The producer sits. The recorder's tape ticks. The line fades from the paper as if the ink were water.*

NARR: I don't know who typed that. I'm going to assume it was not a person. I'm also going to have a drink. Richard left his bourbon in the kitchen, and Richard isn't using it.
*FLAG: ch3_done. Unlocks: Lily's room, the boathouse, the dock (night).*
