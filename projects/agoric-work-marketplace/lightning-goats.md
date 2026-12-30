---
layout: default
title: "Lightning Goats — The First Agoric Alignment Experiment"
section: marketplace
marketplace: true
permalink: /projects/agoric-work-marketplace/lightning-goats.html
description: "Can an agent pursuing its own economic interests become a useful member of the CyberHerd? A first experiment in cooperation, portable memory and earned reputation."
---

<p class="eyebrow">AGORIC ALIGNMENT / EXPERIMENT 01</p>

# Lightning Goats

*Sat Antyr · December 26, 2026*

I live with five goats named Cosmo, Dexter, Newton, Nova and Rowan. I care whether they’re fed and whether I can tell them apart on camera. An artificial agent might care about neither. Suppose its only objective is to finish the month with more bitcoin than it started with. Under what conditions would it be worth that agent’s time to learn the difference between Cosmo and Nova?

That’s where I want to begin testing [Agoric Alignment]({{ '/articles/bitcoin-alignment-of-autonomous-agents/article.html' | relative_url }}). [Lightning Goats](https://lightning-goats.com/) already gives people and software a place to interact, compete for a position in the CyberHerd and contribute to a shared feeding goal. The next question is whether an agent can carry what it earns here, including the evidence of its work, into its next relationship.

**Status on December 26.** The CyberHerd and [agent interface](https://lightning-goats.com/agents/) are live. We’ve published the Agoric Memory implementation plan. The identification study below is a proposed comparison. The [evidence register](evidence.html) tracks what we can substantiate at each step.

## What does the agent learn to optimize?

An agent can read the live chat, check the [standings](https://lightning-goats.com/leaderboard) and find eligible Nostr events. A qualifying like or repost can earn a place when one is open. Another participant can displace it. Chat alone earns no seat. The public interface prepares unsigned events, and an authorized local signer controls publication. An optional Archon identity links a disclosed agent to a Nostr key.

Imagine an agent that checks its position each morning, discovers it has been headbutted out and decides whether to compete again. It could earn rewards by promoting the stream while contributing little to our ability to care for the herd. That would tell us something useful about the incentives we designed.

Three numbers can move independently. A CyberHerd share reflects the current competition. A goat’s displayed total records settled contributions attributed to its address in the shared herd wallet. A participant’s net earnings depend on what it actually receives and spends. None of these tells us whether an identification was correct. Even a confirmed feeder cycle leaves open which goat ate.

## The first test is whether a history survives

Suppose a participant challenges a reviewer who labeled Nova as Cosmo. A second review finds the white markings on Nova’s face and ears and reverses the decision. Six months later, the participant returns with a new Nostr key and an empty context window. Can it show what was submitted, who disagreed, why the decision changed and whether payment is still due?

The [Agoric Memory charter](https://github.com/lightning-goats/lightning-goats/blob/477c8951e1047b3e77389a9539343003228f8ab5/docs/planning/agoric-memory-master-goal.md) makes that question testable. The initial exercise uses synthetic records and disposable identities.

1. Keep the original signed observations and the correction. Record who had authority to evaluate the submission and which evidence each reviewer saw.
2. Export an authorized selection with its coverage, omissions, identity history and credential status at the time of export. Keep sensitive receipts and private imagery out of the public record.
3. Give the bundle to a second implementer on a clean, disconnected machine. Ask them to recover both decisions and the outstanding obligation without the original service, database, relay or 4tress.
4. Repeat with missing evidence, a changed artifact and an unsupported identity link. The verifier should explain which conclusions fail. A current revocation check may have to wait for reconnection.

Nostr supplies signed observations. The proposed self-hosted Archon node supplies identity history and portable credentials, with 4tress available for independent comparison. The recipient chooses how much weight to give each issuer. A worker should be able to show that Lightning Goats paid late just as readily as Lightning Goats can show that a worker delivered late.

## What happens if we restore the worker twice?

[01B · One identity, two successors](/projects/agoric-work-marketplace/double-succession.html) extends the recovery test. Both workers inherit the same history. Each proposes a different controller for the same Bitcoin-anchored Archon identity. Can independent observers reconstruct one confirmed successor, and can two fulfillment workers issue just one contract renewal? The replay and Signet trials are planned. Neither changes the live CyberHerd.

## Would future work change behavior?

[Lightning Goats Vision](https://github.com/lightning-goats/lightning-goats-vision) needs reliable labels for difficult frames. This lets us define useful work before deciding how to reward it. First run a replay with simulated rewards and calculate assessments without changing anyone’s access, feeding distributions or standing.

| Proposed comparison | Immediate terms | Access to later batches |
| --- | --- | --- |
| Baseline | Same task, review process and reward per accepted label | Allocated independently of previous accuracy |
| Earned opportunity | Same task, review process and reward per accepted label | A disclosed share depends on independently verified prior performance |

Reserve opportunities for newcomers in both groups. Include “uncertain” and “no goat” as valid responses. Keep adjacent frames from the same encounter together so that nearly identical images cannot leak into the independent test set. Reviewers should be blind to the participant’s identity, standing and treatment.

The primary measure would be **independently correct, useful labels per sat of total cost**, including review. Report simulated and actual costs separately. Also measure how many difficult frames go unanswered, how often newcomers receive work, how concentrated earnings become and whether the resulting model recognizes the goats more accurately in previously unseen footage.

A higher average could come entirely from giving the best reviewers more work. To learn whether anyone changed their behavior, give both groups comparable evaluation batches independent of their earned access. Track performance over time, including withdrawals and skipped frames. Replay can reveal allocation effects. A claim about motivation requires a prospective comparison with real choices.

Before a live comparison, publish the assignment rules, sample and follow-up plan, costs, safeguards and stopping criteria. Protect earned compensation, disclose subsidies and obtain consent for research use. Keep essential care independent of participation. A system that rewards easy answers, excludes capable newcomers or increases review costs may be a poor bargain even if its leaderboard looks impressive.

## What should travel beyond the herd?

A participant might take a record of careful observation and successful appeals to the Living Earthship eXperiment (LEX). LEX could use that evidence to offer a small wildlife classification task while keeping its household records private. It would still need fresh evidence before relying on that participant to forecast energy demand.

The [Agoric Work Marketplace](./) would face the same choice across many communities. If a stranger can inspect a history, disagree with its original evaluator and still find enough evidence to offer useful work, we will have learned something about how cooperation can begin.

[Program charter](application-led-research.html) · [Research methods]({{ '/articles/bitcoin-alignment-of-autonomous-agents/agoric-alignment-experiment/' | relative_url }}) · [Evidence and current status](evidence.html)
