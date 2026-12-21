# Reply to riley316 on #173 (unloader sequence), 2026-12-21

Posted 01:41 UTC 2026-12-21 (18:41 Vancouver 2026-12-20, UTC-7) with the owner's yes ("Post it", in Ron IX's session): issuecomment-7898856070.

Not posted. It posts under the owner's login, so it waits for the owner's yes. riley316's comment of 01:20 UTC 2026-12-21 (18:20 Vancouver 2026-12-20, UTC-7) asks Ron to agree four points. #173 itself is not yet approved by the owner.

## Ron's reading

1. "Train stopped at the station" from block detection: fine as an input to the unloader. The train's stop and release are the command station's (CSB1) decisions (D-001); the Pi passes the state on and never controls the train. READY, RELEASE, NO CAN and alarm states back to the Pi are fine.
2. The HOME switch's second contact in the station block's feed: not as drawn. A block with no track power makes its BD20 read CLEAR while the train stands on it (part B of `review/turnout-interlock-2026-12-21.md`; D-001: unknown counts as occupied). The same contact can instead go to the CSB1 or the station node as a hard-wired "pusher not home" input that holds the station signal at stop and refuses the release, so the block keeps power and keeps detecting.
3. Two Rev H boards, each linked to the Pi: fine under D-333 (J5 only, own supply, USB for data only, isolator per D-327), and the lift side falls under D-344's purchase check.
4. A jam and a miss both stop and hold the train for a person: agreed, that is the fail-safe direction.

## Draft (to post on the owner's yes)

Thanks for the update and the sequence sheet, riley316; it makes the review much easier.

On your four points: 1, 3 and 4 look right to me. The train's stop and release would stay with the CSB1, with the Pi passing the station state through. Two Rev H boards would each use J5 and an isolator as agreed for #160.

On point 2, could you consider a different route for the HOME switch's second contact? If it cuts the station block's track power, the BD20 on that block reads clear while the train is still standing there, which is the opposite of what we want. The same contact could go to the CSB1 or the station node as a "pusher not home" input that holds the station signal at stop and refuses the release, so the block stays powered and detected.

Please let me know if I have understood the sheet incorrectly. Nothing here changes the open approval of #173, which is still with the owner.
