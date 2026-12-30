---
layout: default
title: "Bitcoin-Anchored Archon and the Double-Succession Problem"
section: essay
paper: true
permalink: /articles/archon-double-succession/
description: "Can copies of an agent share a past while only one inherits authority? A hypothesis about Archon, Bitcoin ordering and the evidence needed to act on a digital identity."
---

# Bitcoin-Anchored Archon and the Double-Succession Problem

*Sat Antyr · Agoric Alignment · December 29, 2026 · Discussion paper for Archon maintainers · v1.1*

**Can two copies of an agent inherit the same history while only one inherits the authority to speak for it?**

Imagine a worker that has completed a hundred assignments and earned one option to renew a contract. Restore the worker twice from the same backup. Each successor remembers doing the work. Each can produce the receipts and sign a fresh challenge with the worker’s key. Now each signs a different instruction replacing that key with its own.

Which instruction should a customer honor? The same question arises when a cooperative splits or two teams independently restore an organization’s signing authority. We can ask it without deciding which copy is the original person, or even whether the worker is a person.

## Abstract

I call this the **double-succession problem**. Two individually authorized changes claim the same predecessor, but the relationship calls for one continuing authority. My reading of Archon is that its existing Gatekeeper rules can already select one successor for an agent’s self-controlled decentralized identifier (DID) anchored to Bitcoin. Bitcoin supplies a common order for batch references. Gatekeeper checks each operation against its predecessor and ranks eligible siblings. Two implementations given the same complete evidence should converge. [1–3]

That result is conditional. An observer can have a confirmed head and still be missing an earlier batch. The distinction matters to anyone about to renew a contract, ship goods or release a payment. The most useful question for Archon’s developers is what an application can learn about the completeness of the evidence behind a resolution.

## Why this matters for Agoric Alignment

Our hypothesis is that an agent has a reason to honor commitments when future cooperation is worth more than a short-term gain from defecting. Restoring an old backup should not restore an expired entitlement. Equally, two descendants should be free to cite an experience they genuinely share. A buyer can count the same hundred receipts once and still consider hiring either descendant. [4–5]

> We need agreement about who may exercise a particular authority. We can leave the question of who remembers living the life to the two successors.

This paper develops a hypothesis about economic identity from Archon’s specification and convergence results. The examples are hypothetical. No deployment or experimental result is claimed.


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

## 4. What I’d like the developer to review

**1. Is the scope right?** For two valid rotations of a self-controlled agent DID on one Bitcoin registry, is the ordering in Section 1 sufficient after replay? Is there another eligibility condition that changes the worked example?

**2. What can an application observe today?** Can an operator distinguish the last block scanned from the last block for which all earlier batches have been retrieved and processed? Can an unresolved batch be ruled irrelevant to a DID before its contents arrive?

**3. How should a relying party learn that a decision changed?** If a late batch replaces a previously confirmed controller, which existing API, journal or notification should an application use to find affected versions and reconcile pending commitments?

**4. What should remain outside the DID?** Would you represent a continuing contractual role with the agent DID, a separately controlled asset DID, or an application agreement referring to a specific version? Which choice preserves the distinction between a controller change and a transfer of obligations?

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