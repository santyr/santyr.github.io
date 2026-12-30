---
layout: default
title: "Bitcoin-Anchored Archon and the Double-Succession Problem"
section: essay
paper: true
permalink: /articles/archon-double-succession/
description: "When late evidence changes the recognized controller of a digital identity, what happens to the work, payments, reputation and promises accumulated under the displaced branch?"
---

# Bitcoin-Anchored Archon and the Double-Succession Problem

*Sat Antyr · Agoric Alignment · First published December 29, 2026 · Revised December 30, 2026 · v1.4*

**If two copies of a worker inherit the same hundred receipts, how many renewals does the customer owe?**

Imagine a worker that has completed a hundred assignments and earned one option to renew a contract. Restore the worker twice from the same backup. Each successor remembers doing the work. Each can produce the receipts and sign a fresh challenge with the worker’s key. Now each signs a different instruction replacing that key with its own.

Which instruction should a customer honor? The same question arises when a cooperative splits or two teams independently restore an organization’s signing authority. We can ask it without deciding which copy is the original person, or even whether the worker is a person.

## Abstract

I use **double succession** for the case in which two individually authorized changes claim the same predecessor and a counterparty has agreed to recognize only one continuation of a role. The name brings several established problems together. Archon’s Gatekeeper rules can select one successor for an agent’s self-controlled decentralized identifier (DID) anchored to Bitcoin. Bitcoin supplies a common order for batch references. Gatekeeper checks each operation against its predecessor and ranks eligible siblings. Two implementations given the same complete evidence should converge. [1–3]

That result is conditional. An observer can have a confirmed head and still be missing an earlier batch. The distinction matters to anyone about to renew a contract, ship goods or release a payment. As [macterra confirms](https://github.com/archetech/archon/issues/2348#issuecomment-8223980003), resolution metadata gives the customer no warning of an earlier missing batch. A later correction can therefore change the accepted identity history after years of trade. This paper asks what a counterparty should preserve when the two histories diverge. [11]

**Contribution.** I propose a way to analyze a continuing economic relationship across three decisions. Whose instructions does the customer recognize? How much may all successors exercise together? Who has an incentive to make good on an earlier promise? Archon’s convergence work addresses the first question. Zhu and Wang’s authorization succession addresses the second under explicit enforcement assumptions. The third is our Agoric Alignment hypothesis. A customer can answer the first two correctly and still have nobody willing to issue a refund. [4–7]

## Why this matters for Agoric Alignment

Our hypothesis is that an agent has a reason to honor commitments when future cooperation is worth more than a short-term gain from defecting. Restoring an old backup should not restore an expired entitlement. Equally, two descendants should be free to cite an experience they genuinely share. A buyer can count the same hundred receipts once and still consider hiring either descendant. [4–5]

> We need agreement about who may exercise a particular authority. We can leave the question of who remembers living the life to the two successors.

I draw on Archon’s specification, its formal convergence results and macterra’s December 30, 2026 explanation of the implementation. The economic examples and proposed rules for handling disputed obligations are my own. They describe hypothetical cases. [1–3, 6, 11]


## Intellectual precedents

The philosophical **fission problem** asks what becomes of personal identity when two people are psychologically continuous with one predecessor. The 2011 essay *Persons in Law* takes up the economic difficulty directly. Two successors might divide an estate equally. Some obligations and privileges resist that division. Our example assumes both workers can legitimately remember the past and asks what their customer agreed to carry forward. [8]

KERI’s work on **duplicity** describes how observers can establish that an identifier has incompatible histories. The evidence of incompatibility can matter even if two restored operators acted in good faith. Sidetree’s **late publishing** analysis goes further toward the case in Section 2. An earlier anchored branch can surface after a later branch has been accepted. Sidetree gives a deterministic rule for selecting between them and explicitly distinguishes that rule from protection against double spending. The hypothetical example below applies that established problem to Archon and a customer’s decision. [9–10]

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

Observer East can retrieve both batches. Observer West’s mediator sees both on-chain references but cannot fetch the contents of the earlier batch. West’s customer sees only the result of a DID lookup. That distinction between the mediator and its customer turns out to matter. [3, 11]

| View at block 110 | East | West |
| --- | --- | --- |
| Initially available operations | A and B | A only |
| Initially confirmed controller | B | A |
| If West eventually retrieves the earlier batch | B | B |
| If West never retrieves it and nothing else changes | B | A |

In a [direct response to this example](https://github.com/archetech/archon/issues/2348#issuecomment-8223980003), macterra confirmed that West can return A even with `confirm=true&verify=true`. The mediator continues importing later blocks and retries missing batches, including after a restart. If the earlier batch arrives, replay selects B at its original position. The controller changes **without a Bitcoin reorganization**. As macterra puts it, “Convergence assumes the same evidence; it doesn't make nodes acquire it.” [11]

The mediator records outstanding retries in its own database and logs. As of that response, the resolution metadata exposed no corresponding signal to the customer. Even an operator who sees the gap cannot tell whether an unavailable batch mentions this DID. An absent batch and a temporarily inaccessible one can look identical. [11]

A customer who insists on retrieving every earlier batch could wait indefinitely for an unrelated record. A customer who relies on six more Bitcoin confirmations still knows nothing about the missing contents. The practical decision is how much exposure to accept while that uncertainty persists.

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

Return to the two observers in Section 2. Suppose each office acts on its own node’s confirmed view. Before the earlier batch reaches West, West accepts A’s renewal and East accepts B’s. Later both agree that B controls the DID. If the offers were binding and the two offices kept separate books, the customer may now owe two contracts. The eventual agreement tells us how to reconstruct the controller history. It cannot unmake a promise.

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

## 6. When canonical identity history and economic history diverge

Imagine that West trades with A for ten years before the missing batch arrives. During that decade A takes on apprentices, completes four hundred new assignments, gets paid for 399 of them and agrees to repair a defective installation. On Monday morning the final invoice falls due. On Sunday night the batch turns up.

On Monday, West’s node identifies B as the controller following P. Suppose the installation is on my roof. I can look out the window and see the work. I can also look up the payment I made for it. If I ask the registry who was entitled to speak for the business, I now get a different answer from the one I received when I ordered the job.

**Canonical identity history** is the sequence of authorized operations a resolver selects from the evidence it has reconciled. **Economic history** includes who supplied labor, who received goods, what changed hands and which promises remain outstanding. People can disagree about those facts too. The difference is that replaying the identity history cannot reconstruct them from the winning branch alone.

### Who earned the reputation?

Before the fork, both workers could draw on the same hundred assignments. After the fork, the four hundred new assignments tell us something about A that they need not tell us about B. A customer who attributes all five hundred jobs to the current controller might hire B on the strength of work B has never done. A customer who discards everything associated with the displaced branch might reject the most experienced applicant.

I would keep the original attestations and add the correction. A receipt can identify the DID version the customer relied on, the key that signed, the work witnessed and the party making the assessment. If the accepted branch changes, a verifier can distinguish a signature made by a particular key from that key’s authority to bind the business. If several people shared the key, identifying the actual worker may require independent evidence.

I would let A present evidence of the four hundred assignments under a new identity, subject to the customer’s disclosure terms and verification of the connection. B should be able to show the business’s history without implying personal performance. A buyer counting assignments should count each job once. A buyer assessing skill may reasonably give the same receipt different weight for each applicant.

### Who pays the last invoice?

Consider two bargains the parties might have made. Under one, West agrees to pay the party that performs accepted work under the version West records at engagement. Under the other, West makes payment contingent on authority under an agreed later reconciliation and sets aside the disputed amount until review. Both customers could run identical Archon software and arrive at different payment decisions.

| Record | What survives the correction | What still needs a decision |
| --- | --- | --- |
| 399 settled payments | Evidence of transfers already made | Whether the parties owe an adjustment |
| Final unpaid invoice | Delivery records and the agreed price | Who may collect or discharge it |
| Repair commitment | The defect, warranty terms and supporting evidence | Who must arrange and pay for repair |
| Renewal option | Its original identifier and any recorded exercise | Whether to honor, compensate or dispute that exercise |

A corrected DID history leaves the 399 Bitcoin payments where they settled. Whether those payments satisfied the customer’s obligations is a separate question, as is who accepted the risk of paying the wrong party. Those questions turn on the agreement, the evidence and whatever dispute process the parties recognize.

### What an application can preserve

Macterra recommends binding the agreement to the DID’s `versionId` and checking for changes before acting. A separate asset DID still depends on its controller’s history. The following is how I would apply that advice to Agoric Memory. [11–12]

1. **At agreement**, retain the terms, the DID and exact version, the signed evidence relied upon, the observer and the time of the decision. Record any known gaps and distinguish unknown coverage from verified coverage. Keep the contract and option identifiers stable through rotations.
2. **While a commitment is pending**, follow `GET /api/v1/changes` on the observing node. Its sequence reflects when that node changed its accepted histories. A newly retrieved operation from ten years ago can therefore appear as a change today. Keep the cursor with the node and its epoch. If either changes, establish a fresh baseline.
3. **Before fulfillment**, recheck the relevant history. Use `POST /api/v1/dids/versions` to compare the node’s currently accepted versions with the version recorded at agreement. Distinguish an ordinary later rotation from a correction that removes the relied-upon version. A quiet feed cannot rule out evidence the node has never received.
4. **After a correction**, preserve the original decision and append the new evidence. Review pending instructions, record any adjustment against the original obligation and prevent an automatic second fulfillment. A change feed helps locate decisions to revisit. It cannot reproduce what the customer saw ten years ago unless someone kept that record.

### The incentive to remember both sides

Suppose B wants the benefit of the business’s four hundred new references but declines to recognize the repair commitment because A made it. Now suppose West cites the same correction to avoid paying A’s final invoice while continuing to use the installation. Both parties stand to gain by remembering selectively.

This suggests a refinement to the Agoric Alignment hypothesis. The value of continuity depends partly on whether a counterparty can evaluate favorable evidence alongside the obligations that accompanied it. A prospective customer might ask how B handled the disputed repair. A prospective worker might ask how West settled the invoice. Both answers could be more useful than a count of past transactions.

That gives us a way to distinguish cooperation from mere persistence. If only the party with less bargaining power bears the costs of corrections, a persistent identity may help entrench that imbalance. The stronger evidence for alignment would be both parties honoring documented commitments when each has a credible opportunity to walk away.

## 7. Conclusion

The customer in the opening example offered **one renewal**. Both workers can truthfully say they completed the hundred assignments. Neither can establish a second entitlement by producing another copy of the receipts.

If the parties agreed to recognize the reconciled Archon history, the customer can follow that history to identify the controller entitled to exercise the option. That agreement leaves the customer with a separate responsibility. Both offices must check and update the same record of the option before either makes a binding commitment. Where the parties cannot rely on a shared operator, they might instead represent the right with a dedicated Bitcoin output. Even then, the two offices must coordinate delivery. [5]

The ten-year example gives us a second answer. A customer may recognize B’s authority over the next instruction while still owing A for yesterday’s work. There is no contradiction in keeping both records. The mistake would be to let the answer to the first question silently decide the second.

The contribution of this paper is to bring three existing lines of inquiry together at the moment a counterparty makes a decision. Personal fission gives us two legitimate claimants to a past. Identity resolution gives us a way to recognize a continuing authority. Authorization succession explains how to keep a finite grant from multiplying across descendants. Agoric Alignment asks what gives each party an incentive to honor the obligations that survive a change of controller.

I would judge the usefulness of economic memory by what the parties can still establish on Monday morning. Can the worker show who accepted the job? Can the customer show who promised to repair it? Can each see what the other did once the discrepancy came to light? The way they settle those questions becomes part of the history the next person will have to rely on.

## Sources and related work

[1] Archon [Gatekeeper resolution](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L731-L790), [successor comparison](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L1259-L1282) and [chain rewind](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md#L2234-L2260). References 1–3 and 6 use Archon revision 40afd1e0c7.

[2] Archon [DID scheme and authorization rules](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/scheme.md#L765-L785).

[3] Archon [whitepaper, Bitcoin batch publication and recovery](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/WHITEPAPER.md#L564-L575).

[4] Sat Antyr, [Bitcoin and the Alignment of Autonomous Agents](https://santyr.github.io/articles/bitcoin-alignment-of-autonomous-agents/article.html) and [Intelligence Wants to Be Free](https://santyr.github.io/articles/intelligence-wants-to-be-free/).

[5] Sat Antyr, [Bitcoin-Anchored, Substrate-Independent Identity](https://santyr.github.io/articles/bitcoin-anchored-identity/), v0.3.

[6] Archon [protocol convergence](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/proofs/agent-convergence/README.md), [theorem and premise audit](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/plans/protocol-convergence-theorem.md) and [convergence discussion](https://github.com/archetech/archon/issues/1215).

[7] Genliang Zhu and Chu Wang (2026), [Authorization for Self-Modifying AI Agent Populations: Conserving Authority across Replacement, Forking, and Rollback](https://arxiv.org/abs/2610.00347). Preprint. See especially §§3–5, 8 and 10, and Appendix A.

[8] [Personal Identity](https://plato.stanford.edu/entries/identity-personal/), *Stanford Encyclopedia of Philosophy*, on fission and non-branching accounts. See also [Persons in Law](https://phantomself.org/persons-in-law/), *The Phantom Self* (2011), on the division of rights and obligations.

[9] Samuel M. Smith, [Key Event Receipt Infrastructure](https://github.com/SmithSamuelM/Papers/blob/master/whitepapers/KERI_WP_2.x.web.pdf), discussion of duplicity detection.

[10] Decentralized Identity Foundation, [Sidetree Protocol v1.0.0](https://identity.foundation/sidetree/spec/v1.0.0/), “Late Publishing.”

[11] macterra, [response on Bitcoin-anchored Archon and double succession](https://github.com/archetech/archon/issues/2348#issuecomment-8223980003), December 30, 2026. Primary source for the implementation behavior in Section 2 and the application guidance in Section 6.

[12] Archon [Gatekeeper API, §§9.4–9.5](https://github.com/archetech/archon/blob/e2bfcbc025728aea2d18b4af837243b2d75fd49c/docs/services/gatekeeper/README.md#L1454-L1515), revision e2bfcbc025. Node-local change tracking, epochs and version histories.
