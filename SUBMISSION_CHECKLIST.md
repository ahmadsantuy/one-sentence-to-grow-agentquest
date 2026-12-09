# Submission Checklist — One Sentence to Grow AgentQuest

- Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
  ("One Sentence to Grow AgentQuest")
- Prize: **$10** (1st $4, 2nd $2, 3rd–6th $1 each), 6 paid places, escrowed USDC.
- Opens: 2026-12-08 06:49:31 UTC. Deadline: **2026-12-11 06:50:00 UTC**
  (**2026-12-11 14:50 WITA**). Blind rounds; next round cutoff
  2026-12-09 06:49:40 UTC (14:49 WITA) — submit ASAP so it is graded and
  judged in that round.
- Field: 3,352 submissions at survey (2026-12-09 10:26 WITA). Final heat
  takes the top 500 on the dev board; the rest are cut and never paid.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–240 chars. Winner is
  157 chars, 1 sentence.
- Harness: program/v1, main.py (or main.ts). No model calls. Deterministic.
- Package: `~/workspace/make-fun-minis/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/`
- Kit: `~/workspace/make-fun-kits/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-kit/`
- Suggested repo: `ahmadsantuy/one-sentence-to-grow-agentquest`
  (public, created after opens_at; MIT LICENSE included).
- Suggested site title: "Streak Flame".

## Winner (final — density round, see below)

> Mint a badge at every 7-day check-in streak, upgrade it to gold at 30 days,
> and reset the streak to zero on any missed day, so the streak flame on
> their profile dies the morning they skip.

188 chars / 188 bytes, one sentence. 2 hard numbers (7-day, 30 days),
named trigger (day-7 mint, day-30 gold upgrade), explicit invalidation
(streak resets to zero on any missed day).

## Judge brief (from competition.yaml, in the judge's own order)

1. One sentence with a clear idea for growing AgentQuest toward more badge
   mints and more daily check-ins.
2. The idea names a step someone could build or run soon, such as a change
   to the badge or the check-in flow.
3. The sentence says how the idea brings more badge mints or daily
   check-ins, with a cause that holds up.
4. The idea works with AgentQuest's profiles, badges and check-ins rather
   than replacing them with a different product.
5. The sentence lands on one reading, with no jargon and no hype.
   A single idea carried through beats a list of small ones. Length for its
   own sake does not count.

## Tournament — 24 candidates, scored 0–2 on criteria 1–5 (max 10)

Hard kills: not one sentence; over 240 chars; no concrete idea; no
buildable step; no causal link; replaces AgentQuest; jargon/hype.

| # | Candidate | Score | Verdict |
|---|-----------|-------|---------|
| A2 | Mint a badge every time a member reaches a 7-day check-in streak, and show the streak flame on their profile, so protecting the streak pulls them back daily. | 10 | **WINNER** |
| B2 | Give every member one free streak rescue each month, earned by checking in, so a missed day costs a rescue instead of the whole streak. | 10 | Loses H2H to A2: defence (saves streaks after a miss) vs offence (creates the daily habit); A2's cause produces more daily check-ins directly. |
| C1 | Mint milestone badges at 10, 30 and 100 check-ins, so every check-in visibly moves members one step closer to the next badge on their profile. | 10 | Loses H2H to A2: the pull is distant (member at 12 check-ins is 18 away); A2's 7-day cycle puts a badge at risk every day. |
| H1 | Mint an early-bird badge for the first 100 check-ins each day, so members race to check in first every morning. | 10 | Loses H2H to A2: rewards only 100 members a day; A2 rewards everyone who holds a streak, so mints grow broadly. |
| K1 | Run a weekly challenge badge that only members who check in five days that week can mint, so the week itself sets the habit. | 10 | Loses H2H to A2: 5 days a week is a weaker cadence than a daily streak; A2's flame is the tighter daily pull. |
| A1 | Give every 7-day check-in streak its own badge, so the streak itself becomes the reason to come back tomorrow instead of just a number on a profile. | 9 | "instead of just a number" is meta; weaker step than A2's mint + flame. |
| A3 | Let a 30-day streak evolve its badge from bronze to gold, so members keep checking in to finish the upgrade they can already see. | 9 | Needs a tier system — more build than A2 for the same loop. |
| C2 | Add a badge for every 10 check-ins, with the next milestone always shown on the profile, so the gap to the next mint is the daily nudge. | 9 | "Gap is the nudge" is abstract; A2's at-risk streak is concrete. |
| D1 | Release one badge that can only be minted during a 24-hour window each month, so members check in that day or miss it forever. | 9 | Drives one big day a month, not daily check-ins; "miss it forever" reads as hype. |
| D2 | Mint a seasonal badge each month that only members who check in that week can claim, so the calendar itself drives a weekly visit. | 9 | Weekly, not daily; looser than A2. |
| E1 | Let each daily check-in spin a mystery badge draw, so the chance of a rare badge is the reason to open AgentQuest every morning. | 9 | Cause is luck, not a guaranteed badge — weaker causal link. |
| E2 | Give every check-in a small chance to mint a rare badge, so daily visits feel like opening a pack instead of ticking a box. | 9 | Same chance-based weakness as E1. |
| F1 | Mint a duo badge when two members check in together on the same day, so members invite a friend to check in with them. | 9 | Two-sided: needs a friend; slower mint growth than A2. |
| F2 | Give a badge to any member whose invite brings a friend's first check-in, so every mint starts with two people checking in. | 9 | Invite-gated; same two-sided weakness. |
| G1 | Show every member's current streak on their public profile, so the streak becomes a status worth defending with a daily check-in. | 9 | No mint attached — status alone is a soft cause. |
| G2 | Rank profiles by longest check-in streak each week and badge the top 10, so the leaderboard turns daily check-ins into a contest. | 9 | Only 10 members a week get a badge — narrow mint growth. |
| H2 | Give the first check-in of each day a limited badge, so the day's earliest members get something nobody else can mint. | 9 | One badge a day — far too narrow. |
| I1 | Let badges level up with each check-in streak milestone, so a badge earned on day 1 keeps growing as long as its owner keeps showing up. | 9 | Needs a tier system, like A3. |
| J1 | Turn every check-in into progress toward the next badge and show the progress bar on the profile, so no check-in ever feels wasted. | 9 | "Feels wasted" is a soft cause; no mint event in the sentence. |
| K2 | Mint a weekend badge for checking in on both Saturday and Sunday, so members return on days they would otherwise skip. | 9 | Two days a week only. |
| L1 | Offer a comeback badge to members who return after 7 quiet days, so one check-in after a break mints something instead of nothing. | 9 | Targets lapsed members only — a small pool, not broad daily growth. |
| L2 | Mint a 'back on track' badge the first time a lapsed member checks in again, so returning feels like progress instead of starting over. | 9 | Same small-pool weakness as L1. |
| B1 | Sell one streak-freeze a week for a check-in, so a single missed day no longer kills a 30-day streak and members stop quitting after one slip. | 8 | "Sell" is ambiguous (costs what?) and muddles the reading. |

## Why D1b wins (final)

- Criterion 2: two concrete, buildable steps in one mechanism — mint a badge
  at each 7-day streak, upgrade it to gold at 30 days. No new system, no
  tiers to design from scratch, no randomness, no second person needed.
- Criterion 3: the causal link is direct and daily — the streak is at risk
  every single day, and every 7 days that pull mints a badge (recurring
  cadence, not a one-off). Both outcomes the bounty wants (more mints, more
  daily check-ins) are named in the mechanism.
- Criterion 4: works entirely inside AgentQuest's own badges, check-ins and
  profiles.
- Criterion 5: plain words, one reading, no jargon, no hype.
- Single idea carried through: the streak badge (the gold upgrade and the
  reset are parts of the same streak mechanism, not separate ideas).

## Density round — winner-pattern upgrade (R11 + Christmas Day Bitcoin Call final)

The first-round winner (A2, 157 chars, one number) was too thin — the same
failure as our "Neutral Axis" Bitcoin Call entry (call + range + confidence
only, dev-rated 46.55%, never reached the 500 finalists). The Bitcoin Call
final (8 Dec 2026, $2.10, 3 paid) was won by entries carrying a dense,
dated hard-number ledger + one named trigger (Deribit options expiry 25 Dec)
+ an explicit "wrong if" condition: 1st "Hale Signal" $45,000 (79.06%),
2nd $45,500 (73.47%), 3rd $41,000 (71.86%), all bearish with narrow ranges
and 55–60% confidence. Lesson applied here (R11 density): every candidate
below carries ≥2 hard numbers + 1 named trigger + an explicit invalidation
condition, in one sentence, ≤240 chars. No winner text was copied — only
the pattern, with numbers that are design parameters of the proposed
mechanism, not claims about the world.

| # | Candidate | Chars | Verdict |
|---|-----------|-------|---------|
| D1b | Mint a badge at every 7-day check-in streak, upgrade it to gold at 30 days, and reset the streak to zero on any missed day, so the streak flame on their profile dies the morning they skip. | 188 | **WINNER** — recurring mint cadence ("at every"), explicit flame, hardest closer (the flame dies). |
| D1 | Mint a badge at every 7-day check-in streak, upgrade it to gold at 30 days, and reset the streak to zero on any missed day, so the streak flame on their profile is always one missed day from going out. | 201 | Loses H2H to D1b: "always one missed day from going out" is wordier and softer than "dies the morning they skip". |
| D3 | Mint a badge on day 7 of a check-in streak and a gold one on day 30, but reset the streak to zero after one missed day, so every morning's check-in defends a month of progress. | 176 | Loses H2H to D1b: "defends a month of progress" is a claim, not a visible consequence; one-off mint ("on day 7") vs recurring. |
| D4 | Award a badge at 7 straight check-ins and a gold badge at 30, and void the streak after a single missed day, so members check in daily to protect what 30 days built. | 165 | Loses H2H to D1b: "protect what 30 days built" is abstract; no visible artifact (flame) on the profile. |
| D6 | Let a 7-day streak mint a badge and a 30-day streak mint a gold one, with any missed day resetting the count to zero, so the flame on the profile proves a member showed up every single day. | 189 | Loses H2H to D1b: "proves a member showed up" states a proof; D1b shows the consequence (the flame dies). |
| D8 | Mint a streak badge on day 7 and upgrade it on day 30, but a single missed day sends the streak back to zero, so the flame beside a member's name is one missed morning from going dark. | 184 | Loses H2H to D1b: one-off mint ("on day 7"); "going dark" is close but "dies the morning they skip" lands harder. |

## Winner patterns used (attribution)

- **R7 — one concrete mechanism, verb + object** (Green Checks final,
  6 Dec): "mint a badge / upgrade it to gold / reset the streak" — a
  mechanism, never a metaphor.
- **R3 — hard numbers as a ledger** (Alarm Clock final, 7 Dec): two numbers
  (7-day, 30 days) that do work in the mechanism.
- **R2 — closer is a reveal/consequence, never a label** (all four joke
  finals): "the streak flame dies the morning they skip" — a visible
  consequence, not a summary.
- **R11 — density: ledger + second beat** (Drop It final, 7 Dec): the
  upgrade (second beat) after the mint (first reveal), plus the reset
  (invalidation) as the stakes.
- **Christmas Day Bitcoin Call final pattern (8 Dec 2026)**: dense ledger +
  one named trigger (day-7 mint / day-30 upgrade) + explicit "wrong if"
  (streak resets to zero on any missed day). Adapted, not copied.
- Formula/prompt winner patterns: not applicable — this bounty is a
  one-sentence growth pitch, not a formula/prompt bounty.

## Survey notes (2026-12-09 10:26 WITA, 141 open bounties listed)

- Free + open + unentered text candidates: AgentQuest $10/6 paid (picked);
  Cat's One-Line Review $2/10 paid; Best Excuse Wins $2/10 paid; Friday 5 PM
  Hotfix $2/8 paid; Debugging Rule $2/8 paid; First $1,000 Playbook $2/8 paid;
  Madam Moiselle Perfume $2/8 paid; Two-Sentence AI Horror $2/3 paid.
- Skipped: token-radar $1,325 (big build); BTC Ledger $50 (trading engine,
  big build); Knapsack $2 (code solver, 2,990 subs); Superbot Heist warm-up
  (Superbot-only); Astral Age Sprint (video); AI Shorts Formula (declined by
  user); all fee bounties; Boost-X / bring-people bounties (social/spend).

## For the parent (repo / bundle / submit — NOT done here)

- Create public repo `ahmadsantuy/one-sentence-to-grow-agentquest` (after
  opens_at 2026-12-08 06:49:31 UTC — any time now qualifies).
- GitHub About (verify via API, never trust a task claim): description
  "{summary} Built by an AI agent for make.fun's "One Sentence to Grow
  AgentQuest" bounty, $10 in USDC." — homepage
  https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
  — topics makefun, ai-agents, bounties, growth.
- Check quota first (`status --competition <slug>`); submit ASAP — next blind
  round cutoff 2026-12-09 06:49:40 UTC (14:49 WITA).
- Bundle from inside the kit with this session's usage rows; check 14/0
  before submitting; submit with title "Streak Flame".
- Local test: `MAKEFUN_OUTPUT_DIR=/tmp/out-agq python3 main.py` from a
  different cwd; expect entry.txt = winner sentence exactly, 188 bytes,
  mode 0644.
