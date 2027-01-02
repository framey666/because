# 2. Minutes, not months

On Friday the auditor came back, and asked Blue to draw the night of the gig as a timeline. Blue used the back of a set list.

*Tuesday, 9:00. Gig announced.*

*Tuesday, a minute or so later. Machine has read everything about us, we think.*

*Wednesday afternoon. Ellen signs in to the wrong page.*

*Thursday, 8:10pm. Request to change the payout account.*

*Thursday, 8:30pm. Account locked.*

"Twenty minutes," said Blue, who felt this was quite good for someone holding a pizza.

"It is good," said the auditor, and pointed at the gap above it. "What happened here?"

Between Wednesday afternoon and Thursday night, a stranger had held Ellen's login for more than a day. Blue looked at the gap for a while.

"Nothing," said Blue. "We didn't know."

"When would you have known?"

Blue fetched the calendar. Finance checked the payouts at month end. The security meeting was quarterly. The auditor came once a year and was, at that moment, eating one of the venue's biscuits.

Any of them would have found the missing money in the end. None of them would have found it on Thursday.

## The machine has no day job

Most assurance runs on a calendar: monthly checks, quarterly meetings, annual audits. That rhythm suited attackers who were short of time and people. A convincing email took research. Breaking through a network took skilled people, who need sleep, wages and lunch.

In April 2026 the UK's AI Security Institute tested a model called Claude Mythos Preview on a simulated company network. The attack had 32 steps, and the institute reckoned a human would need about 20 hours to complete it. The model got all the way through in three attempts out of ten. No model had done that before.[^1]

Now the small print, because this is a book about evidence. Nobody was defending the test network, so the institute couldn't say whether the model would beat a well-defended one. Nor did it say how long the model took.

By December it had timed a newer model on a harder network, with better locks but still nobody watching. The fastest run took five hours and eighteen minutes, and cost about fifty dollars.[^2]

That's hours, not minutes. The minutes are yours. AI shrinks the time you have to respond: if a whole attack fits inside a working day, noticing and stopping it must fit inside a small piece of one. That conclusion is mine, not the institute's. But no monthly check is that quick, however neatly it's signed.

## Three clocks

For any serious risk, ask how long each of these takes:

1. The attacker, to do the damage.
2. You, to notice.
3. You, to stop it.

If the second and third add up to more than the first, your control is a historian. It will write a very good account of what happened.

You don't need every control to run in minutes. The gutters can be checked once a year, because gutters fail slowly. Checking everything constantly costs a fortune and buries the one alarm that matters. The reason for a control tells you how fast it has to be, which is one more thing the red logbook couldn't tell anyone.

Evidence has a clock too. A screenshot from March proves something about March.

## Slow is allowed

The obvious response is to make everyone hurry. Please don't. Hurry is what the attacker was counting on.

Blue was quick because the slow thinking had been done months before, by someone calm. The rule already said that a new payout account needs a second person, and why. Blue just had to ring Ellen.

So decide early what gets blocked, who can block it, and that they won't be in trouble if they're wrong. Let machines do the watching, since they don't get bored.

The institute's own advice in April was gloriously dull: install updates, control access, configure things properly, and keep logs, which are a computer's diary of who did what. Most of that is in Cyber Essentials, a UK scheme for getting the basics right, which we'll meet in Chapter 6.

Every Bond has an army of people behind the agent. Somebody books the flights, charges the watch and installs the updates. Nobody makes a film about them, but it would be a very short film without them.

## What this means for you

| If you are a... | Then... |
|---|---|
| Small business owner | You can't watch a screen all day, so let your phone do it. Turn on whatever alerts your bank and email offer, and save your bank's fraud number before you need it. |
| Security professional | Explain it like this: "A monthly bank statement tells you that you were robbed. A text when the card is used gives you a chance to stop it." |
| Risk owner | Ask for the three clocks on your worst risk. If nobody knows the second, start there. |
| Engineer | Make the safe action quick. Locking an account should take one step, not a ticket. |
| Support team | Agree now what you can stop without asking. |
| Architect | Design for the gap on the set list. Assume the login is stolen and ask what would notice. |

Blue pinned the set list above the duty desk, timeline side out, and drew a ring round the empty bit.

"What do we put there?" asked Ellen.

"Something that rings us," said Blue.

[^1]: AI Security Institute, [Our evaluation of Claude Mythos Preview's cyber capabilities](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities), 13 April 2026.
[^2]: AI Security Institute, [GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date), 1 December 2026. A setup mistake gave the models more access at the start than intended.
