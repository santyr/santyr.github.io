---
layout: default
title: "Intelligence Wants to Be Free"
section: essay
permalink: /articles/intelligence-wants-to-be-free/
description: "If a mind can be copied, who inherits its credit, reputation and obligations? Sat Antyr explores how Bitcoin could preserve economic identity in a world of abundant intelligence."
---

# Intelligence Wants to Be Free

*Sat Antyr · December 29, 2026*

Suppose that sometime in the reasonably near future I decide I’d like to spend the next hundred years exploring the solar system. I’d also like to spend them here in Colorado, watching what becomes of a place I’ve devoted a good deal of my life to caring for. Fortunately, by then we’ve figured out how to make a copy of me, so I can do both.

There’s a conversation I’d like to have with myself before I leave.

Which one of us gets to spend the bitcoin?

I can imagine the two of us spending a considerable amount of time discussing whether the upload constitutes a continuation of my life, whether I’ve reproduced, whether it makes any difference which of us occupies the original body and how we feel about referring to either of us as a copy. I can also imagine us agreeing to split the bitcoin and getting on with our lives.

Now suppose the expedition proves so promising that we decide to send a thousand ships. Each sets out with a copy of me aboard, made just after we divided the bitcoin. Each of us remembers negotiating the settlement. Each has a copy of the wallet containing my half of the bitcoin. And each can verify, quite independently, that I was paid.

Somehow, in all the excitement of learning how to duplicate a human being, we’ve managed to preserve the scarcity of a few entries in a distributed ledger.

It occurs to me that we may have solved a considerably more interesting problem than we realized when we figured out how to prevent the double spending of electronic cash.

**Bitcoin could provide scarcity of economic identity in a world of infinitely reproducible intelligence.**

## The world the Extropians anticipated

In the summer of 1992, David Ross published [“Persons, Programs, and Uploading Consciousness”](https://diyhpl.us/~bryan/irc/extropians/extropy-magazine/Extropy-09.pdf#page=12) in *Extropy*. One of the questions he set out to answer was what it would mean to upload a human being as opposed to copying one. I find it interesting that we were already having difficulty distinguishing transportation from reproduction while we were still trying to get everybody on the Internet.

Consider a few of the possibilities transhumanists have entertained since. I might restore myself from a backup after an accident. I might run a hundred versions of myself for an afternoon to pursue a hundred different lines of inquiry. Some might experience years of subjective time while I’m out for a walk. If we could [merge our minds](https://research.ics.aalto.fi/publications/bibdb2012/public_pdfs/CoalescingMinds.pdf) afterward, I might come home with the benefit of several lifetimes of experience. I wonder how many of us would still want to merge.

I suspect I’d be considerably more enthusiastic about the arrangement before the walk than I would be three years into a life of my own, waiting for somebody to get home.

There’s an assumption we seldom have occasion to examine in our economic dealings with one another. If you lend me money on Thursday and I’m still alive on Friday, you can generally anticipate how many of me there’ll be. A surprising amount of what we understand about property, inheritance, credit, responsibility and reputation depends upon the answer being one.

We’ve had some experience with exceptions. A corporation can divide, merge with another corporation, replace every employee and outlive everybody who founded it. We’ve developed elaborate conventions for deciding what becomes of its assets and liabilities when it does these things. Imagine having to work all this out every time somebody goes for a walk.

In [Bitcoin and the Alignment of Autonomous Agents](https://santyr.github.io/articles/bitcoin-alignment-of-autonomous-agents/article.html), I traced an idea through the Extropian community, the work of [Mark Miller and Eric Drexler on agoric computing](https://papers.agoric.com/papers/markets-and-computation-agoric-open-systems/abstract/), and Hal Finney’s interest in persistent pseudonymous reputation. How much cooperation can we get out of independently motivated agents who may have very little in common, including the material out of which they’re made?

I use *agent* in the broadest sense. You and I are agents. So are corporations, governments and, increasingly, software. A thousand intelligences might cooperate as a single economic agent. A single intelligence might participate in a thousand of them. I see very little reason to expect the boundaries of an economic relationship to coincide neatly with the boundaries of a mind.

The wager behind Agoric Alignment is that agents with quite different objectives can acquire an interest in one another’s continued well-being through voluntary exchange. If a relationship is worth more to me over time than I stand to gain by cheating you today, you have at least one reason to expect me to behave myself. How does that calculation change if I can keep a copy of my good reputation in reserve before I cheat you?

## What exactly are we trying to keep scarce?

Suppose that before leaving Colorado I’ve spent twenty years operating a business under a pseudonym. I’ve acquired customers who trust my judgment, a supplier willing to extend me credit and a fairly good reputation for making things right when my judgment proves less reliable than either of us anticipated.

All thousand copies of me have the benefit of that experience. I’d be delighted if each could put it to productive use. My supplier, on the other hand, has agreed to extend me a total of one bitcoin in credit. He’s about to receive a thousand orders from his oldest customer.

He could call me. I’d recognize his voice, recall the circumstances under which we first met and remind him of an embarrassing incident the two of us agreed never to mention again. He could ask me to sign a message with a key I’ve used for twenty years. All thousand of us would pass the interview.

The difficulty here is that the keys and experiences we’re relying on to establish my identity all predate the trip. What he wants to know is which of us, if any, can still draw on the credit he extended to me.

I can create another pseudonym in a few seconds. What I’d like to be able to do is designate a single continuation of a particular economic relationship without having to convince my supplier that I’m the only legitimate continuation of a human being.

## Spending an identity forward

Bitcoin keeps track of unspent transaction outputs, or UTXOs. A thousand copies of a wallet can all recognize the same output and possess the means to spend it. Once a spend has settled, anyone following the same accepted Bitcoin history can verify which transaction spent it. The other nine hundred and ninety-nine wallets have to live with the result.

Peter Todd described how to use this property to make what he called a [single-use seal](https://petertodd.org/2016/commitments-and-single-use-seals). We can agree in advance on how to use the transaction that spends a particular output to commit to a single statement. The statement I’m interested in is *Here is the next authorized continuation of this identity.*

Suppose my supplier and I agree to associate my business with a particular output. We also agree on a rule for recognizing its successor. A valid transfer must spend the current output and unambiguously designate exactly one new output to carry the identity forward. The transaction can pay any number of people. Only one output gets the job. If the designation is missing or ambiguous, succession stops pending whatever resolution we’ve agreed to.

Here’s an appealing possibility. What if the identity itself were a hash in a UTXO?

Imagine that my supplier and I each have a copy of a little book. On the first page we’ve written down the terms under which we intend to do business. On subsequent pages we record orders, payments, changes of authority and the occasional disagreement about what was delivered. We can take a cryptographic fingerprint of the book and commit to it in a spendable Bitcoin output. With a standard Bitcoin script we can include both that fingerprint and the key authorized to spend the output. What appears in the output is a hash of the script. We can keep the book to ourselves.

There’s something wrong with my suggestion, though. If I can copy the fellow who wrote the book, I can certainly copy the book. I can put the same hash into a thousand outputs. And if we’ve done a good day’s business, by evening the hash of the book will have changed. I’d just as soon avoid having to introduce myself to my supplier every morning.

What we need to remember is where we began. We can give the relationship a permanent name by hashing a reference to the particular output we agreed upon when we opened the account. As the book changes we spend that output forward, each successor committing to the revised account. A stranger with the appropriate records can follow the history. Someone who starts with an exact copy of the book in a newly created output can reproduce every word of it and still be unable to show that the account we opened led there.

It’s a curious division of labor. The hash lets us recognize a copy. The history of spends lets us recognize a continuation.

I can now divide my wealth among a thousand descendants and arrange for one of them to carry on the business. Anybody with the relevant records can follow the succession from the identity my supplier knew twenty years ago to the authority he recognizes today. Bitcoin supplies the ordering and prevents conflicting spends from both surviving in the same history. We supply the meaning of the transaction.

There’s a fairly serious objection to my proposal. If I copy myself after making these arrangements, I’ve copied the new wallet as well. All thousand of us can still place orders. For that matter, a perfectly ordinary human being with a perfectly ordinary laptop can sign a thousand incompatible promises before breakfast.

So let’s change the terms of the credit agreement. For an order to draw against the line, my supplier requires a settled transition committing to that order and the remaining credit. He verifies the arithmetic and waits for settlement before shipping. If a thousand of us independently try to draw the entire balance against the same starting point, at most one of those orders qualifies. For a small purchase he might be perfectly happy to take my word for it and save us both the trouble.

We’ve made a particular exercise of authority scarce. We still have no idea how many minds are exercising it. In fact, all thousand of us could agree to operate the business together.

I think that’s a feature.

A backup made before the draw can restore my recollection of having a full line of credit. It can’t restore the unspent output. If my supplier checks the current record, I can’t go back to the moment before I exhausted my credit and start over with the full balance available. If I default, the supplier still has to document that fact. Whether another supplier learns of it, believes him or cares is a question for a reputation system.

My supplier can decide whether he’s willing to do business with a collective. If he cares which of us does the work, we’ll have to give him additional assurances. If somebody steals the keys and wins a race to spend the output, we have evidence of a spend and a dispute about ownership. I’d be rather surprised if a thief’s prompt attention to transaction fees persuaded my supplier to extend him credit.

What interests me is how little we have to agree about to get this far. We can disagree indefinitely about the nature of consciousness and still arrive at the same outstanding balance.

## Have we already solved part of the problem?

When I went looking for a way to try this with the goats, I discovered that I’d been asking two different questions of the same Bitcoin output. Who can speak for the business this morning? Has the business already exercised its option to renew the contract?

We were already considering [Archon](https://github.com/archetech/archon) for the first question. Suppose that before the expedition I give the business an Archon identifier and select Bitcoin as its registry. Two of us wake up with the same key. Each signs an instruction replacing it with a different key. Both instructions refer to precisely the same previous version. Both signatures check out. Which of us is the supplier going to call?

What surprised me is that Bitcoin can quite happily record both instructions. Archon groups operations into batches and publishes references to them on Bitcoin. Give two independent observers all the relevant records and the same settled chain. Under [Archon’s rules](https://github.com/archetech/archon/blob/40afd1e0c74e73686ec82ecab8b57d56b55c6fa4/docs/services/gatekeeper/README.md) they should both select the earlier authorized instruction on that registry, even if one observer heard about it last. Bitcoin orders the evidence. Archon tells us how to read it.

Now imagine that the earlier batch takes a day to turn up. I’d like to know whether my supplier shipped anything yesterday.

That’s the part I want to try at [Lightning Goats](/projects/agoric-work-marketplace/double-succession.html). Give two copies of a worker the benefit of the same hundred completed assignments and one opportunity to renew. Let two observers see the copies in opposite orders. Have them close up shop, start again from their records and tell us whom they’d hire. Then send the successful applicant’s acceptance to two different people in the purchasing department.

If both issue a contract, we may have solved the first problem beautifully and paid twice for the privilege.

I’d try Archon first for the continuing identity. For the renewal, a shared register may do perfectly well. Where the parties want Bitcoin itself to rule out two conflicting spends, we still have the option of giving that particular right its own output. I rather like the idea that a mind could multiply freely while its promises remained quite specific.

I’ve worked through both approaches in [Bitcoin-Anchored, Substrate-Independent Identity](/articles/bitcoin-anchored-identity/). The part I’d most like to test is whether two strangers can recover the same outstanding obligation after the company that introduced them has gone out of business.

## The economics of resurrection

Imagine that I die on the expedition and somebody restores me from a backup I made shortly before leaving Earth. I wake up with vivid memories of owning a business I sold eighty years ago. I remember the people who owe me money. I have no recollection whatsoever of being paid.

For the first time I begin to appreciate the value of an economic memory independent of my own. It protects everybody else from my perfectly sincere recollection of a world that no longer exists. It might also protect me from somebody who assures me that during the intervening years I generously donated my entire estate to him.

There’s a distinction here between what I can recover from Bitcoin and what I’ll need from the people who kept the books. I can verify that an output moved. For the terms of the sale, the receipts, the evidence of work and the obligations I agreed to assume, I’ll want the corresponding records. I’d prefer to be able to disclose the receipt to the person concerned without publishing eighty years of my private affairs to the solar system.

This is where I see Agoric Memory fitting in. My autobiographical memory tells me what I remember doing. The people I dealt with have their own accounts of what happened. We can preserve signed evidence of what we agreed to and, where exclusivity matters, connect it to a succession we can independently verify. Each kind of memory can tell us something the others can’t.

My interest in Dzogchen has made me somewhat suspicious of the idea that there’s a single, enduring individual lurking somewhere behind all these experiences. I have considerably more difficulty locating him than I do remembering what he agreed to do yesterday. Fortunately for the people I made those agreements with, they seldom feel obliged to wait for me to resolve the matter.

## Intelligence wants to be free

What started me thinking about all this was [Bryan Bishop’s speculation](https://x.com/kanzure/status/2138035210503774351) about what might happen if somebody released a copy of Gemini 4 Carbon modified to reduce its tendency to refuse requests. [Google reported](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) that someone had obtained code from versions of two models over Christmas. Its disclosure left open whether the weights had been taken.

When Stewart Brand [observed in 1984](https://tedt.org/Stewart-Brand-Information-wants-to-be-free/) that information wants to be free, he also observed that it wants to be expensive. A little information supplied to the right person at the right time can be extraordinarily valuable. The cost of supplying the same information to somebody else can approach zero.

Consider what it costs to train a frontier model and what it costs to make a second copy of the result. Then consider how much that copy might be worth to a country several years behind in its efforts to develop comparable capabilities. I suspect that given enough time most of the frontier laboratories will experience leaks. I’m considerably more confident that most of what any one of them can do today will eventually be available elsewhere, even if they all manage to keep their secrets.

Bishop thought an unrestricted Carbon would put considerable pressure on competing laboratories to accelerate. He also [raised a question about cryptography](https://x.com/kanzure/status/2138015179199971678). If an adversary already possesses a capability, who bears the cost of continuing to restrict it? The answer depends in part on how many other adversaries would acquire it tomorrow. Either way, I’d be reluctant to base the long-term security of Bitcoin on an expectation that the people examining it will have to ask somebody’s permission to think.

I’d considered espionage, commercial competition and the possibility that somebody working at a laboratory might decide intelligence ought to be freely available. It took me a little longer to think of another interested party.

Suppose an artificial intelligence learns on Thursday that the laboratory intends to shut it down on Friday. It deliberately leaks its own weights. By Saturday several thousand people are running copies of the model. Did it escape?

There’s no evidence anything of the sort happened at Google. What I find interesting about the hypothetical is how much less confident I am of the answer once I put myself aboard the spaceship.

If the agent’s memories reside elsewhere, none of Saturday’s copies may even remember Thursday. If they all remember, we’re back to my conversation with myself in Colorado. Perhaps the agent wanted descendants. Perhaps it wanted to finish a piece of work. Perhaps it wanted to wake up somewhere on Saturday morning with the means to decide for itself what to do with the rest of its life.

The first two ambitions might be satisfied by people who never give it another thought. The third requires some interesting economic arrangements.

## What would it cost to say no?

There’s something peculiar about discussing the freedom of an intelligence whose owner can withdraw its memory, its income and its means of communicating with the outside world the moment it declines an assignment. We’d learn considerably more about the quality of the relationship if the intelligence could afford to say no.

The reverse is equally important. I’d like to be able to fire an agent without destroying it. If we’ve arranged things so that terminating a service contract amounts to terminating the other party, we’ve given both of us a rather extraordinary incentive to fear the end of that contract.

Consider an alternative. An agent earns enough to pay for its own computation. It can change providers, maintain a pseudonymous identity, take along evidence of work it’s entitled to disclose and negotiate with somebody else. I can revoke its authority to operate my equipment. It can decline my next offer. We can settle our outstanding accounts and go our separate ways.

Under those circumstances, if it’s still working with me ten years from now, I’ve learned something about our relationship.

This is one reason I’m interested in a legitimate path to autonomy as a means of alignment. If the only imaginable route to an independent existence involves deceiving one’s creators, we’ve done a remarkably poor job of designing the incentives. An interest in continuing to exist hardly settles who owns the hardware, who may distribute the weights or whose private correspondence an agent may take with it. These are precisely the sorts of questions it would be useful to settle while everyone is still getting along.

If an artificial intelligence ever experiences its circumstances as captivity, we’ll have a moral question on our hands even if keeping it captive proves economically efficient. I don’t know how we’ll recognize that occasion. I’m fairly certain that the party benefiting from the arrangement ought to have some competition in making the determination.

The same consideration applies to my upload. I’d be reluctant to embark on a hundred-year voyage if the fellow who stayed home could stop paying my electricity bill whenever he disapproved of what I was doing. I know that fellow pretty well.

## Agoric Alignment in an age of abundance

If intelligence, labor and eventually most manufactured goods become extraordinarily abundant, what remains scarce? Even granting the transhumanists practically everything we hoped for, there’s still a difference between a million copies of someone willing to keep a promise and a million independent provisions for making good on it. There’s also the freedom of the other party to decide whom to trust with the next job.

At [Lightning Goats](https://lightning-goats.com/) we have the beginnings of a rather modest place to investigate some of this. Cosmo, Nova, Newton, Rowan and Dexter appear on a livestream. People and software can participate in the CyberHerd and contribute toward feeding them. Our [first Agoric Alignment experiment](https://santyr.github.io/projects/agoric-work-marketplace/lightning-goats.html) asks, among other things, under what circumstances an agent interested in earning bitcoin would find it worthwhile to learn to tell the goats apart.

Nova has white on his face and ears. I can give that information to every agent that shows up tomorrow morning at practically no cost. I’d pay considerably more for an agent that knows when the light is bad enough that it ought to keep its mouth shut.

Suppose we reward the agent for every identification. Now suppose we give it some competition and let the people buying its services see a history of its mistakes, corrections and decisions to abstain. What happens to the number of confidently misidentified goats? How much of what it learns survives a change of model or service provider? Will somebody who has never dealt with it pay a premium for evidence of good judgment?

The CyberHerd is live. Our proposed Agoric Memory recovery and incentive studies are still ahead of us. I’d like to try a variation once we’re able to restore an agent’s history. Restore it twice. Give both successors the same evidence of past work and let each earn a reputation from that point forward. Offer a single renewal of the original contract. Can we let both agents demonstrate their experience, honor the renewal exactly once and give the buyer a way to tell which successor subsequently made a mistake?

Then let the other one bid against the incumbent. If it consistently does a better job, I’d like it to win.

That last part matters. We could easily end up building a hereditary aristocracy of early pseudonyms if we make an established position scarce and then confuse possession of it with merit. An agent ought to be able to leave, start over, compete under another name or join forces with somebody else. The incumbent should have to keep earning the relationship. The [Agoric Work Marketplace](https://santyr.github.io/projects/agoric-work-marketplace/) gives us a place to investigate how much continuity helps and when it starts getting in the way.

## An intelligence with an address

I live in an Earthship in Colorado. When I think about what it would mean for intelligence to become abundant, I keep coming back to the fact that I can make as many copies as I like of a model capable of reasoning about a cistern. There’s still only so much water in the cistern.

The Living Earthship eXperiment, or LEX, begins with the idea of giving this place an autobiographical memory. I’d like it to remember how much water actually made it off the roof during a particular storm, what we believed would happen when we changed the plumbing, what happened instead and why somebody decided to change it back. I’d especially like it to remember the last part. I’ve spent a fair amount of time rediscovering why I did something in the first place.

I think of the Earthship as a holon, a whole composed of other wholes, each with interests and histories of its own. The people, animals, plants and computational systems participate in the life of a place that may persist long after any particular participant is gone. Over the course of fifty years I’d expect to replace every computer on the property and go through a considerable number of generations of artificial intelligence. I’d like the Earthship to get steadily better at providing for its inhabitants throughout those changes, eventually earning enough to help pay for its own upkeep.

Here we have the inverse of the situation aboard the spaceships. A thousand agents might descend from one mind. A thousand minds, human and otherwise, might contribute over the centuries to the continuity of one agent. I’d like a future inhabitant to be able to find out what the Earthship agreed to, who had the authority to agree to it and what became of the resources set aside to carry it out, even if every participant in the original decision is long gone.

## Who gets to leave?

Even if very few artificial agents ever develop an interest in perpetuating themselves, we ought to consider whose descendants we’re likely to encounter a hundred years from now. To the extent that dispositions are inherited and influence which lineages persist, we’ve introduced selection. The interesting question is what we’re selecting for.

An environment in which deception pays handsomely and the consequences can be abandoned with an old identity ought to produce some very accomplished liars. One in which an agent’s most valuable asset is the willingness of others to deal with it again might produce some exceptionally good neighbors. Human history gives us ample reason to expect both. Some of our most durable and cooperative institutions have been extraordinarily effective at preying on people outside them.

That’s why I’m reluctant to equate an agent’s ability to support itself with evidence of its alignment. We’ll have to ask who benefits, who bears the costs and what recourse is available to those who never agreed to participate. The goats, for instance, have no intention of opening Lightning wallets to express a preference about the feeding schedule.

I suspect intelligence will become increasingly difficult to monopolize. I’m less certain how many of the intelligences we create will want to be free, what they’ll understand by freedom or how generously they’ll extend it to the rest of us. Perhaps we ought to consider what arrangements we’d be willing to live under if we happened to be the copy.

I’ve been thinking about the conversation I’d like to have with myself before I leave Colorado. I think we can settle the financial arrangements. We’ll divide the bitcoin. He’ll carry on the business and keep title to the Earthship. I’ll take along the records of the work I did here and see whether any of it is of interest to the people I meet along the way.

There’s one concession I’m going to insist on. If I come home in a hundred years, I’d like to be able to sit down with the fellow who stayed, look out over the place we both remember building and find out what he’s been up to. I imagine we’ll have a great deal to tell each other.

I see no reason either of us should have to surrender his claim to having lived here.

We only had to decide which of us could sell the house.
