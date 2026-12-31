# Before running

Try one local change to the original learning rule. On an upward crossing of flame 0.30, lower q as usual if incoming light exceeds 4.5. If it is weaker, raise q in proportion to the shortfall, with the same gain 0.01. Keep q in [0.22, 0.30]. No second persistent state, decay during silence, special geometry or resets for this rule. Compare the original and a passive alternative with exponential loss of stored change (half-life eight normal training intervals, 120 s). This is one passive rate, not an optimised benchmark.

Train 12 vertical marks, 12 horizontal, then 12 vertical again. That is, strike the two opposite source points once per lesson, rotate the pair by 90 degrees after each block. Let fuel refill fully for 15 s between launches. Predict that signed learning reduces background, decreases the old mark and switches faster than the original. It may also erase too aggressively or fail to escape saturation if lowered q boosts incoming light. Track both line strengths off the intersection and the entire q map. Probe the two axes on fresh frozen copies at each block end and after the first conflicting example. Score whether the latest axis gives earlier light at the opposite detector. Use the same probe noise in rotated coordinates. Also test a long silence. Pilot seed 3101 at 10 ms, then independent histories, mirrored inputs and a 5 ms step. Keep failed pilots. No feedback from these measurements.

## After the first pilot, before timing measurements

The signed rule reduced background but the first line stayed strong and the second barely formed. Hypothesis: the first line emits early and neighbours light each other before the sample at 0.30. Replay the first post-training lesson with thresholds frozen. Measure incoming light at flame 0.30 and at each cell's own q, comparing reinforcement with contradiction. Predict that sampling earlier will reduce the lock-in of the old line. Compare a signed rule sampling at q against both original sampling rules.

In the signed pilot 27 of 29 near-floor cells on the original line still saw more than 4.5 when the input switched. Sampling at q instead put all 29 below threshold, but also most cells during reinforcement. Test early sampling literally, including possible repeat crossings when q rises. Also test a sliding light criterion at the original 0.30 crossing, 4.5 + 25 × (0.30 − q). The criterion reaches 6.5 at the floor, near the old line's measured 6.62 on reinforcement versus 5.50 on contradiction. This is pilot-derived. Neither variant adds cell state.

## Before confirmation

Adaptive sampling at fixed flame appears to retain part of the old line after one contradictory lesson, then switch. Early sampling appears to erase almost everything on the first contradictory example. Confirm original, signed, passive, early and adaptive on seeds 3102–3105 alternating the starting orientation at 10 ms. Repeat 3102 and 3103 at 5 ms. Test passive versus adaptive with eight minutes of silence after lesson 12 and a continuing input rotated 90 degrees. Score detector times in addition to stored orientation. Use three matched probes per block end for the leading rule. Check that reversals repeat without clearing the sheet. No pilot included in confirmation averages.

## Before the interference challenge

The adaptive pilot needed three opposing examples to cross over. Does it distinguish contradictory evidence from ordinary traffic? From the lesson-12 checkpoint give each adaptive sheet either 8 minutes of silence, 4 more matching pairs, 4 orthogonal pairs, or 4 single taps, each from just one member of the original or orthogonal pair. No other changes. Compare the remaining strength of the old line and the frozen timing difference. Expect silence to preserve the mark but single waves to weaken it. Include the same silence on the passive arm. Test the adaptive rule out to 10 alternating blocks on the first new 10 ms history.

## Before the control for equivalent decay

Writing m = 0.30 − q exposes a confound. The adaptive rule is m' = clip(0.75m + 0.01(L − 4.5)). It includes 25% loss per qualifying event. Compare m' = clip(0.75m + 0.01 max(L − 4.5, 0)), which retains the same loss but ignores how far weak light falls short. Also try passive loss of 25% per 15 s instead of the slower baseline. Predict some reversal from faster forgetting alone. Test histories 3102 and 3103 at 10 ms and 3102 at 5 ms, including one frozen probe per checkpoint. This is a mechanistic check, separate from the main five arms.

## Before the switch-time read

The adaptive q maps change their stronger line on the third opposite lesson at 10 ms. Use the same frozen probe stream as the first read to locate the first reversal of the travel-time advantage on both transitions. Expect a similar crossover, perhaps a lesson later. For a fair cross-rule timing comparison use one identical stream for every method, and reserve the additional adaptive probes for sensitivity. Check that the stored map alone accounts for this response on fully recovered read copies.

## Before the control for destructive reads

The simple per-event discount and fast passive loss both reverse on the three matched histories. Compare retention after four single taps on those same histories. Predict the per-event discount retains more than the signed adaptive rule because it penalises weak light less. Test top-only or left-only as appropriate to each orientation, and four conflicting pairs for comparison.
