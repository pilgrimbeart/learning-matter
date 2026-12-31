# Can one memory write another?

## Before running

A collision from (8,20) and (32,20) should leave a vertical trace. Following Study 11, expect some reinforcement, little coherent far-field growth. Use a new direction for subsequent waves, from (8,8), oblique to both the line and original axis. Compare A (collision, learning), B (same collision, frozen q), C (virgin, learning) on a 41 × 41 open sheet. Repeat 32 times with fresh draws shared across arms. Let flame die and fuel refill naturally. Record all three variables. Run seeds 2801–2806 at 10 ms and 2801–2802 at 5 ms, with 15 s gaps, plus a longer-gap check.

Test for the collision's influence outside every cell changed by the initial stimulus, then more strictly outside their full light footprints. Also test the downstream half x > 26, excluding original marks. Count absolute differences above 0.001 and signed mean changes. Small stochastic differences alone are weak evidence. Test whether a frozen wave from (20,3) to (20,37) can read anything after restoring the original sites to virgin q on all arms. Check the full arrival map too. Seek repeatable direction across independent sheets and new probe noise. No learning during reads. If there is a residual, compare it with a probe on the intact fields and with differences caused by ordinary noise.

## Before the isolation control

In the first sheet 118 cells changed during the initial collision. Their combined light footprints leave only 19 cells outside, so that stringent test has little power. To isolate the line, keep the collision's q values in columns 19–21 only and return the rest to virgin q before illumination. Compare to C using identical draws. After 32 waves, erase the entire central strip and also test on copies retaining differences only beyond x = 12–28 inclusive. Those retained sites are at least eight columns from the strip. Use the same probe as above and a second one along the right side from (32,3) to (32,37). Compare to a second virgin sheet given independent noise during the same 32 waves. Expect paired differences to be smaller than ordinary independent variation far from the line. Look for directional consistency across histories.

## Apparatus

The starting q is 0.30. One simultaneous pair of point strikes creates the mark. No prescribed line in the main experiment. B freezes immediately after the collision. A and C keep the local rule from [chain.py](chain.py). A cell checks incident light as its flame crosses 0.30 upwards. Only the excess over 4.5 lowers q, by 0.01 times that excess, with a floor of 0.22. No additional learning rule.

Each later tap comes from the same point. Emission noise is ±1%, update probability 0.8. Training wave n uses seed 1000 × sheet seed + n on all arms. Once all flames are out there is no illumination or ignition. Each cell just adds a fixed amount of fuel per successful update. We draw the number of such updates from the binomial distribution for the remaining quiet ticks, checking that **every** cell reaches full fuel before the next tap. The stored field alone carries information across trials. We use 19 s instead of 15 s in a paired repeat. Changing this gap after full recovery should have no effect when the next wave has its own matched stream.

The independent-noise arm starts virgin and uses training seeds offset by 100. For reads we freeze learning, start with full fuel and no flame and use the same new noise on both maps. Three probes per history use offsets 500–502. All times in the read table are milliseconds to first emission. A positive saving means the test arrived earlier. The extra probe directions and histories are comparisons on copies. They never train the original. The initial masks, selective erasures and choice of detectors belong to the apparatus.

## Before reversing the input

The first three isolated-line runs left many differences downstream and almost none upstream. Reverse the direction by moving the tap from (8,8) to (32,8) on the same initial line. Keep the noise in place, without reflecting any sheet or random array. Predict the asymmetry will reverse. Check seeds 2801 and 2802 at 10 ms and 2801 at 5 ms. This is a follow-up to an observed asymmetry.

## Before the single-column read

The signed profile shows an unexpected positive peak just upstream in column 18. Across the six 10 ms histories and both 5 ms runs it exceeds the change in column 22. This location was chosen after inspection. Transfer only column 18 to a blank sheet, comparing the isolated-line history against the corresponding column of C. Repeat at column 22. Read along each column from row 3 to 37 with three new noise streams (offsets 601–603). Predict an advantage for the upstream column. Include two new 10 ms histories (2807 and 2808) as a held-out test.
