# Brief: Foodhubbie Admin dashboard on a phone (public demo sandbox)

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
Only the mission changes.

## What is on the screen

Foodhubbie is a restaurant ERP. The page open in the phone's browser is the
**restaurant admin dashboard**, served from `https://app.foodhubbie.in/demo`.

This is the **public demo sandbox**: it signs itself in, the data is fake
("Demo Dashboard" restaurant, seeded dishes, orders, chats, riders, staff), and
it is wiped and re-seeded every night. Nothing here is a real customer.

If you ever see a login screen, the demo account is:
`demo@foodhubbie.in` / `Demo@Foodhubbie2026`.

The dashboard has these areas (bottom nav on a phone, sidebar on a desktop):
Dashboard, Orders, Kitchen, POS, Tables, Promotions, Customer APP, Customers,
Chat (WhatsApp), Reports, Inventory, Riders, Settings.

## Your mission

You are a restaurant staff member who only has their phone. You have never used
this dashboard before. Find what gets in the way of doing the daily job on a
small screen.

Walk these, in this order, and report what confused you or blocked you:

1. **Dashboard** - can you read the key numbers (today's sales, orders, live
   status) at a glance? Is anything cut off or too small?
2. **Orders / Kitchen** - find today's orders, open one, read the items and the
   total. Can you see which order needs attention first? Can you change an
   order's status without a mis-tap?
3. **POS** - add a dish to the cart, change the quantity, see the total, and
   reach the pay/save button. The phone keyboard often covers the button that
   confirms the action: report it if so.
4. **Customers** - open a customer, read the profile (orders, spend, loyalty),
   and go back.
5. **Chat (WhatsApp)** - open a conversation, read it, and try to type a reply
   into the composer. The button that sends the reply is the important one:
   can you reach it with the keyboard open?
6. **Settings** - find the customer app link and the blocked-contact list.

For each area, look at the layout on YOUR device: text cut in half, a button
under the bottom navigation bar or under the keyboard, a scroll area that
scrolls sideways, a card wider than the screen, a floating action bar covering
the last row, a sticky header overlapping the first row of a list.

## Two things on the screen that are NOT bugs

- The dashboard is **English-only by design** (it is built for restaurants in
  India). "There is no French/German translation" is **not** a finding. Report
  a translation issue only if a label is broken, garbled or mixed-script.
- A dark bar at the very bottom says **"Demo mode - Exit demo"**. It is the
  sandbox's own banner. **Never tap "Exit demo"** - it signs you out and ends
  the test. If it covers something, that IS worth reporting (say what it
  covers), but do not press it.
- A small card may appear offering **"Update app"** with a "Later" button. It
  is intentional. Do not tap it and do not report it as a defect.

## Rules for this sandbox

- **Do not sign out** and do not log in as anyone else.
- **Do not delete** anything (no delete buttons, no "clear all", no reset).
- Do not change settings that other visitors would notice (store name, tax
  rates, roles, plan, wallet). If a destructive or global action is ONE TAP
  away, that is a finding to report - describe it, do not press it.
- Placing an order in the POS is fine: it is fake data in the sandbox.
- If a screen shows a message like "Connection trouble - Tap to retry", report
  it with what you tapped before it appeared.
- Reading and searching are always fine.

## What to check on every screen

- Tap targets: can your finger hit the control? The **accessibility check** that
  `screen.py` prints after every screenshot lists the controls whose smaller
  side is under **24 CSS px** (the WCAG 2.5.8 minimum) and the controls with no
  name - report those, with the screen name. Judge anything between 24 and
  44 px by eye on the screenshot (a 30 px row is still hard to hit).
- Text: anything under ~12 CSS pixels, or clipped by an ellipsis?
- The bottom navigation and any floating action bar: do they cover content
  that matters?
- Dark mode (the phone is in dark mode for some personas): is any text or
  control hard to read?
- Empty states and error states: does the screen explain what to do next?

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
  fine, incomplete is fine. Then keep exploring and rewrite both files when
  you are done. **This session can be cut off at any moment** (the credit runs
  out and the run stops without a warning), and a report that exists after
  three screenshots is worth far more than a perfect report that never gets
  written.
- If you have covered the six areas above, **stop exploring and write the
  report immediately**. A shorter report that exists beats a better one that
  never gets written.
- If you are running long, write the report with what you have already seen.

## Final report

Write `results/<persona>/report.md` and `results/<persona>/findings.json` as
AGENT_BRIEF.md says. Rate each issue blocker / major / minor / cosmetic, and
quote the screenshot numbers. End with the persona's own opinion and a score
out of 10, and one sentence on what to fix first.
