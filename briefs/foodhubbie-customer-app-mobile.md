# Brief: Foodhubbie customer ordering app on a phone (public demo restaurant)

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
Only the mission changes.

## What is on the screen

Foodhubbie is a restaurant ordering platform. The page open in the phone's
browser is the **customer app** for the demo restaurant "Demo Dashboard", served
from `https://menu.foodhubbie.in/?b=foodhubbie-demo&o=demo`.

It is a real PWA: installable, works on a phone, no app store. The data is fake
(the demo restaurant is wiped and re-seeded every night).

## Your mission

You are a customer who wants to order food from a restaurant on your phone.
You have never used this app before and you have little time.

Walk it end to end:

1. **Sign in** - the app asks for a mobile number (no OTP, no password). Use
   YOUR fake number - exactly **10 digits**, starting with 9 (the field accepts
   only a 10-digit number that starts with 6-9):

   - tom -> `9000000001`
   - amelie -> `9000000002`
   - lena -> `9000000003`
   - arjun -> `9000000004`

   Type it digit by digit. Your name is optional. Report anything that makes
   signing in unclear or impossible (a wrong-length number being rejected is
   correct behaviour - do not report it).
2. **The menu** - browse the categories and the dishes. Can you tell what each
   dish is and what it costs? Is the price readable? Is the dish photo the right
   size? Does the floating cart bar cover the last row of the menu?
3. **Add a dish** - open a dish, customise it if there are options (size,
   add-ons), add it to the cart. Does the badge on the cart update? Is the
   total right?
4. **The cart** - change the quantity, remove an item, then continue to checkout.
   The phone keyboard must not cover the button you need.
5. **Checkout** - choose pickup or delivery, and cash on delivery / pay at the
   counter (do NOT try any real payment). Report any step that is unclear, any
   field that rejects a sensible value (a normal Indian mobile number, an
   address with a flat number, a landmark), and any message that appears when
   something is wrong.
6. **Order tracking** - after placing, can you see the order and its status?
   Can you go back to it from the Orders tab?

## Two things on the screen that are NOT bugs

- The app is **English-only by design** (it is built for restaurants in India).
  "There is no French/German translation" is **not** a finding. Report a
  translation issue only if a label is broken, garbled or mixed-script.
- A small card may appear offering **"Update app"** with a "Later" button. It
  is intentional. Do not tap it and do not report it as a defect.
- If the app shows **"Connection trouble - Tap to retry"**, that IS a finding:
  report it with the screen you were on and what you tapped before it appeared.

## Rules

- Use the fake phone number above. Never a real number.
- Never enter a real card, UPI id or address. Use "Flat 12, Green Park, near
  the temple" if an address is asked.
- Do not sign out of the demo; do not delete anything.
- Cash on delivery / pay at the counter only. If a payment screen opens, close
  it and say what you saw.

## What to check on every screen

- Tap targets: can your finger hit the control? The **accessibility check** that
  `screen.py` prints after every screenshot lists the controls whose smaller
  side is under **24 CSS px** (the WCAG 2.5.8 minimum) and the controls with no
  name - report those, with the screen name. Judge anything between 24 and
  44 px by eye on the screenshot (a 30 px row is still hard to hit).
- Text: anything under ~12 CSS pixels, clipped, or too long to read?
- The keyboard covering a button, the cart bar or the price.
- The floating cart bar and the bottom navigation covering the last item of a
  list.
- Dark mode (some personas run dark): is any text hard to read?
- Empty states and error states: does the screen say what to do next?

## Work fast, then report (the session is short on purpose)

The model that drives you bills **the whole conversation again on every turn**,
so a long wandering session costs more and can run out of credit before it
writes the report. Therefore:

- Take **at most ~15 screenshots**. Never re-shoot a screen you already have.
- One screenshot per screen you check is enough. Move on.
- **Your FIRST action is a screenshot of the screen you land on** (01). Your
  **SECOND action is writing the report**: `results/<persona>/report.md` and
  `results/<persona>/findings.json`, with what that screen shows and every
  problem the accessibility check printed. Then keep going and rewrite both
  files as you learn more.
- **Write the two files with the Write tool** - the Edit tool cannot CREATE a
  file, so if you only Edit you end the session with no report at all.
- Do not run any other shell command. Only the scripts named in this brief work
  (`screen.py`, `gesture.sh`, `type.py`). Every other command is blocked, and
  a blocked command still costs you a turn.
- Call those scripts **exactly as written in AGENT_BRIEF.md** (relative paths from
  the workspace root, e.g. `python3 scripts/web/screen.py results/<persona> 01`).
  The gesture script is a polyglot: `bash scripts/web/gesture.sh tap X Y` and
  `python3 scripts/web/gesture.sh tap X Y` both work - whichever you write.
  If a call comes back blocked, do **not** ask for approval and do not wait: note it
  and move on with the next command. A session that waits for approval writes no report.
- **Write the report EARLY, and write it again at the end.** After your third
  screenshot, write `results/<persona>/report.md` and
  `results/<persona>/findings.json` with what you have seen so far - short is
  fine, incomplete is fine. Then keep going and rewrite both files when you
  are done. **This session can be cut off at any moment** (the credit runs out
  and the run stops without a warning), and a report that exists after three
  screenshots is worth far more than a perfect report that never gets written.
- If you have placed the order (or hit a wall), **stop exploring and write the
  report immediately**. A shorter report that exists beats a better one that
  never gets written.
- If you are running long, write the report with what you have already seen.

## Final report

Write `results/<persona>/report.md` and `results/<persona>/findings.json` as
AGENT_BRIEF.md says. Rate each issue blocker / major / minor / cosmetic, quote
the screenshot numbers, and say how many actions it took to order. End with the
persona's own opinion and a score out of 10, and one sentence on what to fix
first.
