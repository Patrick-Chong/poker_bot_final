# Offline hand review

Run the recorded scenarios from the repository root with Python 3.

    python3 -m unittest test_suite.test_run24

The seven snapshots in `test_suite/run24.json` cover five hands. Each contains reconstructed decision inputs, including estimated stacks, and the current engine output. A changed output warrants review. These are behavioural baselines, not labels of optimal play.

Use `hand_review.history.match_deals(lines, deals)` with a log and a mapping of hand IDs to six cards, such as `{2: "AcJhJd8s8h7h"}`. It matches unique hole-card sets and preserves source line numbers. Check the recording date, board, street and action order before accepting a match. Repeated hole-card sets are skipped. The raw CALL label also represents checking when no bet is faced.

Use `validate(hole, top, bottom)` before replay. Boards are in deal order, with the flop first. `best(hole, board)` ranks exactly two hole cards and three board cards. Card notation uses T for ten and lowercase c, d, h, s for suits.

The replay helper handles flop and turn spots with known opposing stacks and no short all-ins. Its turn history assumes a checked-through flop or a Hero bet with no opposing raise. It does not launch the desktop application. Keep recordings, logs and session databases local.
