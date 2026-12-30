---
layout: default
title: "Bitcoin-Anchored, Substrate-Independent Identity"
section: essay
paper: true
permalink: /articles/bitcoin-anchored-identity/
description: "A proposal for verifiable succession of economic authority among human, artificial and organizational agents, with a test plan for Agoric Alignment."
---

# Bitcoin-Anchored, Substrate-Independent Identity

*An application to Agoric Alignment*

Sat Antyr · December 29, 2026 · Research proposal v0.2

Companion to [Intelligence Wants to Be Free](/articles/intelligence-wants-to-be-free/) and [Bitcoin and the Alignment of Autonomous Agents](/articles/bitcoin-alignment-of-autonomous-agents/article.html).

## Abstract

If an agent can be copied, possession of its keys and recollection of its history cease to distinguish its successors. Yet two successors may legitimately cite the same experience while only one may exercise a particular contractual right. I propose separating the right from the question of which successor is the original agent.

I propose evaluating Bitcoin-anchored Archon first for the succession of an identity. Archon can select one accepted branch from competing signed updates using their order on Bitcoin. A separate contract rule decides whether that identity can exercise a right. When the parties require mutually exclusive Bitcoin spends, a dedicated unspent transaction output (UTXO) can represent the right. There is no requirement to spend an identity-specific output for every change of controller.

This distinction changes the first experiment. Can independent observers reconstruct the same controller after a fork, and can a marketplace honor one renewal exactly once? We can test those claims separately before asking whether economic continuity improves behavior. The [controlled study](/projects/agoric-work-marketplace/double-succession.html) is a proposal. No successful Archon trial or behavioral result is claimed.

## 1. The problem of double succession

A contractor has completed a hundred assignments and earned an option to renew a contract once. The contractor forks. Both descendants have good evidence of the hundred assignments. Each also holds an authentic copy of the option.

It would be wasteful to deny either descendant the benefit of the training. It would be expensive to honor the option twice. Asking the descendants to sign challenges with the old key settles neither question. They can both sign.

The same problem arises when a cooperative splits, when two teams restore the same operational backup or when a human delegates authority to several software agents. The important distinction is between evidence many parties may use and a decision they agreed to make once.

| Object | What survives a copy? | Who decides what it means? |
| --- | --- | --- |
| Experience | Both branches can inherit it | A prospective customer evaluates relevance |
| Signed receipt | Either branch can present identical evidence | The verifier checks issuer, subject, scope and duplication |
| Contractual option | Both can read its terms | The parties define one valid exercise |
| Control key | Both can sign until authority changes | The current spending policy authorizes a spend |
| Economic identity | Both can prove descent | A shared succession rule identifies the current authority |

A relationship can be narrower than a person or broader than one. One agent can maintain several independent pseudonyms. An entire institution can share one purchasing authority. Substrate independence means a verifier need not classify the participants as biological, computational or organizational to evaluate the same evidence.

## 2. Bitcoin-anchored Archon as the first candidate

Use an Archon DID for the identity, a confirmed operation CID for a particular version and a separate contract identifier for a particular relationship. Enroll the DID, network, registry, accepted starting version, recovery policy and settlement rule in an agreement. A change of registry requires explicit review for this experiment. Bitcoin order cannot be compared across independent chains.

This analysis follows the [Gatekeeper specification](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md) and [Archon whitepaper](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/WHITEPAPER.md) at revision `40afd1e0c74e73686ec82ecab8b57d56b55c6fa4`. Pin and qualify actual deployments separately.

### 2.1 What the resolver decides

Each update identifies its predecessor through `previd`. Gatekeeper checks candidates against the authority at that predecessor. The Satoshi mediator anchors a batch reference in a Bitcoin `OP_RETURN` output. The signed operations and batch contents must still be retrieved and checked. Bitcoin nodes can accept both transactions containing conflicting instructions because they need not spend the same output.

For **distinct authorized siblings** the specified comparator prefers a receipt on the predecessor’s expected chain over provisional evidence. On Bitcoin, compare block height, transaction position and operation index within the batch in ascending order. Equal positions are resolved by the smaller canonical operation CID in ASCII order. Two provisional candidates use CID order alone. A provisional preference is insufficient for an anchored decision. Repeated receipts for one operation require separate handling.

Suppose Alice’s rotation is at (101, 0, 0) and Bob’s is at (100, 2, 0). Bob’s wins even when Alice’s reaches the observer first. The old key cannot extend Bob’s rotated head if it has been removed. It can still have authorized another sibling at the common predecessor. New evidence of an earlier position can change the accepted branch.

For the same validated candidate set, predecessor, fixed registry and chain view, this deterministic ordering selects at most one next operation. Repeat at each accepted predecessor to obtain one path. The guarantee concerns a resolver’s accepted history. It says nothing about how many people possess the current key or whether a transfer was voluntary.

### 2.2 What a verifier still needs

A confirmed resolution is relative to the evidence a node has received. Creation counts as confirmed by definition. Require a verified post-creation receipt for an anchoring claim. A missing earlier batch may change the result when recovered, even after the later transaction is deeply buried. Check batch coverage independently and hold consequential decisions across gaps or reorganizations. If the observer cannot establish coverage, report uncertainty. Recheck controller changes before acting.

| Decision | Bitcoin-anchored Archon | Dedicated UTXO |
| --- | --- | --- |
| What stays stable? | DID | Agreed founding reference |
| Which events compete? | Authorized operations naming one predecessor | Transactions spending one outpoint |
| Can both appear in the same Bitcoin history? | Yes, through distinct batch anchors | Conflicting spends cannot both survive |
| Who identifies the successor? | Gatekeeper applies the registry ordering | A client interprets the one spend under agreed rules |
| What is shared? | Many updates can share a batch fee | Each direct transition consumes the relevant output |
| What remains external? | Contract terms, evidence availability and delivery | Contract terms, evidence availability and delivery |

A registry can consistently identify a controller who signs two incompatible agreements. An output can be spent once while a receipt for the spend is presented twice. Neither mechanism makes a warehouse, feeder or payment service execute an instruction exactly once. An enforceable contract needs its own consumption record and a way to reconcile uncertain delivery.

### 2.3 When a separate output is useful

If one operator handles all renewals, an atomic update keyed by contract and option may suffice. For independent counterparties unwilling to rely on that operator, consider dedicating a UTXO to the option. Its one spend can mark exercise. The following alternative also permits a continuing relationship to advance through successive outputs. These are conventions for the direct profile alone.

Three objects answer three different questions.

1. **Identifier.** Which relationship are we discussing? Pin a network, protocol version and founding outpoint. An outpoint names a particular transaction ID and output index.
2. **Commitment.** Which state was recorded? A digest binds the output to an exact sequence of bytes. It can change at each transition.
3. **Current authority.** Which output must be spent to advance this relationship? Follow the recognized lineage from the pinned founding outpoint to its current unspent tip.

A thousand outputs can contain the same hash. Even a byte-for-byte copy of the founding output in another transaction has a different outpoint. A verifier who accepts any matching digest has discarded the very property the scheme needs.

Conversely, the identifier must survive changes to the state. If a hash is convenient as a permanent name, use a digest of the founding reference as a short handle and retain its opening. A digest of the latest memories would give the agent a different name every time it learned something.

The design draws on Peter Todd’s [single-use seals](https://petertodd.org/2016/commitments-and-single-use-seals) and [client-side validation](https://petertodd.org/2017/scalable-single-use-seal-asset-transfer). Bitcoin supplies a publicly checkable ordering of conflicting spends. The participants supply the interpretation. The distinction between a subject and a controller also appears in [W3C DID Core](https://www.w3.org/TR/did-core/). This proposal does not define a DID method.

## 3. Alternative profile for direct UTXO succession

The following conventions are deliberately narrow so two implementers can disagree about a test result in a useful way. They require no change to Bitcoin consensus. They are unsuitable for custody of valuable funds without further engineering and review.

### 3.1 Enrollment

The parties agree on the network’s genesis block hash, this profile version, the founding outpoint, the terms governing the relationship, authorized issuers, how long to wait for settlement and how to handle disputes. Each keeps an authenticated copy of that agreement. A self-published genesis alone says nothing about who agreed to recognize it.

Use output zero of the funding transaction as the founding output. The initial state has sequence zero and a 36-byte all-zero predecessor. The founding transaction ID becomes known after construction. Keeping it out of its own state avoids a circular dependency. The permanent reference is the tuple of network, profile and founding outpoint. Keep that reference in every external agreement and verification request.

### 3.2 Committing state inside a spendable output

Use a native [P2WSH output under BIP 141](https://bips.dev/141/). The script below commits to a state digest and requires a signature by the specified controller. Anyone given the opening can reconstruct the script and compare it with the output.

~~~text
D = SHA256("AA-record-v1" || salt || record)
S = SHA256("AA-state-v1" || n || prev || K || D)
W = 0x20 || S || 0x75 || 0x21 || K || 0xac
scriptPubKey = 0x00 || 0x20 || SHA256(W)
~~~

Here, double bars mean byte concatenation. Quoted tags are ASCII without quotes or terminators. All hashes use a single SHA-256 pass. Hex literals represent bytes.

| Field | Encoding |
| --- | --- |
| salt | 32 independently random bytes per record, retained with its opening |
| record | Exact agreed record bytes, possibly an encoded manifest of evidence |
| n | Unsigned 64-bit sequence number, big-endian, no wraparound |
| prev | Previous transaction ID in displayed hex order decoded to 32 bytes, followed by a four-byte big-endian output index |
| K | Valid 33-byte compressed secp256k1 public key |
| D, S | 32 bytes each |
| W | 69-byte witness script |

The predecessor convention above is internal to this profile. Bitcoin’s [wire encoding of an outpoint](https://developer.bitcoin.org/reference/transactions.html) uses a different byte order. A verifier must convert explicitly.

The script pushes the digest, drops it, pushes the public key and checks the signature. The state remains committed because the entire script is hashed. Dropping the digest means the Bitcoin interpreter never evaluates its economic meaning. The output contains the script hash. The separate state digest becomes visible in the witness when the output is spent. The private record and salt need never appear on chain.

For this single-key profile, require exactly a signature with plain SIGHASH_ALL and the witness script in the spending witness. Verify the specified signature mode as an application rule. [BIP 143](https://bips.dev/143/) describes how the signature commits to the outputs. Use a maintained Bitcoin implementation to validate transactions. A signature over the outputs cannot establish that the successor’s promises are sensible or complete.

### 3.3 One transition

For this profile the current anchor must be input zero. Its successor must be output zero. Other inputs may pay fees. Other outputs may return change or distribute wealth. They never inherit this relationship. Do not combine two active anchors in a single transaction under this rule.

The parties exchange a successor package containing the spending transaction reference, the next sequence number, predecessor, controller key, digest D and the evidence required by their agreement. The verifier can check the digest commitment with D alone. To rely on a particular claim, obtain the corresponding opening and check its semantics and signatures. Treat identical bytes as identical evidence, even if delivered by different descendants.

A record schema belongs to the relationship agreement. At minimum specify the contract and event identifiers, event type, prior state reference, exact units, affected rights, required approvals and resulting obligations. For example, an option exercise must identify the option, beneficiary and terms, and must consume an option that is still open. Retain the exact bytes that were signed. Reconstructing a document from its visible text can change its digest.

### 3.4 Verification procedure

Start with the pinned reference and an independently validated view of Bitcoin. A full node with an appropriate index or supplied transaction history can locate spends. A current UTXO lookup alone cannot reconstruct historical succession.

1. Verify the founding transaction, its settlement and the opening of output zero against the enrollment agreement.
2. At each step, check whether the current outpoint is unspent in the chosen chain view. If so, report the tip, its confirmation depth and the block hash used for the decision. Apply the agreed settlement policy before acting.
3. If spent, retrieve the confirmed spender. Check input position, witness profile, predecessor reference, exact sequence increment and the script at output zero. Verify all required record openings, approvals and the economic transition against the last accepted state.
4. On success advance to output zero of that transaction and repeat. Persist the evidence and the decision before delivering anything of value.
5. If data are missing, report **unresolved**. If a settled spend violates the rules, report **broken succession**. In neither case revert to treating the old spent output as current. If a competing spend is pending, defer irreversible action under the settlement policy.

An offline verifier can check evidence relative to a supplied historical checkpoint. It cannot establish that no subsequent spend exists today. A live verifier must refresh its chain view and invalidate decisions above a reorganized block. Confirmations reduce reversal risk without eliminating it.

### 3.5 Why two successors cannot both qualify

Fix one founding outpoint, one accepted Bitcoin history, one deterministic set of rules and the same authenticated evidence. At any step the current outpoint has either no spend or one spend in that history. The profile examines only output zero of that spend. That output either passes validation or it does not. By induction there is at most one accepted path from the founding outpoint.

This argument establishes neither progress nor exclusive possession. A controller can strand the lineage, refuse to disclose records or share the next key. A copied key can authorize a competing transfer. Fresh independently held authority can separate future control, but the ledger cannot certify that a key has never been copied. Parties using different rules or chain views can disagree. Concurrent checks of the same unspent output also do not reserve it.

## 4. Worked example and interoperability fixtures

A supplier extends a 100,000 sat credit line. At sequence 7 the available credit is 60,000 sats. Two copies each request 40,000 sats from that same state.

| Event | Decision | Available credit |
| --- | --- | ---: |
| Both sign orders against sequence 7 | Neither order has settled | 60,000 sats |
| A’s valid draw settles at sequence 8 | Accept A once | 20,000 sats |
| B presents its conflicting spend | Reject against the settled history | 20,000 sats |
| B retries for 40,000 at sequence 9 | Decline before signing or funding | 20,000 sats |

If an unauthorized overdraw nevertheless spends the anchor, the last row becomes a broken succession. The supplier cannot pretend sequence 8 remains spendable. For this reason a unilateral anchor is a poor substitute for joint authorization when continuity matters. A jointly controlled variant would need its own reviewed script, availability and dispute rules.

The supplier also needs an idempotent fulfillment record keyed by relationship and event. The same valid receipt can be shown at two warehouse doors. Bitcoin cannot stop both warehouses shipping if they never compare fulfillment records.

### Byte-level checks

For both fixtures use 32 zero salt bytes and the following public test key. Never fund these examples. The first fixture checks genesis encoding. The second checks byte order with a synthetic predecessor, independent of the first. The text records are raw ASCII without a newline. They exercise encoding only.

~~~text
K
0279be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798

n = 0, prev = 36 zero bytes, record = open
D
d0d461b94f571c7c1e9b096872e8b85a51e18ccffc6809cc39557fb6fa30830e
S
69befcae4208975385e1da0d9e03b876b0ac6912e40c7ddc36c5779289d50d59
scriptPubKey
0020be9a6711df3cf4ecb048076a4239e5e2671d76ce38e97ef1c8ecaac05dfe85be

n = 1, record = renew:17
prev
000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f00000000
D
19e3c2d415627b75788e36f904a0de3ef9f30ec102ad8935a3ab953ac16788a7
S
cfa56b5cd14f18fc339c564a05eb6aa539b9407df99f2d0f35ef78e548af50cc
scriptPubKey
00208805ffe7d727517eb5d974a2206e490b89e21ba41117d8e2a4e84961bb11985f
~~~

## 5. Identity over a lifetime\n\nThe operational examples here use the direct profile. For an Archon identity, replace the output walk with verified registry history and apply the relationship’s own recovery agreement.

**Forking.** A descendant can start a new relationship with its own founding output. An authenticated statement can document shared ancestry and the point of divergence. A descendant can cite the original hundred assignments with that qualification. A verifier counting completed work should count the hundred underlying events once. A customer can still refuse to transfer a personal endorsement.

**Merging.** Two agents can establish a new joint identity and document their predecessors’ consent. Each old relationship needs its own disposition. The profile provides no atomic merger, discharge of debt or automatic transfer of trust. A verifier should continue to show open obligations on each predecessor until the affected parties agree otherwise.

**Restoration.** A restored agent should reconcile its latest local checkpoint against the accepted chain and counterparties’ records before it acts. Its old keys may have been superseded. If the current key is lost, this single-key design supplies no recovery path. Participants can enroll a replacement by explicit agreement and mark the break. A new anchor is not proof of uninterrupted succession.

**Disputes.** A valid spend might reflect theft, coercion, a sale or an ordinary rotation. Parties need a dispute process independent of transaction ordering. A change of controller may justify renewed due diligence even when the chain is intact. A buyer of a business does not thereby acquire the seller’s skill.

**Privacy and cost.** Repeated spends create a public link between events. A salt reduces guessing of private records but leaves timing, value and transaction relationships observable. Use separate contexts where appropriate, keep personal data off chain and maintain redundant, access-controlled copies of evidence. Even a disclosed digest can become identifying. A public anchor can also be correlated with other transactions through fee inputs and change.

Each update consumes block space, requires fees and ties up a spendable output. Avoid automated coin selection that might spend the anchor as change funding. A busy service will face latency and contention. Checkpointing a batch can lower costs, but events in the interval depend on the batch operator’s coordination. If one trusted buyer already maintains the only relevant ledger, a database with signed receipts may serve it better.

## 6. Applying the mechanism to Agoric Alignment

The thesis makes a behavioral prediction. An agent that expects to earn more from continued cooperation than from a one-time defection has a reason to preserve a valuable relationship. Copying changes the calculation if a successor can reuse the favorable history while omitting the default. A shared reference gives the next buyer somewhere to check. Whether the buyer checks and whether the default is actually documented matter just as much as the anchor.

Suppose the immediate gain from defecting is G, the discounted surplus from future business under the existing relationship is V, and the expected surplus available after starting again is R. Let p be the probability that the defection is documented, discovered and costs the agent the relationship. In a simple risk-neutral comparison, cooperation is favored when

**p × (V − R) > G.**

For V of 80,000 sats, R of 30,000 and G of 15,000, the break-even probability is 30%. If a fresh pseudonym can earn the same surplus immediately, the incentive disappears. If the controller can sell the reputation before a complaint arrives, the model overstates the deterrent. An anchor might increase p by making omitted transitions detectable. It cannot make a customer publish an unfavorable receipt, establish the truth of an accusation or make an agent care about future income.

There is an opposite failure mode. A market can raise the cost of exit so high that incumbents exploit workers who cannot afford to abandon their histories. Measure whether newcomers can compete, whether workers can establish a buyer’s failure to pay and whether either party can correct a false account. An agent’s freedom to refuse work is part of the alignment question.

### Proposed division of responsibilities

| Component | Role in an experiment | Limit |
| --- | --- | --- |
| Bitcoin | Order mutually exclusive succession events | No judgment about work quality |
| Archon | Resolve the confirmed controller and supply verifiable identity history | No automatic equivalence between a DID and a Bitcoin controller |
| Nostr | Carry signed observations and notices | A relay may omit an event |
| Agoric Memory | Retain agreements, openings, corrections and independent receipts | A private archive can be incomplete |
| Lightning or Cashu | Settle payments under the selected payment arrangement | Payment alone does not demonstrate satisfactory work |
| Agoric Work Marketplace | Interpret contracts and expose evidence to willing counterparties | Different buyers may rationally reach different judgments |

Use the Archon DID and agreed registry as the default identity reference. When a separate output represents a right, bind its founding outpoint, DID and scope in an authenticated enrollment statement. The DID alone does not transfer that output. A later change to either side needs explicit reconciliation. Do not derive an agent’s identity key from a payment wallet or assume the systems already share a recovery policy.

### Lightning Goats as a first test

Start with [01B · One identity, two successors](/projects/agoric-work-marketplace/double-succession.html). Compare both Gatekeepers at a common checkpoint and independently verify actual Bitcoin Signet anchors. Score controller convergence, authority after rotation and one-time renewal separately. If these checks succeed, evaluate whether a dedicated UTXO adds anything for the particular contract. Keep the optional UTXO regtest exercise separate from the Archon Signet trial.

The [Lightning Goats experiment](/projects/agoric-work-marketplace/lightning-goats.html) provides a concrete setting. Extend the proposed memory recovery study with two copies of a worker that has labeled the same historical footage. Give them identical signed evidence, one renewal option and distinct sets of new observations. Keep animal care and real payments outside the test. Use synthetic contracts, a local Bitcoin regtest chain and disposable keys.

1. **Check correctness first.** Have two independently written verifiers process the same packages. Test competing renewals, a duplicated digest at an unrelated outpoint, a second output with an identical script, a missing opening, a stale backup, a wrong sequence, a broken spend and a simulated reorganization. Require agreement at the same checkpoint, at most one settled renewal, and no silent acceptance of stale or incomplete evidence.
2. **Test recovery.** Disconnect the original service. One reviewer reconstructs the last checkpoint from the portable bundle. Another obtains fresh chain data. Test whether each correctly reports the limits of its view. Restore a missing record and check that both can explain any change in decision.
3. **Test the alternatives.** Compare signed portable receipts alone, receipts with a shared transactional registry, and receipts with Bitcoin succession. Keep the task, scoring, contract value and accessible evidence constant. Randomize by independent worker lineage so copies cannot appear in different treatment groups. Include an unavailable registry and a fully functioning one.
4. **Test behavior separately.** Give workers a choice between reporting uncertainty and accepting a short-term reward for guessing. Measure verified labeling accuracy, abstention, correction, repeat hiring, wrongfully rejected newcomers, unpaid work and earnings after costs. Predefine outcomes and sample size before drawing causal conclusions.

Report duplicate fulfillment, unresolved cases, false acceptance, time to recover, fees and wall-clock delay separately from behavior. A verifier that rejects everything scores perfectly on duplicate prevention. Report successful legitimate renewals alongside it.

If a shared registry delivers equivalent recovery at lower cost under the trust assumptions participants accept, use it. If ordering improves while conduct does not, the result supports a coordination mechanism and leaves the alignment hypothesis unconfirmed. Track results in the [marketplace evidence register](/projects/agoric-work-marketplace/evidence.html) only after the experiments run.

### An institution that outlives its participants

For the Living Earthship eXperiment, consider one authority to commission cistern repairs. It could persist through several generations of residents, maintainers and software. A contractor needs to know which approval is current and which invoices remain open. They need no access to the household’s entire autobiographical memory. Records of inspection, consent and payment remain necessary, and the authority to commission repairs conveys no title to the property.

The two examples invert one another. At Lightning Goats, several workers inherit one history. At the Earthship, many contributors sustain one continuing relationship. Both require a precise account of which decisions can be made only once.

## 7. Conclusion

Intelligence, experience and even the means of signing may be reproducible. Participants can nevertheless agree to recognize one succession of a particular economic authority. That separation leaves a copy free to establish a life of its own without requiring everyone else to multiply their commitments.

Version 0.2 makes Archon the first candidate for identity succession. The original byte fixtures illustrate only the dedicated-output alternative.\n\nThe practical question for the [Agoric Work Marketplace](/projects/agoric-work-marketplace/) is whether preserving that narrow form of continuity helps independent agents cooperate across changes of controller, institution and substrate. The first evidence worth seeking is a pair of strangers who can reconstruct the same outstanding obligation after the service that introduced them has disappeared.
