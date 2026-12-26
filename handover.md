# Because I Said So: project handover

Subtitle: Cyber security assurance you can trace, measure and run at machine speed
Status at 26 December 2026: spine, cold open and chapter order agreed. Chapters 1 to 9 merged, the close drafted. The cold open is still only in this file.

## Suggested project instructions

Act as co-author and critical editor. UK English, plain and punchy, with humour. Put flaws first. Personal book, independent of any employer: use no employer content, architecture, IDs, schemas or layouts.

## Premise

- No reason, no control. No evidence, no assurance.
- Assurance status should be derived from traceable facts, not typed in.
- Readers: small business owners, security professionals, risk owners, engineers, support teams and architects. Sector-agnostic.
- It does two jobs. It helps small business owners understand risks they already carry, and it gives techies analogies for explaining those risks to everyone else.
- Readable in a couple of sittings.

## Spine

Threat > Risk > Requirement > Control > Implementation > Evidence > Measurement, then reassess risk.

- Forwards: every serious risk has something done about it.
- Backwards: every control can say why it exists.
- Proportionality: a control shouldn't cost more than the risk it reduces.
- It is really a web (many threats to many controls). Say so early.

## Chapters

| Part | Chapter | One sentence | Size |
|---|---|---|---|
| Open | The surprise gig | A dull control saves the night | Short |
| Why | 1. The logbook | A control without a reason is waste | Short |
| Why | 2. Minutes, not months | AI shrinks the time you have to respond | Short |
| How | 3. Pull the thread | Every control traces back to a threat | Medium |
| How | 4. Enough, not everything | Cost shouldn't exceed the risk reduced | Medium |
| How | 5. Prove it | Evidence should be produced, not gathered | Long |
| How | 6. Three layers | Different layers of control answer different questions | Medium |
| Do | 7. Machines check, people decide | Automate the checking, keep the judgement | Medium |
| Do | 8. Make them work for it | Break, slow or expose each attack step | Medium |
| Do | 9. Monday morning | Pick one control and ask why | Short |
| Close | The first chord | The auditor asks again and gets an answer | Short |

Every chapter returns to the venue and ends with "what this means for you" by role, starting with the small business owner. The security professional's row is an analogy to borrow.

## Notes for chapters

- 1: an auditor asks why there is a paper logbook for a server room that no longer exists.
- 2: cite the AI Security Institute evaluation of Claude Mythos Preview (13 April 2026), not vendor commentary.
- 6: keep it sector-neutral, not defence. The three layers are the basics (Cyber Essentials, with Plus as the outside test), card data (PCI DSS) and personal data (UK GDPR). Say where Cyber Essentials stops: it doesn't require backups, alerts or a second person on payout changes.
- 6 and 7: how the logins were beaten. The venue's sign-in system offered a second step, but it was switched off, so the password Ellen typed into the fake page was enough. Ellen switches it on in Chapter 6 with a deadline of the end of the month. The finance manager hasn't set theirs up when their login is used at 04:12 in Chapter 7. How that password got out stays unknown. Phishing-resistant sign-in (passkeys) is a footnote in Chapter 6.
- 8: avoid vendor buzzwords, including the zero trust label in headings.
- The close (chapters/10-the-first-chord.md) is set a year after the gig. The band is back, and the venue has passed Cyber Essentials Plus at the second go. The backup check says "we don't know", on purpose.
- Running idea: every Bond has an army of people behind the agent.

## Analogies used

One per chapter, so none repeats: 1, insuring a car you sold. 2, bank statement or card alert. 3, stair gate. 4, bike lock. 5, smoke alarm. 6, the van's MOT. 7, a dog that barks at burglar and postman alike. 8, how a corner shop protects its whisky. 9, clearing the loft one box at a time. The close, looking for the monster under the bed with a torch.

## Cold open (first draft)

At nine on Tuesday morning, the venue announced the gig nobody was supposed to know about. A surprise homecoming show, one night only. The band hadn't played a room this small since they were teenagers, and all four thousand tickets were gone by half past nine.

Somewhere else, a machine read everything the venue had just published about itself: the press release, the staff page, the box office manager's proud little post. It took about forty seconds. Then it started writing.

By Wednesday afternoon, Ellen in the box office had an email from the tour manager. Friendly, rushed, all the right in-jokes about the rider. Could she check the revised guest list before tomorrow? Just sign in here.

Ellen signed in. Of course she did. Everything that week was urgent, and this looked exactly like Wednesday.

The attacker didn't touch a thing. Not yet.

On Thursday night, doors opened at seven and the queue went round the block. At ten past eight, a request landed with Blue, the duty manager: new payout account for tonight's takings, raised by Ellen, please approve.

Blue was halfway through a pizza with eleven things on fire, and very nearly approved it. Everything was urgent, so urgency was no warning at all. But the approval screen said why the rule existed, who owned it, and when it had last caught something.

So Blue rang Ellen.

She was on the door. She hadn't sent anything.

By half past eight the account was locked and the takings were safe, and four thousand people had no idea. Then the lights went down, and the lead guitarist's famous green Fender Stratocaster crunched out a power chord that rattled the pint glasses in the back row.

Nobody cheered for the dual approval rule. Nobody ever does. That's rather the point of this book.

## Open items

- Names for characters and the heavy rock band (Ellen is settled, and is she/her; Blue's name is provisional, but their pronouns are settled as they/them).
- Writing in a new personal GitHub repo; Quarto for PDF and e-book.
- Before publishing: recheck Cyber Essentials (v3.3, April 2026) and its prices, PCI DSS and the UK GDPR points in Chapter 6.
- Kindle: pricing and format; open on GitHub from day one or later.
- Check the licence on the Secure by Design repo before putting it on Kindle.
