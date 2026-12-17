# BinCount · Prototype funding decision

**Recommendation — fund a bench trial, defer tooling.** Workshop staff can count a bin by teaching 25 matching parts and adding the rest. An ESP32 divides the stable net weight by the learned unit weight. A removable tray returns the batch to storage.

|Decision point|Evidence|
|---|---|
|Capacity|5 kg payload plus 0.7 kg hardware allowance on a 10 kg bridge leaves 4.3 kg static headroom. Corner loading still needs approval.|
|Count quality|At 100 nominal 4 g pieces and 0.5% mass variation, <!-- dw:p:scale.trials -->10,000<!-- /dw --> of 10,000 simulated batches were exact. At 2% variation, 8,395 were exact. Assumes an ideal bridge: repeatability worse than 0.18 g RMS misses 95%.|
|Power|Estimated 9.41 hours versus an eight-hour goal. A 20% load increase loses that margin.|
|Economics|At 1,000 units, <!-- dw:bom_total -->$38.50<!-- /dw --> BOM, <!-- dw:landed -->$43.12<!-- /dw --> landed, <!-- dw:quoted_pct -->0%<!-- /dw --> quoted. <!-- dw:retail -->$98<!-- /dw --> direct fits the model. Retail distribution misses its cost ceiling by $10.78.|

A fresh reviewer found six issues. The revised firmware guards against loaded re-tare and stuck ADC lines. It also requires a second check mass. The animation now samples at the correct rate. Bench proof is pending.

**Three risks drive the decision.** Lot variation or drift can change the rounded count. An off-center load can exceed the beam's moment limit. Unquoted components can erase direct margin.

|Next step|Planning allowance, USD, unquoted|
|---|---:|
|Obtain beam moment rating and production quotes|$0 external spend|
|Build a wired weighing rig with independent standards and run blind counts|$150|
|Fit the tray, qualify the battery circuit and run full-shift trials|$100|

Allowances exclude labor, instrumentation and tooling. Nothing ordered. [Full audit](10-design-audit.md)
