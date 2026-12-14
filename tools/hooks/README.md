# Hook formulas + hook scorer

`hooks.json` (26 hook formulas) and `hookscore.py` are copied unchanged from
https://github.com/Jakeschincariol/instagram-agent-skill (skills/ig-reel), MIT License,
Copyright (c) 2026 Jake Schincariol — see LICENSE in this folder. Pure Python, no network.

Use (MI, Dec 14): for every new Short / carousel cover write 5 hook candidates from different formulas
(spoken line + on-screen line of 6 words or fewer), then
`python3 tools/hooks/hookscore.py candidates.txt` and use the best one (score 70+ = STRONG).
The scorer catches weak hooks well but cannot pick between two decent ones — prefer the one
that is most concrete for CyRukh's audience. Never invent numbers to fit a formula
(Cost Confession, The Statistic, The Receipt need REAL figures — otherwise use another formula).
