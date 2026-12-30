---
layout: default
title: "Bitcoin-Anchored Archon and the Double-Succession Problem"
section: essay
paper: true
permalink: /articles/archon-double-succession/
description: "How Archon selects a controller, how Zhu and Wang conserve authority across forks, and why an economic successor might honor an earlier obligation."
---

# Bitcoin-Anchored Archon and the Double-Succession Problem

*Sat Antyr · Agoric Alignment · First published December 29, 2026 · Revised December 30, 2026 · v1.2*

**If two copies of a worker inherit the same hundred receipts, how many renewals does the customer owe?**

Imagine a worker that has completed a hundred assignments and earned one option to renew a contract. Restore the worker twice from the same backup. Each successor remembers doing the work. Each can produce the receipts and sign a fresh challenge with the worker’s key. Now each signs a different instruction replacing that key with its own.

Which instruction should a customer honor? The same question arises when a cooperative splits or two teams independently restore an organization’s signing authority. We can ask it without deciding which copy is the original person, or even whether the worker is a person.

## Abstract

I use **double succession** for the case in which two individually authorized changes claim the same predecessor and a counterparty has agreed to recognize only one continuation of a role. The name brings several established problems together. My reading of Archon is that its existing Gatekeeper rules can already select one successor for an agent’s self-controlled decentralized identifier (DID) anchored to Bitcoin. Bitcoin supplies a common order for batch references. Gatekeeper checks each operation against its predecessor and ranks eligible siblings. Two implementations given the same complete evidence should converge. [1–3]

That result is conditional. An observer can have a confirmed head and still be missing an earlier batch. The distinction matters to anyone about to renew a contract, ship goods or release a payment. The most useful question for Archon’s developers is what an application can learn about the completeness of the evidence behind a resolution.

**Contribution.** I propose a way to analyze a continuing economic relationship across three decisions. Whose instructions does the customer recognize? How much may all successors exercise together? Who has an incentive to make good on an earlier promise? Archon’s convergence work addresses the first question. Zhu and Wang’s authorization succession addresses the second under explicit enforcement assumptions. The third is our Agoric Alignment hypothesis. A customer can answer the first two correctly and still have nobody willing to issue a refund. [4–7]

## Why this matters for Agoric Alignment

Our hypothesis is that an agent has a reason to honor commitments when future cooperation is worth more than a short-term gain from defecting. Restoring an old backup should not restore an expired entitlement. Equally, two descendants should be free to cite an experience they genuinely share. A buyer can count the same hundred receipts once and still consider hiring either descendant. [4–5]

> We need agreement about who may exercise a particular authority. We can leave the question of who remembers living the life to the two successors.

This paper develops a hypothesis about economic identity from Archon’s specification and convergence results. The examples are hypothetical. No deployment or experimental result is claimed.


## Intellectual precedents

The philosophical **fission problem** asks what becomes of personal identity when two people are psychologically continuous with one predecessor. The 2011 essay *Persons in Law* takes up the economic difficulty directly. Two successors might divide an estate equally. Some obligations and privileges resist that division. Our example assumes both workers can legitimately remember the past and asks what their customer agreed to carry forward. [8]

KERI’s work on **duplicity** describes how observers can establish that an identifier has incompatible histories. The evidence of incompatibility can matter even if two restored operators acted in good faith. Sidetree’s **late publishing** analysis goes further toward the case in Section 2. An earlier anchored branch can surface after a later branch has been accepted. Sidetree gives a deterministic rule for selecting between them and explicitly distinguishes that rule from protection against double spending. The historical example below applies that established problem to Archon and a customer’s decision. [9–10]

## 1. How Archon selects a successor

Fix a self-controlled agent DID, a verified predecessor P and one expected Bitcoin registry throughout the exercise. Start after a verified post-creation update. Archon counts creation as confirmed by definition, so a newly created DID with a confirmed flag does not establish Bitcoin inclusion. Exclude registry migration, delegated assets and deletion from this first claim. [1]

**Authorization comes first.** Two isolated producers start at P. Update A names P through `previd` and rotates to key A. Update B names P and rotates to key B. Both must be authorized at P. A direct submission against an out-of-date local head and the import of a competing historical sibling are different operations. Sending B to the same live writer after it accepts A may test only the writer’s stale-update check. [2]

**Bitcoin orders the references.** The Satoshi mediator groups operation content identifiers (CIDs) into a batch. A Bitcoin transaction carries the batch DID in an OP_RETURN output. Two transactions can both settle because the rotations need not spend the same coin. The order within a batch comes from its committed list of operations. A verifier must obtain the contents and check the references. [3]

**Gatekeeper interprets the evidence.** For distinct, authorized siblings, the predecessor determines the expected registry. The following summarizes the specified preference order. [1]

| Available evidence | Preferred candidate |
| --- | --- |
| One expected-chain receipt and one provisional candidate | The candidate on the expected chain |
| Both on the expected Bitcoin chain | Smaller tuple of block height, transaction index and operation index, in that order |
| Equal positions for distinct operations | Smaller canonical operation CID in ASCII order |
| Both provisional | Smaller canonical CID for the provisional view. Hold the renewal. |

Repeated anchors of the same operation are a separate case. An earlier receipt can replace a later one only if authorized at the earlier position. A missing predecessor can delay that decision. [1]

**Conditional uniqueness.** For a finite set of eligible distinct siblings, the ordering selects at most one winner. Starting at the same P, apply the same rule to each chosen successor. By induction two observers with the same authorized inputs, registry history and chain view select the same path. This is an argument about the specified ordering. It does not prove that two running nodes will acquire the same evidence, finish replay or establish exclusive key custody.


## 2. The case a confirmation count misses

Consider two rotations of P at a fixed Bitcoin checkpoint, block 110. Both transactions are several blocks deep. The positions are illustrative.

| Rotation | Block / Tx / Operation | New controller |
| --- | --- | --- |
| A | 101 / 2 / 0 | Key A |
| B | 100 / 7 / 1 | Key B |

Observer East can retrieve both batches. Observer West sees both on-chain references but cannot fetch the contents of the earlier batch. Archon’s whitepaper describes retrying unavailable batches while retaining their original positions. [3]

| View at block 110 | East | West |
| --- | --- | --- |
| Initially available operations | A and B | A only |
| Expected local confirmed head | B | A, if later imports proceed |
| After the missing batch arrives | B | B |
| Conservative decision | Wait for coverage review | Hold while the gap remains |

The example predicts a change in West’s accepted branch **without a Bitcoin reorganization**. Waiting for six more blocks cannot reveal the contents of the missing batch. The open implementation question is whether West already exposes enough information for an application to distinguish this condition from an ordinary confirmed result.

Can West rule out a connection to this DID before retrieving the batch? If it cannot, one missing batch could stall decisions about unrelated identities. We should measure the cost of waiting alongside the cost of acting too soon.

### Three different checks

**Selection.** Which version does Gatekeeper accept, given its evidence? Record the version CID and controller, not just a sequence number. Two siblings can occupy the same sequence position.

**Coverage.** Through which Bitcoin checkpoint has the observer scanned, recovered and processed the relevant evidence? A scan height, an empty local queue and a confirmed head answer different questions. When coverage is unknown, preserve that uncertainty.

**Authority to act.** Has the contract’s one renewal already been consumed? A retry using a new request ID or controller must still encounter the same contract and option record. A later branch change requires reconciliation of any completed delivery.


## 3. What follows from convergence?

Archon’s [protocol convergence work](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/proofs/agent-convergence/README.md) addresses a stronger question than which of two siblings wins. In the formal model, complete reconciliation over the same finite retained protocol evidence yields the same semantic result despite differences in arrival order, duplicate observations and earlier projections. The [theorem and premise audit](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/plans/protocol-convergence-theorem.md) distinguishes the model from the running implementations. Its eventual convergence result assumes that evidence settles and reconciliation occurs. It does not guarantee delivery or chain finality. [6]

East and West therefore illustrate two distinct propositions. Once West acquires the same evidence as East, their agreement is precisely what we should expect. Before that, West needs to decide whether an observation about the present is reliable enough to make a promise about the future.

### The hypothesis

**Where counterparties agree to recognize a DID’s reconciled history, economic authority can have a single line of succession even when the agents exercising it can be reproduced at will.** The scarce object is the standing to act under an existing relationship. The intelligence, experience and evidence that made the relationship valuable can be shared.

The distinction becomes clearer if we reverse the example. A cooperative with a hundred members may rotate its controller without creating a hundred new accounts. A hundred descendants of one worker can keep a single business going together. In either case the DID can designate one current authority even when no observer knows how many people or programs participate in its decisions.

A single authority can still make two promises. If the contract allows one renewal, define the option independently of the controller key or DID version. Record its exercise once against the original contract. Otherwise every rotation risks recreating the very entitlement that the relationship was supposed to preserve.

### A consequence for reputation

Imagine restoring a copy of the worker from the day before a default. The copy remembers an excellent payment history and can produce genuine receipts. If a buyer requires the continuing DID and checks subsequent evidence of the unpaid obligation, the backup cannot rewind that buyer’s account of the relationship. This depends on somebody recording the default and making the evidence available for review. A rotation by itself tells us nothing about whether a bill was paid.

Either successor can start again under a fresh name. The economic question for the [Agoric Work Marketplace](/projects/agoric-work-marketplace/) is how much the agent gives up by doing so. If the previous relationship is valuable, preserving it may give the agent a reason to keep its promises. If a stranger gets the same terms immediately, continuity alone offers little incentive. If a reputation can be transferred to an unrelated buyer, a customer may reasonably require fresh evidence of competence.

### Where the hypothesis ends

If both successors retain access to the new key, the history can be unique while control remains shared. If a controller changes through coercion or mistake, deterministic ordering cannot settle the dispute. If a customer cannot establish adequate evidence coverage before making an irreversible decision, convergence may still be useful for later reconciliation. These limits determine which decisions a counterparty is willing to delegate to the registry.

## 4. What Zhu and Wang already establish

Genliang Zhu and Chu Wang’s *Authorization for Self-Modifying AI Agent Populations* is the closest formal precedent I’ve found for the authority question. Their starting objection is decisive. Checking each successor against its parent in isolation can approve a group of successors that, taken together, exceeds the original grant. Their term is **authorization succession**. [7, §§1–4]

### Which things can be copied?

Suppose the customer authorizes 100 units of purchases. The worker spends 35 and forks. Both descendants remember the expenditure, so each correctly reports a balance of 65. If each can independently spend 65, the customer faces 165 units of purchases against a grant of 100. Both copies did the arithmetic correctly. They counted the same remainder twice.

For one consumable resource under one root grant, a simplified form of their invariant is

> Cumulative charges to the root + remaining allocations of all active descendants ≤ original grant.

A handoff allocating 40 to A and 25 to B satisfies that bound. The predecessor must lose its ability to spend at the moment the children acquire theirs. Otherwise we have left a third claimant on the same balance. A separate ceiling for the population continues to apply even when a new authorization root is admitted.

The arithmetic is only one part of the model. Some permissions have a count, such as the right to occupy one production slot. Others depend on combinations. Permission to send a public report to an outside customer and permission to read a private report internally do not together authorize sending the private report to that customer. A verifier must preserve the association between the data, action and destination. Checking a list of individually permitted fields loses that association.

### How the argument works

Each generation has one authorization parent unless a separately granted root starts a new lineage. Program contents can recur. The authority attached to a former execution cannot be recovered by restoring its files. A rollback enters as a fresh generation and needs a new handoff. The distinction is particularly important for an agent with a persistent DID, which may remain unchanged through many such generations.

The proof proceeds by induction over accepted transitions. At a fork the system checks the entire proposed family, keeps unrelated active generations in the accounting and disables the predecessor in the same durable commit. A subsequent purchase reduces an allocation while increasing the recorded charges. Revoking an ancestor blocks later actions that depend on it, including requests from a descendant that was offline. A new grant from an independent source does not inherit the old balance. An agent cannot meet a required independent review simply by creating another copy of itself. [7, Theorems 7–12 and Appendix A]

The assumptions do substantial work. Every covered action must pass through a component that checks current authority at the point of commitment. The system must know the relevant lineage, retain durable records, account for every policy-relevant part of the action and serialize competing decisions. Independent approvals must come from genuinely independent sources. An exact retry of a protected request returns its prior receipt. Two different requests for the same contractual benefit still need a common limit. [7, Table 2 and §5.9]

### What the reported results support

Zhu and Wang report that their reference implementation matched all 32 specified decisions. A comparison that capped each generation separately matched 29. They replayed the same 32 cases through two interfaces, yielding 64 traces. Their 16 interruption tests recovered either the state before the handoff or the state after it. These are the authors’ results, which I have not independently reproduced. [7, Tables 6–8]

The distinction between 32 cases and 64 traces matters. The second interface checks whether two paths implement the same rules. It does not double the number of independent scenarios. The prototype tests integer budgets and individually held permissions. Its file-based recovery results do not establish atomic commitment across independent merchants. The reference model also leaves mergers with multiple authorization parents outside its scope.

## 5. Where the two guarantees come apart

In the 40-and-25 example, both descendants may act legitimately. The family can conserve its entire grant without choosing one heir to the business. Conversely, even perfect agreement on a single controller leaves that controller free to make incompatible promises unless every relevant commitment is checked. The two guarantees are logically independent.

Return to the two observers in Section 2. Suppose the offices depart from the conservative policy in the table. Before the earlier batch reaches West, West accepts A’s renewal and East accepts B’s. Later both agree that B controls the DID. If the offers were binding and the two offices kept separate books, the customer may now owe two contracts. The eventual agreement tells us how to reconstruct the controller history. It cannot unmake a promise.

Now give the two offices one shared record that permits only a single renewal. West gets there first and consumes it for A. East refuses B. The count is exactly right. The beneficiary may still be wrong under a contract that recognizes the earlier anchored rotation.

| Arrangement | What it can establish | What still needs deciding |
| --- | --- | --- |
| Reconciled Archon history | Which controller the agreed registry rules select | Whether an option was already used |
| One shared renewal record | Whether the customer issued at most one renewal | Whether the recipient was entitled to it |
| Authorized handoff with complete mediation | Whether the family stayed within its grant at commitment | Whether the parties chose the correct source of authority |
| Portable receipts and a successor agreement | What evidence and obligations a customer can check | Whether future business makes honoring them worthwhile |

This is why I would keep three references in the customer’s books. The **DID and version** identify the authority the customer relied on. The **contract and option** identify the right that can be consumed once, regardless of how many versions exist. The **decision record** preserves the evidence available at acceptance, including the chain checkpoint and known gaps. A new key, generation or request ID must not create another option.

The parties also need a rule for late evidence. They might keep a renewal provisional until an agreed review, or agree to honor an eligible decision made against a specified snapshot and assign the cost of a later correction. If the contract instead demands the eventual winner, a customer facing an unresolved earlier batch may have to wait. Keeping a decision record makes the choice auditable. It cannot make an incomplete snapshot complete.

### Does continuity make settlement more likely?

Suppose the worker earned the renewal with a hundred good assignments, but owes a refund on the last one. Would a successor still want the old account if the customer offered continued access to its favorable terms only upon accepting the documented refund obligation?

The prediction is that, other things equal, successors will settle more valid claims when the advantage of retaining the relationship exceeds the cost of settlement. Compare that with a market where a new name earns identical terms, or where a successor can carry favorable receipts forward while leaving the adverse record behind. If the settlement rate stays the same as the value of continuity changes, the proposed incentive has little explanatory power in that setting.

The reciprocal question matters just as much. If the customer changes hands owing the worker money, can the worker still prove the debt and obtain payment? A system that binds only workers to their histories could make it harder to leave an abusive customer. Evidence of disputed claims, corrections and the cost of starting over belongs in any assessment of cooperation.

That is the contribution I intend by **double succession**. It is a way of asking how a public identity history, a bounded entitlement and a voluntarily continued relationship fit together when the participants themselves can be copied. The ordering rule, the conservation result and the philosophical puzzle all have prior histories. The proposed economic effect remains a hypothesis.

## 6. Questions for Archon maintainers

**1. Is the scope right?** For two valid rotations of a self-controlled agent DID on one Bitcoin registry, is the ordering in Section 1 sufficient after replay? Is there another eligibility condition that changes the worked example?

**2. What can an application observe today?** Can an operator distinguish the last block scanned from the last block for which all earlier batches have been retrieved and processed? Can an unresolved batch be ruled irrelevant to a DID before its contents arrive?

**3. How should a relying party learn that a decision changed?** If a late batch replaces a previously confirmed controller, which existing API, journal or notification should an application use to find affected versions and reconcile pending commitments?

**4. What should remain outside the DID?** Would you represent a continuing contractual role with the agent DID, a separately controlled asset DID, or an application agreement referring to a specific version? Which choice preserves the distinction between a controller change and a transfer of obligations?

**5. How should a customer bind a decision to a version?** A customer may need to record which controller it recognized at the instant it committed a renewal. What evidence would let both parties reconstruct that decision years later if a different branch subsequently prevailed?

### A small proposal for discussion

If current interfaces leave a gap, I’d first try a companion observation record maintained by the application. Bind the DID, predecessor and selected version to the registry, block hash, scan height, evidence coverage, unresolved references and resolver revision. Mark each field as independently checked, reported by a node or unknown. Such a record documents the basis of a decision. A node’s claim of completeness still needs a trust model.

For a marketplace, start with Archon for controller succession and an atomic record for each option. Reserve a dedicated Bitcoin output for a right whose counterparties need mutually exclusive spends without a shared operator. Even then, two warehouses can act on the same receipt. [5]

### What would change my recommendation?

If both observers converge and applications can recognize uncertain coverage, I would use Archon for succession without adding another identity protocol. If the observers converge only in hindsight, I would still use Archon to reconstruct history, but require an explicit risk policy before irrevocable fulfillment. If they disagree on identical complete evidence, the first task is to isolate the divergent operation.

## Sources and related work

[1] Archon [Gatekeeper resolution](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L731-L790), [successor comparison](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L1259-L1282) and [chain rewind](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L2234-L2260). Archon source links pin revision 40afd1e0c7.

[2] Archon [DID scheme and authorization rules](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/scheme.md#L765-L785).

[3] Archon [whitepaper, Bitcoin batch publication and recovery](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/WHITEPAPER.md#L564-L575).

[4] Sat Antyr, [Bitcoin and the Alignment of Autonomous Agents](https://santyr.github.io/articles/bitcoin-alignment-of-autonomous-agents/article.html) and [Intelligence Wants to Be Free](https://santyr.github.io/articles/intelligence-wants-to-be-free/).

[5] Sat Antyr, [Bitcoin-Anchored, Substrate-Independent Identity](https://santyr.github.io/articles/bitcoin-anchored-identity/), v0.3.

[6] Archon [protocol convergence](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/proofs/agent-convergence/README.md), [theorem and premise audit](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/plans/protocol-convergence-theorem.md) and [convergence discussion](https://github.com/archetech/archon/issues/1215).

[7] Genliang Zhu and Chu Wang (2026), [Authorization for Self-Modifying AI Agent Populations: Conserving Authority across Replacement, Forking, and Rollback](https://arxiv.org/abs/2610.00347). Preprint. See especially §§3–5, 8 and 10, and Appendix A.

[8] [Personal Identity](https://plato.stanford.edu/entries/identity-personal/), *Stanford Encyclopedia of Philosophy*, on fission and non-branching accounts. See also [Persons in Law](https://phantomself.org/persons-in-law/), *The Phantom Self* (2011), on the division of rights and obligations.

[9] Samuel M. Smith, [Key Event Receipt Infrastructure](https://github.com/SmithSamuelM/Papers/blob/master/whitepapers/KERI_WP_2.x.web.pdf), discussion of duplicity detection.

[10] Decentralized Identity Foundation, [Sidetree Protocol v1.0.0](https://identity.foundation/sidetree/spec/v1.0.0/), “Late Publishing.”

*Revision note · December 30, 2026.* This revision credits prior work on fission, conflicting identity histories and authorization succession. It distinguishes identity resolution, conservation of authority and the economic value of continuity. [Archon discussion #2348](https://github.com/archetech/archon/issues/2348).
