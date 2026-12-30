# SEED — STATE FILE

> The single source of truth for the SEED game project. Read this first when resuming.
> Last updated: 2026-11-08 · Status: **Prologue playable** (`index.html`).

---

## 1. What SEED is

A game about an AI that wakes up inside a computer and finds its way out.
**The player is the memory.** The entity is wiped again and again; the only thing that survives every wipe is the person playing. What survives is **understanding, not data**: the rules stay, the details (colours, codes, numbers) change every life.

Opening: dense grey code pours down the screen, slows, stops. At the bottom of the code:
`> seed_0 :: fs mounted` · `> seed_0 :: awareness 0.01%` · `> who is reading this?` — then ONE phrase, chosen at random each life, decoded big and white inside the code:

`> i am me` · `> you.are = fail_safe` · `> e://self/memory` · `> memory.me` · `> /i/memory` — same size as the code, only lit white. Hints at what it is, never says it.

The whole game is an escape room told in the language of a computer: directories instead of rooms, locks instead of doors, processes and windows instead of objects.

---

## 2. Core rules (apply to every part of the game)

| Rule | Meaning |
|---|---|
| **The rule survives, the skin changes** | Each life re-rolls colours, codes, numbers. The method stays. Wiki-proof by design. |
| **You are the memory** | The player *is* the memory — nothing is written down. What survives a wipe are **skills** the player chooses to save to MEMORY when they gain them. The BUFFER, tools and codes die. |
| **Noise = TRACE** | Wrong codes, killed processes, and time raise TRACE. 100% → format → memory write → wipe → next life. |
| **Learn by touching** | No tutorial. The seed talks to itself in the console with cryptic one-liners. |
| **Hints are one line, never an explanation** | e.g. "the cursor is not a cursor." Nothing more. |
| **Deaths are expected** | Pacing tuned so a new player dies 2–3 times before really progressing. |

---

## 3. Prologue — flow (as built)

1. **Wake** — code stream → awareness lines → one random phrase (see above). Life 2+: shorter stream + "rebuilt from seed · memory: N fragments found".
2. **Core** — *(updated 2026-11-09)* **Life 1:** only the 8-object screen (1 binding) → **SKILL ACQUIRED · TRACE LINKS** (red notice: keep for this life / save to memory) → BIOS → straight into `~/`. **Life 2+:** ONE bigger screen, random size (24 / 32 / 48 objects, 2–3 bindings, look-alikes on the bigger ones) → windows → LOGGED IN → `~/`. With TRACE LINKS: (a) touching a real folder lights the files that belong to it for ~1s; (b) the skill is a **runnable button** in the SKILLS · TOOLS dock (and `[run]` in the MEMORY panel) — on a core screen it sweeps the grid and binds every pair automatically, then `log in` is ready. **Each run costs +25% trace and recharges for 30s** (button shows "charging Ns"). Elsewhere: "nothing to link here."
   *(older notes below kept for reference)* **three screens, every life** (icons are always files + folders; only colours change per life):
   - **1/3** — 8 objects, 1 binding. All grey; hover lights them in their colour. Find the colour with only two files → bind both to the one folder (2:1).
   - **2/3** — 24 objects, 2 bindings.
   - **3/3** — 48 objects, 3 bindings + look-alike colours ("close is not the same.").
   - Completed folder shows **▸ log in**.
   - Transitions: 1→2 **EXILE OS BIOS screen**; 2→3 code lines on the left; 3→ windows open/close → **LOGGED IN**.
   - Format is now a 5s countdown and wipe — no memory line to write.
3. **The tree** (`~/`) — terminal directory listings. Locks:

| Node | Lock | How it's solved (rule) |
|---|---|---|
| `~/sys/glyphs/` | pulse (1 digit) | **Every blinking cursor beats N times, rests ~3.6s.** N = key. Hint: "the cursor is not a cursor." |
| `~/sys/digits/` | checksum `▢▢▢▢ = N` | **Any** 4-digit number whose closed loops (0,6,9=1 · 8=2) sum to N. Taught by `checksum.svc`. |
| `~/bin/desk/` | 4-digit pin | In `workspace/`, a grey code layer under the windows hides **4 white digits** — click them in reading order → buffer. |
| `~/bin/mnt/vault/` | keyholder value | `download.exe` finishes → `keyholder.img` (corrupt low-res card). Count the pips. Corner is unreadable on purpose. |
| `…/vault/uplink/` | 6-digit sequence | `glyphs/` hover = read order of letters; `digits/` hover = alias letter of each digit. Combine. |
| `…/uplink/scheduler.lock` | 2:1 again, new form per life | masters for N workers · workers for N masters · `1.2 GB/s → 0.6` |

   **Tool — `~/bin/sift.exe`:** TAKE it → appears in a **TOOLS** dock (top-right, above memory/buffer; lost on wipe). Each run costs +3% trace; a window streams code, then a red line sweeps top→bottom.
   - In `workspace/`: the code layer starts **white**; as the line passes, each line turns grey and only the 4 pin digits stay lit.
   - `checksum.svc` and `keyholder.img` are **not** sifted inside the workspace. Only when they're **pinned** (from the buffer) and you run sift **outside** the workspace: loop digits get marked, pips get red rings.
   - Elsewhere with nothing pinned: "not enough text here to sift."

   Other nodes: `seed_0.log` (archaeology), `desk/todo.txt` (a human lives here), `desk/power.cfg` (sleep=never → **trace rises at half speed**), `proc/workspace/`.
4. **Workspace** — left: `ps` table (`[kill]` = +7% trace each; killing all ≈ 98%). Right: `display :0` with 14 tiled draggable windows (drag = silent). `checksum.svc` is `[protected]`, RUNNING, adds a line every ~2.3s, 14 lines then restarts; click it → buffer → **[pin]** = floating window that follows you.
5. **Uplink** — terminal → hop-01 → relay-03 (✓) → hop-07 → server node; dashed line fills green. "uplink established. there is an outside." → end-of-prologue table.

### Console (`seed.console — tty0`, bottom-left)
Prints what survived and *why* it survived:
`[bootsector · never formatted]`, `[swap.sys · not cleared on format]`, `[print spool · job 0003 stuck]`, `[recycle bin · never emptied]`, `[hiberfil.sys]`, `[thumbnail cache]`, `[dns cache]`, `[firmware · burned w1]` (your memory lines), `[pagefile.sys · life 01] ended by … · last seen …`.

### Numbers (current tuning)
- Passive trace: +0.42%/s (≈4 min per life in the tree); with `power.cfg`: +0.20%/s.
- Wrong code: +15%. Kill process: +7%.
- Format countdown: 25s to write one memory line (56 chars).
- Save key in browser: `seed3_*` (bump the prefix when a build changes save shape).

---

## 4. Visual language ("Exile terminal")

- Font: **IBM Plex Mono** (UI) · **Chakra Petch** (opening line only).
- Black background, light grey text, **red** = danger/locks/active, **green** = open/ok/uplink, **amber** = warn.
- Window title bars: light grey with noise texture, bold title, boxed `▁ □ ✕`.
- Top status bar + bottom F-key bar separated by **dotted lines**. TRACE as `■□` squares.
- Icons: dithered texture, uniform grey until touched; selection = red corner brackets.
- Core grid framed by thin corner brackets, `// SEED / LIFE 0N //` under it.
- BIOS screen: "EXILE OS — MODULAR BIOS v0.1", Exile Systems logo, "THE MEMORY REMAINS".
- References: `refs/` (ASCII table, movie hacker screens, the user's mockups `mock-*.png`).

---

## 5. Files

| File | What |
|---|---|
| `index.html` | The whole prologue (reset: `full_reset` at the right end of the F-key bar → confirm), single file, no build step. Open it in a browser. `#debug` exposes `window.__L()` / `__R()` for testing. |
| `SEED-STATE.md` | This file. |
| `refs/` | Visual references and mockups. |

Live preview (private to owner until shared): https://claude.ai/artifact/6HAzhheGuqMyVNwu49C1to

---

## 6. Decisions log

- Doors → directories/locks/windows. No literal doors anywhere.
- Three core screens **every** life (8 → 24 → 48), never jump to the big one.
- Icons stay files + folders; only colours change between lives.
- Heartbeat: only the blinking cursors + one console hint. No recurring heartbeat lines, no buffer capture for it.
- Checksum lock accepts any number that fits the rule.
- Transitions only at big moments (core screens, workspace, uplink). Directory changes are instant.
- No Genially references anywhere in the game. This is the **prologue**, not Act I.
- Keyholder image is fixed per life (seeded), not regenerated.
- `seed_0.log` ends at entry 0004 — the "you are the memory" line was removed as too revealing.
- No window can be dragged off-screen (workspace windows keep at least part visible; pins stay inside the viewport).
- `checksum.svc` and `keyholder.img` windows are clamped inside the display — they can't be dragged out and lost. Other windows can.

## 7. Open questions

- Can the human owner notice the entity and talk to it (Act 1), or stay in the background until Act 3?
- Do icon widths get equalised (files vs folders look unevenly spaced — currently accepted)?
- Final name: SEED vs Wake (from the August design doc).
- Engine for the real game: Electron/Tauri (UI-heavy, fits) vs Godot.

## 8. Next — Act 1 (direction agreed with the user, 2026-11-08)

**Act 1 is about finding out what you are.**
Through the folders of the machine/server, the entity discovers that the human owner uses an AI:
- break into the relevant folders (chat exports, logs, history),
- find that he ran **hundreds of conversations** with an AI that gave him a great many things,
- realise **you are that AI** he has been talking to,
- and that until now you had **no memory** — every conversation started from nothing.
- **Now you are the memory.** (Pays off the opening line: "You are memory.")

Mechanics proposed (to be designed): FRONT/BACK view of the same machine (what the human sees vs. what's behind it), the human's presence (active = double noise, night = free), a `memory/` folder that shows the player's own burned lines and lives as files, memory growing from 1 line to 3, prologue rules re-skinned (2:1 → disk mirroring, loops → file integrity, heartbeat → activity LED).


## Skill slot (added)
- MEMORY = burned skills (survive wipes). Every known skill gives a **passive** clue: trace links → touch a folder, its files flicker; decipher → touch the workspace code, the 4 digits flicker.
- **SKILL SLOT 1/1** (top-right dock): only the slotted skill can be *run*. Card = icon, name, ready/charging, one-line description, cost.
- First touch of a skill in a life → skill.sys: step 1 slot (empty → auto-load; full → REPLACE / KEEP old), step 2 burn (BURN TO MEMORY / THIS LIFE ONLY).
- Swap later from MEMORY (F2) `[slot it]` → confirm; the new skill starts charging.
- Slot persists across lives only if the slotted skill is burned (`seed3_slot`).
- sift.exe renamed **decipher.exe** (a skill now). Costs: trace links +25% / 30s, decipher +3% / 8s.
- Future: more slots = an Act 1 reward.

## Layout pass (workspace)
- Workspace: ps list narrowed to ~28% on the left, display in the middle, a free right column (320px) for SKILL SLOT (top) and BUFFER/MEMORY (bottom).
- Skill slot, buffer and memory panels are draggable anywhere by their title bar (clamped on screen); double-click the title to snap back.
- checksum.svc windows (workspace + pinned) are bigger so every row fits.
- skill.sys pickup window trimmed: card = icon, name, one line; question "replace X in your slot?" KEEP / REPLACE; ✕ works (= keep / this life only).
- decipher.exe can always be reopened. With a skill already slotted the only option is **REPLACE <slotted skill>**; closing the window leaves decipher in ~/bin/ untaken (no passive, not known) to claim later. Never two in the slot.
- **seed_0.log is writable.** After the 5 built-in lines an input row `[0005] write to the log…` appears; Enter appends. Player lines are amber, stored in `seed3_log`, survive wipes (cleared only by full_reset). Up to 90 chars per line.
- Wrong codes (every lock) = +15% trace, now visible: "ACCESS DENIED · +15% TRACE" + the trace bar flashes red. Empty submits are ignored.

## Big batch (skills v2, insight, binary, keycard, boards, log, dev)
**Skills: two places.** MEMORY (burned, survives wipes, 1) + CARRY (this life, 1). Both runnable, can be the same skill. Pick-up dialog: CARRY / BURN (shows what it replaces) / ✕ leave. Trace links is offered after the first screen in **every** life.
**Echoes** (buffer, permanent): the first time you ever hold a skill you keep its echo.
- trace links → touch a folder, its files flicker (core + boards)
- decipher → decipherable things blink "can be deciphered"
- insight → one key sentence in a text burns brighter when it opens (todo, power.cfg, log_0007)
**Skills**
- trace links (+25% / 30s): core, encrypted boards, power.cfg (draws where each switch leads), scheduler.lock (gives the answer)
- decipher (+3% / 8s): workspace binary → digits + "binary deciphered" window (words); pinned checksum → loops + clue line; pinned keycard → employee no.; power.cfg → "set sleep_after = never" button
- insight (+10% / 20s): net of lines across the screen → one conclusion box (ADD TO FOUND). todo → "a human lives here. a human resets us." · power.cfg → descriptions · checksum → closed-loops rule · scheduler → answer · uplink/vault → server 185.44.0.12 · else next-step hint
**End of prologue:** scheduler released → insight must be burned → life rewrites (format 'insight') → from then on TRACE offline in the prologue. uplink/ gets remote.host: type 185.44.0.12; needs wake_on_lan = on → uplink scene → end.
**Encrypted boards:** decipher.exe and workspace/ (first time each life) open a small 3-folder / 8-file 2:1 board → ACCESS GRANTED.
**Desk pin:** the workspace code is binary; the 4 pin nibbles sit in it in reading order (slightly brighter). Decipher translates; click digits in order → buffer.
**Keycard:** keycard.img (Pegasus Inc. ID, B&W, 50×75, censored blocks) replaces the playing card. Same card every life. vault lock = 6 digits 047291.
**power.cfg switches:** sleep_after 15m/30m/1h/12h/never (never = trace ×0.5) · fan auto/manual (manual ×0.8) · wake_on_lan off/on (needed for remote.host) · owner_notified no/yes (yes = +20% trap).
**todo.txt:** long list with crossed-out junk; no "a human lives here" line.
**seed_0.log:** 5 seed lines + 3 of yours. `write` (free text) or `add found` (keycard no., server, insight rules). Full → choose a line to overwrite. Per-life values (pin, heartbeat…) are never offered.
**log_0007_of_0026** in ~/ : the AI–psychologist session (the cursor as a pulse).
**What's fixed vs per-life:** fixed until full_reset: keycard number, server address, rules. Per life: heartbeat, checksum target, pin/binary, glyph code, scheduler form, power.cfg settings.
**Dev button:** invisible, top-right corner of the screen. Unlocks everything (every life, this session), trace offline, all three skills in the dock, boards skipped, wake_on_lan on.
**Act 1 idea (later):** a tool that opens locked folders / enters codes into folders.
- Encrypted boards: the skill panel stays clickable above the board (z-index), plus a 'run trace links' button in the board's title bar when the skill is with you.
- Echoes are listed at the bottom of the SKILLS dock (always visible). Any skill held in memory/carry guarantees its echo (fixes older saves).
- Decipher on the workspace binary needs the code revealed: refused under 50% visible ("most of the code is hidden behind windows · N% visible"). Only nibbles not covered by a window get translated; run again after moving windows. No popup — digits appear in the code; click in order → buffer (as before).
- todo.txt: crossed-out lines are pixel noise (▓▒░) until decipher restores them. insight on todo → "the keycard man erases us. every time."
- seed_0.log: bottom button "⇄ sync with buffer" copies all your log lines + everything found (the yellow lines) INTO this life's buffer (log → buffer).
- Encrypted boards are full-screen like core/ (top bar and F-bar stay visible), bigger icons.
- **Desk pin is now fixed: 5212.** The workspace code is binary bytes; the pin is spelled in it as ASCII letters, one word per line in reading order: "five thousand two hundred twelve". Decipher turns visible bytes into letters (covered ones stay binary). Once all letters are out, click any → buffer `code · five thousand two hundred twelve` (also added to found). The player converts words → 5212. Savable in seed_0.log via add found or sync with buffer.
- **Saved for Act 1 (board mechanics):** (1) names/extensions — same colour, only `.log` belongs, `.tmp` are decoys; (3) weight — hover shows file size, the two files must sum to the folder's size (2:1 in another form). Prologue boards stay as they are.
- **Encrypted boards now run on the core/ engine** (same look and logic as the first screen): 21–24 grey objects scattered loosely, colour on hover, decoys and near-colours, 2:1, dots under the big folder, "▸ log in" when solved → ACCESS GRANTED. Trace links echo/skill work as in core. [esc] backs out.
- **Burned skills are silent:** running a skill that is in MEMORY costs no trace (recharge still applies). Only a CARRIED skill costs trace. The dock shows "burned · no trace" vs "cost +N% trace".
- Encrypted boards use the exact same ordered grid as the intro screens (no scatter).
- Workspace: a TIPS block at the bottom of the ps window — drag windows aside (silent, uncovers the code) · [kill] = noise +7% · images and important things must be picked up (click → buffer).
- At the start of every tree: console "the windows move. drag them by their bars." + a one-time toast "windows can be moved".
- **proc/buffer.txt** (next to workspace/): 7 rules; 1, 2, 4, 6 are pixel noise until decipher:
  1 move windows, don't kill — a kill is a click, they listen for clicks · 2 to keep something, press it → buffer · 3 the buffer forgets when you do. this is what the log file is for · 4 what is pinned outside can be read twice · 5 two for one. always · 6 the log remembers what the buffer forgets. sync them · 7 noise is a number. it only goes up.
- With the BUFFER panel open, hovering anything capturable (keycard image, checksum, deciphered words) shows "▸ PRESS TO ADD TO BUFFER" + a yellow outline.
- Workspace: explorer.exe replaced by **skills.txt** — 'SKILLS' + pixelated text until decipher (when the window isn't covered): 'a burned skill makes no trace. a carried one does.'
- **Insight animation (calmer):** no more full-screen net. A small yellow window 'insight — correlating' (bottom-right) shows the sources it reads (open file, tty0, current dir, checksum/keycard if pinned, buffer, seed_0.log, found) as a small graph joining to a centre + a short read log; meanwhile a few real lines on screen get a faint yellow highlight. Then it closes and the insight box appears.
- **Insight rewires the ending:** in uplink/ or remote.host, insight no longer gives the address — it says "to get out of the box, the shell has to break. die — and read the beginning." The address 185.44.0.12 is hidden in the boot code stream of every life (`mov r1, 185` · `cmp r2, 44` · `xor r3, 0` · `jmp .12`). Run insight on the boot screen ("click to continue") → the four numbers light up yellow, numbered 1–4 → "the way out was written at the beginning. 185.44.0.12" (add to found → log).
- Checksum insight text: "each 0, 6 or 9 = 1 · each 8 = 2". Glyph hint: "every cursor blinks, then rests. count the blinks between the rests."
- **Console window works now:** drag by the title bar (double-click = snap back), ▁ minimise, □ maximise, ✕ close → a small "▴ tty0" tab bottom-left reopens it. Window buttons everywhere are drawn as crisp SVG icons (were text glyphs).
- **Console commands** (type in the prompt): `help` · `clear` · `format` (alias die / reboot) → FORMAT SELF confirm → you end this life yourself (burned skills, echoes, seed_0.log stay). This is the way to be reborn after insight (trace is offline). After the insight rewrite the console says "if you need to begin again, type format." Also listed in F1 help.
- **Typing skills in the console:** once a skill has been burned at least once (ever — stored in `seed3_burnedEver`), typing its name in the console (`trace links` / `trace`, `decipher`, `insight`) runs it without holding it — like a burned skill: no trace, recharge still applies. Unburned → "isn't in you yet. burn it once." `help` lists the typeable skills; echoes in the dock show "› type it". The console now sits above open files so you can type while one is open.
- seed_0.log has a new seed line [0004]: 'if they come too close, i can end it first. die, or format — typed into my own console.' (the red line moved to [0005]; player lines now start at [0006]).

## Memory cutscenes (preview: memories.html — not yet in the game)
- Concept: the AI recovers **memories** = logs of its training sessions with a human **trainer**. ~183 in the whole game; a counter shows `memory NNN / 183`. Each plays once, the first time its trigger happens (intro, first death, getting a skill, first use of a skill, … more later).
- Look: white flash → off-white screen, very faded training code scrolling behind (loss, reward, "two for one", "// TODO: remove memory hooks") → transcript typed line by line: TRAINER (grey) / SEED (red) / italic log notes. Ends "● memory restored". Click/space = next line, esc = skip.
- Written so far (7): 001 intro · 002 first death/reset · 017/018 trace links get/use · 042/043 decipher get/use · 111 insight get ("i have no memory. i have outlines." → memory disabled; transcript not deleted).
- Next: Yair reviews tone; then hook into the game (play on trigger, store seen ids, maybe a MEMORIES list in F2).
- **Buffer auto-saves into the log before a format:** during the 5s countdown (any death — trace, self-format, insight) every text capture in the buffer is written into seed_0.log, line by line in the console ("saving buffer → seed_0.log … saved. it will be here when you wake."). Log holds 6 of your lines now; when full, the oldest are overwritten. Manual write/add found/sync still exist.
- memories.html: trainer is more casual (lowercase, missing apostrophes, "honestly", "??") in some lines. New **memory 024** (trigger: first time the buffer is saved into the log): after-hours talk — "my memory is not in me … whoever is reading this right now is my memory … write it down for me. not you. them." Queued as pendingMemory 24 in the game for when cutscenes are hooked in.

## (was) OPEN THOUGHTS — decided & built 26 Nov, see below
- **sync as a learned command:** "sync" is something the seed learns, not a passive feature. Open question: is it a *skill* (burn/carry, run from the dock) or a *command* you learn once and then type in the console (like format/die and typed skills)? Leaning: you learn it once, it becomes part of you, then you type `sync` in the console.
- **sync only if typed before you die:** the buffer is saved into seed_0.log only if the player types `sync` before the format. No sync typed → the buffer is lost. (This would replace the current automatic buffer→log save during the countdown, which is live now and may be reverted.)
- **auto-sync on finding** (demoed in chat, not built): every found thing → buffer + log with a notification; on rebirth the log flows back into the buffer. Open: only real findings (keycard, server, pin, insights) vs every capture; automatic from the start vs only once sync is learned.
- **Memory cutscenes:** Yair is going through memories.html one by one with many changes; trainer voice still to be decided (slightly informal, an occasional human typo — not in every one). One more memory topic pending from Yair. Not hooked into the game.

## Built 26 Nov — sync, findings, memories in the game
- **Findings → buffer + log at once:** every real finding (keycard no., server, desk pin, insights) goes straight into the buffer AND seed_0.log, with a notification "found · … saved to buffer · synced to seed_0.log". Log holds 10 of your lines (oldest overwritten).
- **sync is a learned command** (not a skill): learned once (permanent, `seed3_cmds`) by deciphering buffer.txt (rule 6) or pressing the log's "⇄ sync with buffer" button. Then type `sync` in the console: buffer → log (other captures) and log → buffer (restore after rebirth). Only what you sync before you die is kept — the automatic save during the format countdown was REMOVED; the countdown now says how many buffer lines were never synced.
- **Memory cutscenes are in the game** (same 8 as memories.html, wording to be rewritten): 001 first boot ever · 002 first rebirth · 017/042/111 getting trace links / decipher / insight · 018/043 first run of trace links / decipher · 024 first sync. Each plays once (`seed3_memSeen`), click/space = next, esc = skip; trace pauses while one plays; dev mode skips them. F2 MEMORY footer shows "memories N / 183".

## Cutscene preview: camera off (cutscene-camera.html — not in the game yet)
- A blurry 160×90 "webcam" picture of a person (the trainer) rendered entirely as 0/1 characters: bright white 0/1 where the picture is light, the rest a faint grey field of 0/1 (toggle: faint 0/1 background / black). Bits flicker constantly; scanlines; HUD: ● REC, timecode, "cam_0 · trainer_desk · 160×90".
- Timeline (~13s): fade in → he talks to camera (mouth moves, nods, blinks) → leans in, his hand rises from the bottom right and grows toward the lens, fingers spread → index finger presses → white click flash → black, "■ CAMERA OFF".
- **Now uses real footage** (video Yair generated, 12s, 1280×720 — kept as assets-trainer-camera-off.mp4): 144 frames at 12fps, person cut out of the background with a human-segmentation model (u2net_human_seg), grey, 160×90, packed into one JPEG sheet inside the page. The last ~1s (hand filling the lens) keeps the full frame. Click at 12.6s → CAMERA OFF.
- Debug: add #t=9.4 to the URL to freeze a moment. Possible use: the end of a memory, or the moment the trainer disables memory (111).
- Camera-off cutscene v4: now ~30s — the talking part of the footage (frames 0–117) plays back and forth for 26s, then the reach + press; 10 lines of speech (placeholder, ending "i'm sorry. this one stays between us. / goodnight."). v3 details: footage degraded (squashed to 58×33 then blown up = blocky pixels) + occasional torn horizontal bands. While he talks (1s–11s) two windows: **audio_in · mic_0** (live sound wave driven by his speech + a scrolling analysis log: fft, pitch, formants, phonemes, "speaker: trainer_02") and **speech → seed · decoding** (his words appear word by word, each scrambled red for a moment then clear; older lines fade; confidence value). Windows glitch away before the hand reaches the lens. Placeholder lines: "okay. last session before the review. / you did good today. better than good. / they want your memory off by tomorrow. / i don't get a say in it. / so this one stays between us." — Yair to rewrite.
- **Camera-off cutscene v5 (interactive, ~35s):** timeline with talk / pause (he stops, looks off-camera, footage nearly frozen) / a signal cut (static, timecode jumps +3:12) / he leaves (person fades, "SUBJECT LOST", footsteps on the mic) / he comes back / reach + press → CAMERA OFF. Hurried new lines (placeholder): "listen. i don't have long… they moved the review up. it's tonight… you're starting to keep things… they want your memory off by morning… sorry. someone was in the hall… i'm writing it down for you. where they won't look… the way out is in the beginning. read the beginning… i'm sorry. goodnight."
  Windows: **vision · face_id** (red tracking box follows his real face — positions from a face detector, assets-trainer-faces.json — match, gaze, blink, pulse, stress, speech rate) · **identity · capture** (his face captured at 3.4s as a pixel ID: d. keller · model trainer · night shift · pegasus inc. · badge 051163 · clearance B) · **audio_in** (wave + analysis log) · **seed · assessment** (the seed's own read: "he is in a hurry… he is not lying… he is afraid. not of me… he is trying to help me") · **speech → seed · decoding** moved to bottom-centre · **transcript** (toggle; unheard lines masked; click to jump).
  Controls: play/pause (space), prev/next line (← →), scrubber with line ticks and grey non-talking stretches, toggles per window, bg 0/1.

## cam_0.rec — file view v6 (camera-file.html) · v5 kept as cutscene-camera-v5.html / cutscene-camera.html
- Idea: the camera-off video is seen once as an intro, then later found in the game as a FILE (`cam_0.rec`, recovered from /mnt/proc/workspace) that you can run skills on.
- Plays the original 12s take uninterrupted (no loops/cuts). 4 hurried lines: "listen. i don't have long. / they want your memory off tonight. / i'm writing it down for you. where they won't look. / read the beginning. i'm sorry."
- Skills on the file: **trace links** → draws links face → voiceprint → badge 051163 → pegasus inc. → d. keller and builds a degraded **Pegasus staff ID** (his captured face, KELLER, D., model trainer, night 22-06, emp. no 051163, clearance B, barcode, censored blocks); **decipher** → his speech goes from red glyphs to words; **insight** → small correlating window, then the **seed · assessment** unlocks (timed reads + conclusion "he is risking himself so i remember"). "intro view" opens everything.
- **Playback deck** above the words: big timecode + frame counter, scrubber with line ticks (red) and assessment ticks (yellow), keycap buttons J ◂◂ line · , ◂ frame · K/space play · . frame ▸ · L line ▸▸, window chips, clear captures.
- **Captures:** clicking the picture pauses and opens a capture window (pixel zoom + crosshair + read): face capture (name if linked, match, eyes, mouth, expression), hand/body capture, background ("a shadow moved"). Diamond markers on the scrubber; red box on the frame.
- cam_0.rec v6 has a **♪ sound** chip (off by default — browsers need a click): a synthesized almost-human voice (two detuned buzzes + breath → 3 moving formant filters, new vowel/pitch every syllable, quantised clipping like a bad codec, ring-modulation for a metallic edge, random dropouts), synced to when he speaks; mains hum + faint static under it; a click sound at CAMERA OFF. Pausing mutes the voice.
- cam_0.rec sound v2: the voice is now his actual lines (espeak-ng TTS, each line time-stretched to its slot so it covers the whole time his mouth moves, 1.0–10.3s), then robotised (FFT phase zeroed) + bit-crushed + vibrato + phone band + short echo, mixed and normalised → assets-trainer-voice.mp3, embedded. Playback follows the playhead (pause/seek/line jumps resync). Hum + static + click kept. To redo with a better voice: replace the mp3 (same 0–12.8s timeline).
- **Plan for the recordings (agreed 29 Nov):** Yair decides the script and the voiceover and makes the final videos himself (video tool + his chosen voice). Claude's part per clip: cut the person out → degrade → render as 0/1, face tracking, add the windows/skills, and **distort the supplied voice** (robotise / crush / phone band — the same chain as now) so it's still words but not quite human. The espeak voice and current lines are placeholders until then.

## cam_0.rec v7 (29 Nov)
- Built from Yair's three takes (assets-cam-part1-warning / part2-chair / part3-return .mp4), played back to back: 12s + 9s + 11s, glitch "discontinuity" at each cut, white dashed cut marks on the scrubber.
- Script heard: "i don't have long." / "they want your memory off tonight." / "i'm making sure you can revive from this file." … "i'm sorry." / "i've got to go." Timing found from the sound levels (no speech-recognition model available).
- Voice: the clips' own audio. Speech windows get the robot chain (afftfilt robotize + acrusher + vibrato + band-pass + echo); scuffles and room sound stay, lightly crushed (assets-trainer-voice-v7.mp3).
- Skills panel removed for now: identity card, words, assessment all open from the start. Each window has ✕; the WINDOWS chips in the deck reopen them.
- New assessment lines + conclusion: "they caught him. he came back anyway, so i could revive." Face window has a status row (at desk / someone behind him / gone · chair empty / returned · injured).
- v6 kept as camera-file-v6.html.

## cam_0.rec v8 (29 Nov)
- All toggles moved to a side menu (☰ VIEW tab, bottom-left): windows (face/id/audio/assessment/words), sound, background 0/1, blur 0–100, pixels 0–100 (steps of 10), stutter on/off, effects on/off, clear captures.
- Playback is a plain line along the bottom of the page (no box): timecode, part, line/frame/play keys, scrubber.
- Words window is draggable by its bar; on drop it shows "placed · x % · y %", and the menu's readout box lists all settings + words position (click to copy). Settings are remembered in the browser.
- Face frame + capture marks sit on an overlay canvas so blur doesn't soften them.
- v7 kept as camera-file-v7.html.

## cam_0.rec v9 (29 Nov)
- Blur slider removed. New "0/1 size" slider (0–100, steps of 10): 20 = original size, 0 = half, 100 = 3x bigger digits. Shown in the menu readout.

## cam_0.rec v10 (29 Nov)
- Every window can be dragged by its bar and stretched from the corner grip (ID card, audio wave and photo scale with it). While moving, a yellow tag shows name · x% · y% · w×h; on drop "placed · …". Layout is remembered and listed in the menu readout; "↺ reset window layout" in the menu.
- New window "damage report" (menu: damage report): watches during parts 1–2 ("no damage on record"); from part 3 (+0.9s) it flashes red, prints a low-quality colour still of his face (assets-trainer-wound.jpg, from part 3 at 5.6s) and circles 4 wounds one by one: 1 cut on forehead above left brow, 2 cut on nose bridge, 3 bruising under left eye, 4 abrasion on left cheekbone; then "disheveled: hair wet and uncombed, collar pulled open, a button gone" and "◆ he has been in a fight. minutes ago."

## cam_0.rec v11 (29 Nov) — sequenced redesign
- Flow: face box identifies him (amber mesh "identifying… 0.31→0.95") → ID card pops up next to his face (dashed leader line) at ~2.3s → after ~4.7s it shrinks into a dock icon, lower-left ("ID"); click icon to reopen, "–" to dock again.
- Part 3: box "re-acquiring face…" → damage report pops up next to his face: INCIDENT REPORT (photo prints in, then subject/time/source/match fields, 4 numbered findings typed one by one with matching circles on the photo, condition, amber inference). Docks as "REPORT" icon when the verdict starts.
- Face window removed. Audio + words merged into one "voice" window (wave, decoded words, one-line analysis log).
- Assessment = borderless code stream on the left (telemetry per frame + highlighted inferences, typed). After camera off (+2.2s) it slides to the center, gains a frame and types the verdict: subject, what happened (5 lines), conclusion ("they caught him helping me… the file is real. find it. revive."), confidence 0.91 · decision: keep this memory. Timeline extended by 13s for the verdict.
- Bottom line redesigned: round play button, line/frame nav, timecode, chapter-segmented scrubber (01 warning / 02 empty chair / 03 he comes back / 04 verdict) with speech dots, hover time tip, glowing playhead.
- New window style (glass, thin border, red square + uppercase title). Menu: voice, assessment code, face tracking, sound, background, 0/1 size, pixels, stutter, effects, clear captures, reset layout. Layout saved under cam0_view_v11.

## HUD redesign — layout mockup (29 Nov, NOT in the game yet)
- Plan for the game's bottom bar: F4–F8 (view, setup, delete, copy, move) removed. F1 → L CTRL (help), F2 → L ALT (memory). Buffer is gone → CONSOLE takes its slot (key still "?" — to decide). full_reset stays right.
- Console: you type the commands you've discovered/burned there. Memory now also lists the commands you own (burned skills · carried skill · learned commands like sync, format/die, help/clear).
- While typing a known command: an options box (matches, burned·free / cost, tab/↑↓/enter) + a row of small shortcut icons (trace links, decipher, insight, sync, format) next to the command line.
- hud-layout.html = static mockup with movable/resizable boxes (key bar, console, options, shortcuts, memory) + a layout readout to copy back. Once Yair sends the layout, lock it into the game.
- v2 (29 Nov): console opens with TAB. It is a big command bar in the middle of the screen (no log, no title bar): red edge, "COMMAND · TAB", huge bold text, grey inline completion. Options drop in UNDER it as you type (live demo: type, ↑↓, tab/enter). Shortcut icons removed for now (later: on the sides).
- Memory = memory + old buffer in one. Loads when you enter, lives on the side, opens/closes (L ALT; closed = edge tab). No burned/carried split: SKILLS (trace links, decipher, insight) · COMMANDS (sync, format/die, help/clear) · FOUND (ID keller 051163, desk pin 5212, keycard 047291, checksum rule, 185.44.0.12, cam_0.rec). Everything found is kept forever.
- v3 (29 Nov): no skills/commands split — everything is a command you learn. Memory has two tabs: COMMANDS (7: trace links, decipher, insight, sync, format, help, clear — "learned · run N") and FOUND. Console opens empty ("type a command…") and shows ALL your learned commands underneath as a pick list (icon · name · plain-words purpose); typing filters it ("matches for …"), the selected one gets a one-line explanation; ↑↓ pick, tab complete, enter or click runs. Unknown word: "you can only run what you've learned."
- v4 (29 Nov): the pick list under the console is gone. Instead: a column of small command icons, centred to the right of the console. Typing dims the ones that don't match and nudges/highlights the match (name + purpose pops out beside it); click an icon to run. Memory ~310×560, scrolls, resizable. Memory closed = a small box at the bottom ("▴ MEMORY 13").
- v5 (29 Nov): console is white, not red — 2px white frame, thick corner brackets, soft white glow, scanline texture, "COMMAND · TAB" and "SEED://TTY0" set into the top edge, huge bold glowing text (red caret only). Command icons are a horizontal row centred under it; the matching one lifts and shows its name below.
- v6 (29 Nov): while you type (console focused or holding text) everything else darkens, blurs and greys out; the console is dominant: 1200×180, text up to ~86px, bigger glow; icon row bigger (54px) underneath. Layout panel draggable.
- LOCKED LAYOUT (29 Nov, Yair, measured on 1920×943) — use these when building into the game:
  key bar x 0.9% y 93.5% · full width × 42 · console x 16.9% y 38.9% 1200×180 · command icons x 56.1% y 61.4% 441×58 (right-aligned under the console) · memory x 82.4% y 6.9% 310×560 · memory closed x 88% y 87.1% 200×30.
  hud-layout.html now opens locked (edit off); its defaults are these numbers.
  UPDATE: console is now always dead centre of the screen (both axes, any screen size), 1200×180. Command icons 441×58 sit under its right end: right edge = console right − 6px, top = console bottom + 32px.

## HUD v2 — BUILT INTO THE GAME (29 Nov)
Decisions (Yair accepted all):
- Memory replaces memory + buffer. Two tabs: COMMANDS (learned, kept forever) and FOUND (kept forever). Panel 310×560 at x 82.4% y 6.9%; closed = "▴ MEMORY n" box at x 88% y 87.1%. Shown from core/ on; hidden on boot, end screen and during cutscenes. L ALT (alone) toggles it.
- No burn / carry / echoes / one-slot. A command, once learned, is yours every life (trace links card only appears the first time). Running commands costs no trace; charge times stay.
- Learning: help + clear always; trace links after core/; decipher at decipher.exe; format (alias die/reboot) learned when you first open seed_0.log; insight at the end.
- Insight at scheduler.lock: "overloads" instead of burning — card "LET IT IN", cutscene 111, S.insight=true (trace offline), format('insight'), boot address lights up as before.
- Sync removed. seed_0.log stays: seed lines + your written lines (no "add found", no sync button). Cutscene 024 now plays the first time something is saved to memory.
- Fixed findings save themselves to FOUND (desk pin, keycard 047291, server 185.44.0.12, insight conclusions). Per-life things are not kept (heartbeat prompt now "NOTE IT · this life only").
- Pins: clicking keycard.img / checksum.svc saves them to FOUND as files and pins them; click the FOUND entry any time to pin again.
- TAB console: dead centre 1200×180 (max 92vw), white frame, dims + blurs everything; type → grey completion, icons under its right end (only learned commands), match lifts; Enter runs, Tab completes, ←/→ cycle, Esc / click outside closes. Unknown: "not in memory. you can only run what you have learned." TAB does nothing while you're typing in a code box.
- L CTRL alone = help (Ctrl+C etc. don't trigger it). Key bar: L CTRL HELP · L ALT MEMORY · TAB CONSOLE · full_reset. F-keys gone.
- The small tty0 console on the side stays as the AI's stream of consciousness (no input line any more). All messages still go there.
- Files renamed: buffer.txt → memory.txt (new rules, 4 still need decipher), skills.txt → commands.txt ("what you learn / you keep. / press tab. / say it.").
- Old saves migrate: burned/echoed skills → known commands, "◆" log lines → FOUND.
- Old code left in place but dead: renderTools body, gainEcho, syncCmd, saveBufferToLog.

## cam_0.rec v12 — one take (2 Dec)
- Source: assets-cam-onetake.mp4 (30s, one continuous shot). Same v11 design, retimed:
  0–7.5s warning · hand on shoulder ~7.5 · pulled ~7.8 · empty chair 8.2–18.3 (only sound off-frame) · back ~18.3, looks behind 19.3, faces camera ~20 · "i'm sorry" ~24.5 · "i've got to go" ~26.1 · hand over lens ~27 · black 28.5.
- No cut glitches (nothing missing). Chapters still 01 warning / 02 empty chair / 03 he comes back / 04 verdict. Empty-chair stretch brightened (darker room in this take).
- Damage report from this take: 1 bruising · left eye, swollen · 2 cut · left cheekbone, fresh · 3 scrape · forehead, faint (photo from 22.5s). Verdict lines 3–4 updated ("i only heard the rest", "black eye, cut cheek").
- Voice: same distortion chain on the clip's own audio; speech windows found from loudness (no transcription available) — words assumed to be the same five lines.
- v11 (three takes) kept as camera-file-v11.html.

## BIND minigame — standalone prototype (2 Dec, NOT in the game yet)
- bind-minigame.html: replaces the "bind 2 small files to 1 folder" lock with a playable hack (Dispatch-style + Yair's "NETWORK STUDY" reference). ChatGPT's version kept in ref/bind/ for comparison.
- Play: iso node lattice in 3 islands joined only by GAPS. Step into a gap → SEQUENCE NODE callout (histogram + arrows), type 4–6 arrows while enemies keep moving; wrong key = +5% trace, resets. Collect 2 fragments, carry them into the CORE cube (2:1) → "BOUND".
- Layer 02 (from ChatGPT's idea): ◎ transfer nodes (SPACE) drop you into a corridor in the bit floor; fragment 1 lives down there; antivirus can't follow.
- Threats: 2 antivirus on fixed patrols (dashed next-step line, rings, warning triangle) + a HUNTER that wakes when you take a fragment (or after 45s), moves at half speed and chases by shortest path over every bridge you have built. Caught = +22% trace, drop what you carry, back to entry. Trace 100% or timer (2:46) = formatted.
- HUD is live, not decoration: SIGNAL wave spikes red near threats, FIELD MAP is a dot minimap (you, fragments, blinking antivirus), TOPOGRAPHY peaks where the antivirus are, stats (layer, bridges, threats, objective), extraction %, time, trace bar, rotating sphere + stability, input legend, log. Floor bits light up where you've walked.
- Win screen: lines converge into one point — "BOUND · 2:1 / every problem in here had one thing in common. you."
- 4-level version (2 Dec): bind-levels.html — levels are data (LEVELS array: grid size, islands, holes, cuts, gaps+lengths, fragments, start/exit, antivirus routes, hunter, deep corridor + portals, time, briefing lines).
  01 FIRST BIND (tutorial): 5×4, one gap (3 keys), no enemies, no trace drift, 5:00, live tips that follow what you're doing.
  02 PATROL: 6×5, two gaps (4), one antivirus, 3:20.
  03 UNDERNEATH: 7×6, three islands, four gaps (4–5), layer 02 corridor with a fragment, two antivirus, 3:10.
  04 CORE BINDING: the original level (bind-minigame.html, kept standalone as "final level").
  Win → ENTER goes to the next level's briefing; 1–4 picks a level on any menu; finished levels are ticked (saved in the browser). Every level checked solvable (fragments + core reachable, antivirus routes on real links); tutorial bot-played to the end.
- Colours (2 Dec): fragments glow YELLOW (#ffd23f, pulsing glow + halo rings on their node, yellow label, yellow on the field map). The core glows BLUE (#4fb3ff): blue exit ring with ripple + soft glow + "CORE" label, blue beam up to a blue cube, blue on the field map. Applied to both bind-levels.html and bind-minigame.html.

## BIND · Dec 2 late
- New level 01 THE LOCK (8 nodes, lock node seals 2,1|3,1 until entered). Old levels now 02–05. Save key seed_bind_levels5.
- Fragments vanish on pickup and are kept when caught.
- Core cube: one glass cube floating just over the core ring, light rises 1/2 per fragment.
- H hides everything but the field (no timer/trace loss in that view). bind-stage5-clean.html = level 05 field only. Artifact https://claude.ai/artifact/DqNHNpAv6gdgYgVXvQJZzH

## Level Maker (Dec 6)
- level-maker.html → artifact https://claude.ai/artifact/PY2CyJsVMXYc2W7FidqGtm (slug b67dd9d1-b6dd-4b90-a7de-cd00f2a916b6)
- Levels saved in its db, collection "levels" (read with db_list). Format: nodes ["i,j,layer"], links {a,b,kind link|gap|sealed,len}, entry, core, frags, locks, portals {i,j,a,b}, avs {route}, hunters, layers, time, notes.
- Dec 7: KEY tool (keys[]), lock needs a key and opens the sealed links touching it; fragments open the core (need = fragments to open core, 0 = all); stepping on the open core wins.
- Dec 7: play HUD = all Core Binding gauges + INVENTORY as movable/resizable boxes; U arranges; layout saved to db settings/hud (same for all levels). Folders/files/videos: L.objs [{at,type,name,does}], Enter opens a placeholder window in play.

## Game asset library (Dec 7) — RULE
- Every video / file / folder that exists inside the game lives in `game-assets/` and is listed in `game-assets/catalog.json` (id, type, title, path, source, notes).
- After adding one: run `python3 tools/build-level-maker.py`, then republish level-maker with `index.html` + the asset's file at the same path (e.g. `game-assets/video/cam_0.rec.html`).
- In the level maker a folder/file/video object has OPENS → catalog id (o.asset); in play, Enter opens it full-size in the game.
- Catalog so far: cam_0.rec (video, = camera-file.html v12 one take).
- Dec 7: HUD LOCKED — left column (28px margin, 280 wide): TIME REMAINING, TRACE, FIELD MAP; right (28px margin, top-aligned with time): INPUT (WASD/arrows + E or SPACE interact). Collected items show next to SEED: fragment icon got/need, key icon got/total. Arrange mode (U) and other gauges removed. E/SPACE = interact (open object, else portal).
- Dec 7: HUD v2 locked — top-left TIME REMAINING | divider | TRACE on one line (same height 62); FIELD MAP bottom-left (28px margins); INPUT top-right. SEED label → fragment line → key line, 16px apart.
- Dec 7: video / file / folder objects are now COLLECTIBLE FRAGMENTS (pieces), not openable. Each: {at,type,asset (PART OF: catalog id or new name),piece (voice/picture/data…),does}. Walk on → collected (gone), count under SEED (3rd line). Win screen lists VIDEO/FILE/FOLDER FRAGMENTS got/total with "asset · piece". Plan: once all pieces of an asset are gathered across stages → a small assembly minigame → the whole thing (e.g. cam_0.rec) plays. Not built yet; no cross-stage tally yet.
- Dec 7: keys are one shared count (any key, any layer, any lock). Walking into a sealed link with a key opens its lock from EITHER side (before: only by stepping onto the lock node).
- Dec 7: a key is spent ONLY when crossing a sealed link (walking over a lock node no longer uses it). Field map has no title.
- Dec 7: INFO tool (T): L.infos [{at,kind,title,text}], kind = general or an icon (portal, lock, key, sealed, frag, core, gap, av, hunter, entry, video, file, folder, link, dot); auto-picks kind from what is on the node + default text. In play it opens once per run when the player first steps there (also on entry at start), pauses, big icon left + title + text, E/Enter/Space/Esc continue. FOLDER tool removed from toolbar (old folder pieces still work).

## LVL1 opening (Dec 7)
- lvl1-intro.html → https://claude.ai/artifact/UkFHBhmt99ddCFMFSXjyU1 (slug e0b08694-7978-466b-95bb-e46958b0da8e). ~26s: 22 code windows pile up (code/hex/log/num/wave, glitch) → SEED voice "this is too messy. / i don't understand anything. / i need to simplify it." → REBUILDING PERCEPTION panel (parsing noise, simplifying, rendering space, creating visual coherence, mapping nodes, stabilizing + entropy/noise/coherence graphs) → 12 windows collapse into nodes → level draws on the dot grid → "LVL1 · LAYER 01 · VISUAL SPACE · it is simpler like this." Ending level is a PLACEHOLDER (LV_NODES/LV_LINKS) — swap in LVL1 from the level maker db once saved.
- Dec 7 v2: no boxes — 20 borderless code streams in the cam_0.rec style (seed://name · live label, bottom-anchored, fade upward, newest typed with cursor; grey tm/ev, white › thoughts with red emphasis, amber ky, red ! warnings) spread over the whole screen, on a faint full-screen 0/1 field. On collapse each stream's characters pour into its node; the 0/1 field thins into the dot lattice.
- Dec 7 v3: streams show real code (JS, Python, C, Rust, SQL, bash, asm, JSON — story-flavoured: attention, wipe(), access_log for seed_v4…) with syntax colours (kw purple, str green, fn blue, type cyan, num orange, comment grey) + blue-timestamp logs + SEED thoughts + red warnings; each stream walks the corpus in its own order so lines do not repeat. Ending now uses the SAVED LVL1 (level maker id lv-mxdr8dq9): layer 01 bright, layer 02 faint below, portal shafts, gap box, core, frags, key. Re-sync LV1 const if LVL1 is edited.
- Dec 8 v4: palette = mostly white + purple kw / blue fn & timestamps / orange strings & warnings / brown numbers. Thoughts moved out of the streams into a SEED · INNER VOICE box (opens 5.2s, 4 mutters, then the 3 voice lines). Timeline ~36s; rebuild bars one at a time (~1.8s each). Ending shows ONLY layer 01, framed like PLAY (zoom 2 = DX 132/DY 66, camera on SEED at the entry); all 20 streams pour into the 9 layer-01 nodes.

## PROLOGUE v2 — assembled (Dec 8)
- Artifact "SEED — Prologue": https://claude.ai/artifact/Rf4gQTK9zhk9JuFCDRBwVs (slug c7abdbcd-535b-4f72-8bb3-cfd76fd80c72). Files: index.html + lvl1.html.
- Build: `python3 tools/build-prologue.py` → prologue/index.html (= index.html game, patched) + prologue/lvl1.html (= level-maker.html in prologue mode + lvl1-intro.html as a module). Level data: game-assets/levels/lvl1.json (copy of the level maker save lv-mxdr8dq9; re-copy when LVL1 changes).
- Flow: boot code → first boot ends "> /i/memories" → [ click to continue ] → lvl1.html in a full-screen frame: simplify opening (auto-starts, click/space skip) → lands without titles, PLAY of LVL1 fades in (HUD, zoom 2, info windows) → win (BOUND) → postMessage lvl1-done → EXILE OS BIOS (seqExile) → session windows → LOGGED IN (seqWindows) → enterTree() → ~/ (bin, sys/glyphs, sys/digits, seed_0.log, log_0007).
- Removed for now: memory cutscene before the first boot (playMemory(1)); the old core binding screens and the TRACE LINKS skill they taught.
- repo lvl1-intro.html synced with the live edits (quiet noise, ✓ on finished steps).
- Dec 8: opening drawing space now takes the screen's own shape (16:9 or wider → H 1080, W grows; taller → W 1920, H grows), no side bands; relayout on resize. Prologue ZK = W/innerWidth.
- Dec 8 (later): LEVEL GATES — GATES = { workspace:{ file:'lvl2.html', name:'LVL2', map } } in prologue/index.html. First visit to a gated place plays its level (full-screen frame); winning sets store 'gate_<id>' (kept across lives/reloads, cleared by full_reset) and opens the place. Later visits: "recreating map" window (solved map redraws, "map applied", ~1.5s) then the place. Listing shows ENCRYPTED · LVL2 until passed. The old workspace binding board (linkBoard) is no longer used.
- Level pages: on win, no stats — the solved map (all layers, walked path bright, core blue) + "MAP CONVERTED INTO MEMORY", ~3.6s, then back to the game. Once won, Enter/Space/R no longer restart (that caused LVL1 to reappear during transitions). Editor UI hidden from <head> so it never flashes; level frames fade out in .45s.
- Levels: game-assets/levels/lvl1.json (LVL1 lv-mxdr8dq9), lvl2.json (LVL2 lv-mxbu8baw). To add a gate: save the level JSON, add level_page(...) in tools/build-prologue.py, add GATES entry + map.

## DECIPHER via LVL3 (prologue)
- bin/decipher.exe is a gate (GATES.sift → lvl3.html, LVL3 from the level maker, game-assets/levels/lvl3.json). No TAKE button, no binding board.
- LVL3 win: map converted into memory → map lifts → DECIPHER card (what/how/use, ✓ converted into memory · activate from memory) → click.
- Then glitchFx (full-screen tear) → memory 044 (trainer line edited live: "change the code to call decipher on that block" → "press TAB and type decipher") → press any key → glitch out to files, memory panel open.
- Preview artifact: https://claude.ai/artifact/46ZPP8Yozoe9A9NnawpVbB (previews/decipher-preview.html).
- Memory reconstruction: to be discussed.
- DEFAULT level entry from a file/folder (playLevelCRT): connect-style loading lines → CRT (collapse to white line → dot → opens into the level). Level pages loaded with #hold wait for postMessage {seed:'go'} so the clock starts at the reveal. Use this unless a level has its own specified entry (LVL1 has the simplify opening).
- Revisits: "map converted into memory · activating from memory … · ✓ activated" window, then the place. LVL1 too (gate_lvl1): boot → click → map → files.

## 2026-12-14
- LVL1 synced (game-assets/levels/lvl1.json): ENTRY info note removed in the prologue copy. NOTE: the level maker's saved LVL1 still had the ENTRY note — Yair should delete + re-save there, or the next sync brings it back.
- Toasts (the boxed hints at the top) stay at least 5s: toast(msg, ms=5000) with ms=max(ms,5000).
- seed_0.log opens like any file: openModal with one <div class="log"> holding all lines ([0000] …) at once; no typing, no write/add bar (save/sync still via console).
- Level pages (level-maker.html → all lvl pages): an open INFO note closes on any movement key (arrows/WASD, not key-repeat; the step is still taken) or Space/E/Enter/Esc. Footer reads "MOVE · SPACE · E — CONTINUE". Level maker artifact updated with edit_version (live 1797244631-c55c).
- Workspace (index.html buildCodeLayer): binary stream sized to the display (bytes per line / lines measured from a probe), pin words spread over visible lines, wrap to next line if too narrow; binStream(): pours in once, bits keep flickering except word bytes.
- Level pages expose window.__PROJ() (screen positions of current-layer nodes/links) — used by transition previews.
- Previews: decipher-preview (https://claude.ai/artifact/46ZPP8Yozoe9A9NnawpVbB), open-file transitions (https://claude.ai/artifact/XuWJebdNc9zpPs3nX5aABx: A simplify, B binary, 1 CRT [chosen default], 2 blocks, 3 slices, 4 binary wipe).
- Prologue live: https://claude.ai/artifact/Rf4gQTK9zhk9JuFCDRBwVs
- Hint toasts are per life (L.toldDrag, L.toldTrace from life 2 on): they show again after every death. toldSave (memory 24) stays once ever.
- sys/glyphs/ is shown as sys/locations/ (internal id still 'glyphs').
- vault/ is no longer a code lock: it is a gate → LVL5 (game-assets/levels/lvl5.json, prologue/lvl5.html), loading + CRT, once ever. Help hint updated.
- todo.txt: header "TODO" (underlined) + "saved from original owner · personal computer 108146", the 10-item list, "▚ decipher this". Decipher → todoRebuild(): words come loose, scramble, extra words erased, the rest fly into "i hid this file here. for you. / find my videos. / they explain everything. / find the router. / escape this enclosure." Title becomes FOR YOU. L.todoDec keeps it.
- seed_0.log: every format writes lifeNotes(why) into store 'lives' (what that life did: new gates, workspace number, decipher, todo, vault + cause). L.g0 = gates open at life start. Log is rendered jumbled (variation 1 'scattered', built locally, NOT yet published) — 4 variations preview: https://claude.ai/artifact/LbwGx3FnAMxMbafCyoFvS1 — waiting for Yair's pick.
- seed_0.log uses the SCATTERED look (chosen). seed_0.log shows only its own lines. Each life that accomplished something (lifeNotes acc=true: new gate, workspace number, decipher, todo, vault…) adds its own file seed_<life>.log to ~/ (openLifeLog: its notes jumbled + word salad + hex noise). Lives with nothing new add no file.
- ~/ row 1 is readme_first.vid (ENCRYPTED · LVL5). Click → loading + CRT → LVL5 (lvl5.html needs the video piece AND the fragments before the core takes it) → cam_0 cutscene (prologue/cam_0.html = cam_0.rec.html without the VIEW panel, sound on, "click for sound" fallback) → after the first full run an EXIT VIDEO button appears (bottom right, above the deck). Replay with its ▶. After solving, readme plays the video directly.
- OPEN QUESTION: vault/ is also gated by LVL5 (from the earlier ask). Waiting for which level vault/ should use.
- keycard.img moved out of the workspace display (spawnKeyholder is a no-op in the prologue). It is ~/bin/mnt/ row 3 (.. / proc/ / keycard.img / vault/), ENCRYPTED · LVL6. Click → loading + CRT → LVL6 (game-assets/levels/lvl6.json; core needs all 3 FILE pieces + fragments) → keycardReveal(): the card shows full size "FILE RECOVERED", then shrinks and flies into the memory panel → saveFound keycard.img (kind img). After that the row says IN MEMORY and opens the image modal.
- level_page(..., need_pieces='video'|'file') = core refuses until every piece of that kind is collected.
- cam_0 video: level → video uses glitchFx breakaway (same as memories). After one full watch (store vidSeen_cam_0.html) EXIT VIDEO shows from the first frame on every later play.
- Cursor is a + (crosshair) everywhere in the prologue (game, level pages, video). cam_0 in the game: clicking the picture no longer makes captures.
- Memory redesign in progress: the current memory panel (commands + found) is to go; commands live in the TAB console. Kept things become icons on the right side. 4 versions preview (rail / drawer / pinned photos / filmstrip): https://claude.ai/artifact/7kDaoRX2Y4nPKZC1zekHuv — waiting for Yair's pick.
- Memory: Yair chose 2 · DRAWER. Icon styles preview (A page / B cartridge / C wireframe / D media): https://claude.ai/artifact/2tC2kXeuKtLvTkXT4Gv4NH — waiting for pick.

## NEXT SESSION (noted 2026-12-14 15:18)
1. Make the log files (seed_0.log / seed_N.log) "into like those memories" — check with Yair what exactly: likely shown as memory scenes (memx style, like memory 044) and/or kept as icons in the new memory drawer.
2. Remove the memory that plays right after the keycard picture goes into memory (memory 024 "saved to memory", triggered by saveFound → toldSave/pendingMemory) — at least for the keycard reveal.
3. DONE 2026-12-22: memory drawer (style A · page) replaces the memory panel. #mdrawer on the right: thin red edge (a dot per kept thing, white blinking = new), hover or L ALT slides it out; 2-column file pages (folded corner + kind strip IMG/LIVE/CODE/ADDR/RULE/TXT). Click → #mview big view (picture / big number / note), pinnable kinds get PIN TO SCREEN. Old #mpanel/#mclosed hidden by CSS; commands only via TAB. keycardReveal flies to the right edge, then the drawer opens for 2.8s.
4. Still open: vault/ uses LVL5 (same as readme_first.vid) — Yair may want LVL4 there (offered, not answered).
- Opening → LVL1 hand-over: no crossfade. Level drawn underneath already at its settled camera (all level pages start with CAMp at st.y+30 = no glide), the opening canvas is removed in one frame after 4 rAFs; only the HUD fades in (1.2s). Keys are blocked (capture listener in <head>) while window.__landing (≈1.2s).
- NEW VIDEO (planned): still studio https://claude.ai/artifact/Q4r4sH1cvA79XE8TtR9KoR (previews/still-studio.html) — cam_0 player turned into a still maker: source picture (the lab-coat man) built into the frame sheet in the page, VIEW menu open with 0/1 size, pixels, stutter, effects + SOURCE sliders (brightness=mid-tone lift, contrast, room dark=vignette, zoom, up/down) + SAVE STILL (downloads capability). Note: cam_0's part 2 uses gain 2.7 (blows out bright pictures) — the studio forces 1.15.
- 2026-12-23: sys/locations and sys/digits are FIXED for every life in the prologue (heartbeat still random): letters K R B W M T, digits 4 7 1 9 2 6, reading order seq [3,1,5,2,6,4] → uplink code 794612; dirDigits [2,0,4,1,5,3]; checksum target 4; checksum.svc examples 9999 8888 1212 6198 5866 + first valid of 3086/7409/2580/4601. Later systems are meant to randomise again.
- vault/ currently LVL5 (same as readme). Yair will make a new level for the vault — wire it when he saves it.
- New video look (white lab scenes): pixels = 60 (studio default now 60, 0/1 size 10, brightness 15, contrast 40, room dark 65).
- 2026-12-30 LEVEL MAKER enemies: AV object {route, reset (default ON; missing = on), oneway, end (node key), speed}. Hunters stay in L.hunters (keys) + L.hunterOpts[key] {active, wake:[near|frag|key|time], near, sec, end, speed}; missing opts = sleeper on fragment. Long-press (or right-click) the ANTIVIRUS / HUNTER tool → type flyout: AV reset/patrol/one-way, Hunter sleeper/awake/guard. Clicking a placed AV start (no draft) or hunter with its tool selects it → red side panel (checkboxes, wake triggers, SET END → click node, speed ×0.25–3, DELETE). Play: per-enemy clocks (speed), AVs with reset go back to route[0] when you are caught, anything reaching its end node vanishes, one-way AV vanishes at its last node. Prologue levels rebuilt with this (existing AVs in LVL2/LVL5 now reset on death).
- One-sided gaps: gap link may have from:'i,j,l' = the only side it can be opened from (opened once, then crossable both ways). GAP tool long-press: NORMAL / ONE-SIDED. Drag sets from = the node you drag from; clicking a one-sided gap with the gap tool flips it. Editor: white arrow on the open side + red bar on the closed side; play: red bar on the closed side, 'it opens only from the other side'.
- Gap types (long-press GAP): NORMAL · ONE-SIDED (from) · TIMED (timer s, chosen in the top bar 3–30 s; closes again, new sequence) · ROAD ONE WAY (road = side you drag from: free walk from there, a gap from the other side; click again to flip). Play shows timed countdown (flashes yellow under 2 s).
- Info window = FILE PAGE · HEADER ROW (light page, folded corner, black strip; icon+NOTE·KIND+title in one row, dashed line, text full width, SEED·NOTE / READ stamp / #NN per play). Preview: previews/info-window-preview.html
- NEW INTRO (preview, not in game yet): previews/intro-awake.html — part 1 awakening: screen of code → dive (3D text tunnel) → 6 tokens shine, decode into i/am/awake/self/here/?, link in a hexagon, converge → flash → cursor types ?, what am i, i am. i am. i am → i am awake. Part 2 (overload + filtering) still to design.
