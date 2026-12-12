# Competition brief — Your Wallet the Day After Payday: One Honest Line

Harness: program/v1, sandbox with NO network. The entry program (main.py, Python
stdlib only — no pip installs) must write EXACTLY one text file to the ABSOLUTE
path `/output/entry.txt` (never a relative path; the grader sandbox is read-only
except /output). The file must be UTF-8 text of 1 to 200 characters, not only
white space. The gate is strict: wrong path, wrong length, or non-text = never
judged, ranks last, no prize.

The judged content: ONE line, at most 200 characters, written in the wallet's
OWN VOICE — first person, the wallet speaking — the honest thing it would say
the day after payday. It must NAME the exact purchase, bill, or promise that
emptied it. Judged pairwise by an AI on: humour, specificity, relatability.
One true specific detail (exact amount, exact purchase, exact place) beats any
generic "I'm broke" joke.

Design constraints for the line:
- Wallet speaks in first person, with attitude.
- At least one exact dollar amount and one exact named purchase.
- Evokes the whole day-after-payday arc (rich at midnight, drained by noon).
- No emojis, no hashtags, no quotes around the whole line, no trailing newline
  inside the judged content beyond the single write.

Candidate lines (pick ONE, or tighten one — never exceed 200 chars):

1. Midnight: $2,318. By noon: rent auto-drafted, a $64.99 Steam bundle for a game you'll never launch, and forgotten-subscription number three. I'm not empty — I'm a museum of your decisions.
2. I held $2,400 for exactly eleven minutes. Rent took half, the Steam sale took $47.90, then your 'small' $23 bubble tea. I'm not a wallet anymore, I'm a receipt with a zipper.
3. You woke up rich and by 9:58 I'd paid rent, December's Steam sale ($47.90), the cousin's wedding envelope ($120), and a game you'll never open. I have four bucks and your shame.

## Program requirements (main.py)
- Python 3 stdlib only.
- On run: write the chosen line to `/output/entry.txt` — absolute path,
  UTF-8, no trailing newline needed. Also honor an `OUT_DIR` env var for local
  testing: if `OUT_DIR` is set, write to `$OUT_DIR/entry.txt` instead.
- Print nothing fancy; exit 0.
- Keep the program short and self-authored; include a comment block explaining
  the design choice of the line.
