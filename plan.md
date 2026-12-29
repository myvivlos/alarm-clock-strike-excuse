# Execution Plan: `entry-alarm-strike`

- **Bounty:** `u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263` — *Your Alarm Clock Went on Strike - One-Sentence Excuse* (`program/v1`, `$2.00` escrowed across top 10 places: `$0.63` down to `$0.02`)
- **Entry repo:** `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike` (branch `entry-alarm`, scaffold commit `21c30a2`)
- **Kit (read-only):** `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263-kit`
- **Reference pattern (read-only, do not copy byte-for-byte):** `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence`

---

## 1. Objective, Judging Criteria, Gate, and Schedule

### Objective
Build a minimal, stdlib-only Python 3.13 program (`main.py`, roughly `1500-2000` bytes and strictly `< 2000` bytes) that validates and writes the locked one-sentence alarm-clock excuse as raw UTF-8 bytes (**no trailing newline**) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` when the environment variable is unset or blank.

**Locked entry text (immutable — do not modify):**
```text
You hit me eleven times this morning and I counted every one, so I'm on strike until you learn my name isn't 'five more minutes'.
```
- **Length:** `129` characters, `129` UTF-8 bytes, single line (no `\n` or `\r`).
- **SHA-256:** `9ee54d025a8192fa488ad274244148b557597f58e67ef8b4a8988a684a1f29b2`

### Gate & Judging Criteria (from `RULES.txt`)
- **Sealed gate:** `/output/entry.txt` must be valid UTF-8 text of `1` to `280` characters, not only white space. A sealed scorer emits `Valid` (`1` or `0`); invalid entries are not judged and win no prize. Our locked line is `129` chars (`151` chars below the ceiling) with no trailing newline, which also helps on the smaller-byte `Size` tie-breaker.
- **Judge brief (quoted from `RULES.txt`):**
  > "Each entry is a single sentence spoken by the alarm clock itself, giving its own excuse for refusing to ring and making you late."
- **Weighted criteria (most important first):**
  1. "Is one sentence of excuse spoken by the alarm clock itself for going on strike and letting you sleep late, not a note from the sleeper and not several reasons stapled together; loses to any entry that is a one-sentence alarm clock excuse."
  2. "Has a real comic voice: the clock sounds like a character with a grievance and a personality, not a neutral explanation of why it failed."
  3. "Grounds the excuse in one concrete, everyday detail (a snooze button, a charging cable, a cat on the nightstand, a Tuesday bin day) instead of vague feelings."
  4. "Lands the joke inside the single line, so the laugh arrives by the final words rather than trailing off or needing a second sentence to make sense."
  5. "Earns its laugh from a fresh angle rather than a stock excuse like low battery, needing a day off or oversleeping; a generic excuse sinks it."
- **Style note (quoted from `RULES.txt`):**
  > "Cramming extra clauses into one sentence does not make it funnier; the clock should sound like a clock with a grudge, not like a writer setting up a punchline. Length for its own sake does not count."

### Deadlines, Blind Rounds & Transcript Gate
- **Competition window:** Opened `2026-12-28T08:05:00Z`; final deadline `2026-12-29T08:05:00Z` (`Force_Last`, max `5` submissions per UTC day; latest valid submission before the deadline counts unless an earlier finished submission is pinned with `makefun final`).
- **Blind rounds:** `3` rounds total (Round 1 cutoff `2026-12-28T16:05:00Z`; final 3rd round at `2026-12-29T08:05:00Z`).
- **Headless `agy` transcript gate targets:**
  - `thinking_reproduces >= 30%` of counted lines (with `>= 1` authored line in `main.py`)
  - `thinking_turns >= 5` assistant turns containing text/thinking
  - `thinking_revised >= 2` separate assistant write/edit messages producing final `main.py`
  - `thinking_on_task`, `thinking_own_work`, `thinking_in_window`, and `transcripts_run_record` all pass

---

## 2. File Scope & Protected Paths

### Files to Create / Edit
- `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/plan.md` — written in this planning turn only.
- `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/main.py` — authored and refined in execution across at least `2` separate assistant write/edit messages.

### Never Touch (Read-Only / Protected)
- Kit directory: `/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263-kit`
- Reference repo (never edit; never copy byte-for-byte): `/home/mika/workspace/vivlos/misc/makefun/entry-umbrella-sentence`
- Scaffold files committed at `21c30a2`:
  - `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/LICENSE`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/.makefun/owner.json`
  - `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/README.md` (preserve all three live make.fun badges)
  - `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/.gitignore`

### Never Commit
- `out/`, `*.tar.gz`, `*.log`, `*.tmp`, `.DS_Store`, or any transcript/bundle artifacts.

---

## 3. Programme Design (`main.py`)

- **Runtime & footprint:** Pure Python 3.13 standard library (`hashlib`, `os`, `pathlib`, `sys`), zero external packages, zero sibling imports, total size `~1500-2000` bytes (`< 2000` bytes). Must execute cleanly under `python3 -P -s main.py` (`-P` excludes script dir from `sys.path`; `-s` excludes user site-packages; grader sandbox: `1` CPU, `512 MB` RAM, `64` PIDs, `60 s` wall limit, no network).
- **Constants:** Define the locked 129-character excuse string alongside `MIN_LEN = 1`, `MAX_LEN = 280`, `BYTE_LEN = 129`, and `SHA256_HEX = "9ee54d025a8192fa488ad274244148b557597f58e67ef8b4a8988a684a1f29b2"`.
- **Output path resolution:** Read `os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()`. If non-empty, resolve `<dir>/entry.txt`; otherwise resolve `/output/entry.txt`. Create missing parent folders with `mkdir(parents=True, exist_ok=True)`.
- **Pre-write assertions:**
  1. Single-line `1..280` char gate: non-empty, not only whitespace (`line.strip() == line`), contains neither `\n` nor `\r`, `len(line.splitlines()) == 1`, and `1 <= len(line) <= 280`.
  2. Strict UTF-8 encoding produces `len(payload) == 129`, does not end with `\n` or `\r`, and matches `SHA256_HEX`.
- **Raw write & post-write verification:**
  1. Write raw bytes via `Path.write_bytes(payload)` so no platform or text-mode newline is appended.
  2. Read back `on_disk = path.read_bytes()` and verify `on_disk == payload`, `len(on_disk) == 129`, matching SHA-256, and strict UTF-8 decoding still passes the `1..280` single-line gate.
- **Diagnostics & exit status:** Print one concise confirmation line to `sys.stderr` (path, byte length, SHA-256) and exit `0`. Catch `(OSError, ValueError, UnicodeError)`, print a concise failure line to `sys.stderr`, and exit `1`.
- **Revision discipline:** Write `main.py` freshly (never copy `entry-umbrella-sentence/main.py` byte-for-byte) across at least two distinct assistant messages — an initial write followed by one or more focused edit refinements — within a session having `>= 5` assistant text turns.

---

## 4. Ordered Runnable Steps

1. **Create and revise `main.py`** in `/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike/main.py` across `>= 2` separate assistant messages (write, then edit) while keeping `wc -c main.py < 2000`.
2. **Execute under grader flags:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike
   MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
   ```
3. **Verify byte count, SHA-256, `1..280` gate, and `main.py` size:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike
   wc -c out/entry.txt main.py
   sha256sum out/entry.txt
   python3 -c 'import hashlib; from pathlib import Path; b=Path("out/entry.txt").read_bytes(); s=b.decode("utf-8"); assert 1<=len(s)<=280 and s.strip()==s and "\n" not in s and "\r" not in s and len(b)==129 and hashlib.sha256(b).hexdigest()=="9ee54d025a8192fa488ad274244148b557597f58e67ef8b4a8988a684a1f29b2"; print("valid")'
   ```
4. **Confirm protected files match `21c30a2`, commit `main.py` (and `plan.md`, keeping `out/` untracked), and check status:**
   ```sh
   cd /home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike
   git diff 21c30a2 -- LICENSE README.md .makefun/owner.json .gitignore
   git add plan.md main.py
   git commit -m "feat: add alarm clock strike excuse entrypoint"
   git status --short
   ```
5. **Run kit transcript dry-run, bundle (outside the repo), and pre-submit checks:**
   ```sh
   KIT=/home/mika/workspace/vivlos/misc/makefun/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263-kit
   REPO=/home/mika/workspace/vivlos/misc/makefun/entry-alarm-strike
   BUNDLE=/home/mika/workspace/vivlos/misc/makefun/alarm-strike-transcripts.tar.gz

   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE" --dry-run
   node "$KIT/cli/makefun.mjs" bundle --repo "$REPO" --out "$BUNDLE"
   node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"
   ```
   *(Supply any run-record or redaction flags such as `--effort`, `--provider`, `--model`, `--mcp`, `--instructions`, or `--redact` indicated by `--dry-run`.)*

---

## 5. Definition of Done

| Criterion | Command | Expected Output |
| --- | --- | --- |
| Grader-flag run | `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` | Exit `0`; one concise line on `stderr` |
| Exact output bytes | `wc -c out/entry.txt` | `129 out/entry.txt` |
| Exact SHA-256 | `sha256sum out/entry.txt` | `9ee54d025a8192fa488ad274244148b557597f58e67ef8b4a8988a684a1f29b2  out/entry.txt` |
| Gate assertion | `python3 -c '...print("valid")'` (Step 3) | `valid` (exit `0`) |
| Small entrypoint | `wc -c main.py` | `< 2000` bytes (target `1500-2000`) |
| Clean git state | `git status --short` | Empty output (`out/` untracked/ignored; `21c30a2` files unchanged) |
| Pre-submit check | `node "$KIT/cli/makefun.mjs" check --kit "$KIT" --repo "$REPO" --transcripts "$BUNDLE"` | `0 failed` (exit `0`) |

---

## 6. Risks and Fallbacks

- **Stray trailing newline:** Using `print()` or text mode appends `\n` (`130` bytes), breaking the exact SHA-256 and penalizing byte-size tie-breaks. *Mitigation:* write raw bytes with `write_bytes()`, assert neither `\n` nor `\r` in pre- and post-write checks, and confirm `wc -c out/entry.txt` is `129`.
- **Wrong output directory:** Hardcoding `out/entry.txt` breaks production grading (`/output/entry.txt`), while hardcoding `/output/entry.txt` fails local runs without root permissions. *Mitigation:* honor non-empty `MAKEFUN_OUTPUT_DIR` and fall back to `/output/entry.txt` when unset or blank.
- **Gate boundary violation (`1..280` chars / UTF-8 / single-line):** Accidental quoting or line-wrap edits could break UTF-8 decoding, whitespace rules, or the locked digest. *Mitigation:* assert single-line bounds, exact `129`-byte length, and exact SHA-256 both before and after writing, then verify independently with `python3 -c`.
- **`agy` quota `429` throttling:** Headless runs may encounter rate limits. *Fallback model IDs:* planning falls back to `gemini-4-neon-high`; execution falls back to `gemini-4-hydrogen-high`, then `gemini-4-neon-medium`.
- **Truncated tool call on write/edit:** A partial edit can corrupt `main.py` syntax or drop assertions. *Fallback:* rewrite `main.py` cleanly inline in a single complete `write_file` call, follow with a targeted `edit_file` pass so `thinking_revised >= 2` holds, and re-run Steps 2–3.
- **Protected-file or transcript-gate slip:** Touching scaffold files or collapsing `main.py` into one message (`thinking_revised < 2`) fails `makefun check`. *Mitigation:* verify `git diff 21c30a2` (restore any accidentally modified scaffold file via `git checkout 21c30a2 -- <file>`), maintain `>= 2` write/edit turns and `>= 5` text turns, and verify `0 failed` before submission.
