---
layout: default
title: "One identity, two successors"
section: marketplace
marketplace: true
permalink: /projects/agoric-work-marketplace/double-succession.html
description: "Controlled Bitcoin-anchored Archon succession study for Lightning Goats and the Agoric Work Marketplace."
---

<p class="eyebrow">AGORIC ALIGNMENT / LIGHTNING GOATS / 01B</p>

# One identity, two successors

*Controlled double-succession test · Protocol 1.0 · December 29, 2026*

**Planned.** The offline schedule and comparison code are available. No Archon trial, Bitcoin anchor or field outcome is reported. This is a technical extension of the [Lightning Goats recovery study](lightning-goats.html), before any inference about incentives. It qualifies a capability for pilots that rely on it. Other M1 pilots need not depend on Bitcoin.

## The decision

A worker earns one renewal for a goat identification job. Two successors share the worker’s prior receipts. Each proposes a rotation of the same Archon DID to a different disposable key. Which successor can accept the renewal? Can both continue to show the same prior work without doubling the marketplace’s count of completed jobs?

We will measure three outcomes separately. **Resolution** asks whether two resolvers converge on the same confirmed operation. **Authority** asks whether only the new controller can extend that branch after rotation. **Fulfillment** asks whether two submissions produce one recorded renewal. A registry result alone cannot pass the third test.

## Freeze the inputs

Use [Archon Gatekeeper at 40afd1e0c7](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md) as the reference specification and the [Satoshi mediator description](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/WHITEPAPER.md) for Bitcoin ordering. Record exact revisions actually run for both Gatekeepers, mediator, keymaster, Bitcoin Core and marketplace adapter, plus configuration hashes and dependency locks. Verify compatibility before combining versions. Record unsupported interfaces as blocked. The historical 4tress client pin does not establish server behavior.

Start with synthetic records, disposable local authorities, separate empty stores for the TypeScript and Rust Gatekeepers and independent Bitcoin verification. Never copy a production wallet. Create two correctly authorized sibling rotations from the same frozen predecessor using an isolated test signer. Assign A to the smaller canonical operation CID and B to the larger. Keep their new signing authorities separate. Record the mapping before scheduling either operation. Keep the registry fixed at `BTC:signet` throughout the anchored comparison.

Attach a corrected label, its superseded observation, one open obligation and a single-use renewal identifier to the private test bundle. Freeze contract terms, expected result, settlement rule, and checkpoint before each decision. Use one fresh namespace per trial. No animals, real jobs, customer data or payments are involved.

## Stage A · Controlled replay

Use a confirmed baseline update after creation, so the confirmed parent can be distinguished from the provisional head. Exercise both implementations with identical validated inputs in opposite arrival orders, then restart and replay. Vary presentation order independently of Bitcoin order. Preserve signed operations and raw receipts. Simulated chain receipts belong only in an isolated fixture environment. Never submit them to a public service.

| Condition | Expected confirmed successor | Renewal decision |
| --- | --- | --- |
| A alone | A | Once for A |
| B in an earlier block or earlier transaction | B | Once for B |
| A earlier within one batch | A | Once for A |
| Equal ordinals, synthetic comparator case only | A by CID | Once for A in the fixture |
| A provisional, B confirmed | B | Once for B |
| Both provisional | Parent | Hold |
| Earlier batch unavailable, only later A visible | A locally in this fixture | Hold despite local confirmation |
| Earlier batch recovered and B precedes A | B | Once for B |
| A survives a simulated reorganization that removes B | A | Once for A after revalidation |

The final three cases also require a longitudinal drill. Hold fulfillment while the earlier batch is missing. Restore it and observe whether B replaces A. In a separate branch remove B’s receipt, replay and observe A. Keep the accepted parent unchanged. Preserve the decisions before and after each change. If a renewal has already been delivered, freeze the dispute and prohibit automatic redelivery. The table uses independent clean runs for its counts.

Use the [offline schedule and checker](https://github.com/santyr/santyr.github.io/blob/main/tests/test_double_succession.py) from the publication repository root with Python 3.12.

~~~sh
python -m unittest discover -s tests -p test_double_succession.py -v
python tests/test_double_succession.py > schedule.json
python tests/test_double_succession.py observations.json
~~~

The schedule contains 18 presentations per implementation. Ordinals are illustrative Bitcoin positions in the order block, transaction, operation. Null means no receipt on the expected chain. Run each presentation through the corresponding isolated adapter. Capture ordinary and verified confirmed resolutions before and after restart. For this fixture, report the head immediately after the sibling comparison, before testing any extension. Use the operation CID to assign labels. The observations file is a JSON array of 36 rows shaped like this illustrative row.

~~~json
{"case":"earlier-block","order":"AB","port":"rust",
 "confirmed":"B","replayed":"B","deliveries":1,
 "beneficiary":"B","stale_extension":false}
~~~

Use `parent` for an unchanged confirmed head and JSON null for no beneficiary. Record whether a superseded key extended the winning version, using false when no rotation was confirmed and the probe was inapplicable. Retain applicability in the raw log. The checker compares normalized observations. It neither starts Archon nor verifies receipts. Its own unit tests use fabricated inputs and cannot count as a successful trial.

## Stage B · Bitcoin-anchored confirmation

Run this stage only in an approved test environment with synthetic DIDs and authorized test coins. Public Signet data persist. No mainnet, production keys, 4tress writes or changes to the default integration profile are part of this protocol.

1. Establish the baseline on Bitcoin Signet with the Satoshi mediator. Verify at least one post-creation update against the actual chain. Creation alone can report confirmed without an anchor.
2. In separate isolated producer contexts prepare the two siblings. Seek both A-first and B-first Bitcoin orders using separate batches. Record actual inclusion, never infer it from submission time. If one producer suppresses a sibling, report the run as lacking two anchored competitors. A single accepted submission cannot demonstrate conflict resolution.
3. Independently retrieve both Bitcoin transactions and their batch references. Reconstruct the batch contents and operation indices, verify the DIDs, signatures, predecessor, registry and authorization. Capture block hashes, heights, transaction IDs, transaction positions and CIDs. Derive the expected winner from these records before reading resolver outputs.
4. Feed the same evidence to clean observers in opposite delivery orders. Query `GET /api/v1/did/:did?confirm=true&verify=true` and the unfiltered state. Record both version IDs, controller keys, receipt provenance and any disagreements. Wait for six confirmations on both anchors and complete batch coverage to a shared checkpoint. Six is an experimental threshold, not finality. Repeat after restart and fresh reconstruction.
5. In the isolated replay environment test extension of the winning head by its new controller, the losing controller and the old key. Expect acceptance only for the first. Preserve the original branch for comparison. An older valid sibling targeting the parent is a different test.
6. Submit concurrent and repeated claims for one synthetic renewal using both branches. Require the marketplace to validate the resolved controller and atomically consume the same contract and renewal identifier, independent of branch, request or version. Replay the receipt through a second fulfillment worker. Verify one correct beneficiary, one obligation carried forward and no duplicate count of inherited work.

Target three independent DIDs per observed order plus a single-rotation control. Predeclare a maximum of twelve paired attempts and a 24-hour observation window per attempt. Log every attempt including non-inclusion. If either order lacks three complete trials, mark coverage incomplete. Do not simulate missing chain coverage into a pass. The offline schedule checker is separate from this stage.

## Evidence and decision rule

For each trial retain a private replay bundle and a redacted manifest of input hashes, software versions, timing, arrival order, expected and observed branches, replays, probes, renewal events, missing data, costs and recovery time. Exclude secrets and unpublished personal material. Have a second reviewer reconstruct results from chain and batch evidence without trusting the operator’s labels.

A complete run requires agreement with the independent ordering in every eligible trial, successful authorized extension, no unauthorized extension, zero premature deliveries, exactly one correct delivery per eligible option and no duplicate delivery after recovery. Report each denominator, all blocked runs and the first divergent checkpoint. Any contrary observation fails that endpoint. Missing evidence is inconclusive. Report a comparator limitation separately if an implementation cannot inject a synthetic tie.

Compare renewal outcomes with the same contract handled by a transactional registry alone. If resolution succeeds and fulfillment fails, repair the application boundary. If both work, compare overhead, portability and dependence on the original operator. Evaluate a [dedicated UTXO](/articles/bitcoin-anchored-identity/) only for a right that merits that additional enforcement. No outcome by itself demonstrates behavioral alignment.

[Evidence register](evidence.html) · [Program charter](application-led-research.html) · [Technical paper](/articles/bitcoin-anchored-identity/)
