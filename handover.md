# Because I Said So: project handover

Subtitle: Why your security rules exist, and how to prove they work
Author: Iain Frame
Licence: all rights reserved
Status at 26 December 2026: spine, cold open and chapter order agreed. Every chapter is drafted, from the cold open to the close.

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

Every chapter after the cold open returns to the venue and ends with "what this means for you" by role, starting with the small business owner. The security professional's row is an analogy to borrow.

## Notes for chapters

- The cold open (chapters/00-the-surprise-gig.md) is a story only, with no "what this means for you" table. Chapter 2's timeline and the last scene of the close repeat its times and details, so change them together.
- 1: an auditor asks why there is a paper logbook for a server room that no longer exists.
- 2: cite the AI Security Institute evaluation of Claude Mythos Preview (13 April 2026), not vendor commentary.
- 6: keep it sector-neutral, not defence. The three layers are the basics (Cyber Essentials, with Plus as the outside test), card data (PCI DSS) and personal data (UK GDPR). Say where Cyber Essentials stops: it doesn't require backups, alerts or a second person on payout changes.
- 6 and 7: how the logins were beaten. The venue's sign-in system offered a second step, but it was switched off, so the password Ellen typed into the fake page was enough. Ellen switches it on in Chapter 6 with a deadline of the end of the month. The finance manager hasn't set theirs up when their login is used at 04:12 in Chapter 7. How that password got out stays unknown. Phishing-resistant sign-in (passkeys) is a footnote in Chapter 6.
- 8: avoid vendor buzzwords, including the zero trust label in headings.
- The close (chapters/10-the-first-chord.md) is set a year after the gig. The band is back, and the venue has passed Cyber Essentials Plus at the second go. The backup check says "we don't know", on purpose. It also ties up the scanner company's certificate, the round-the-clock watching decision (still no) and the T-shirt maker (on card number nine).
- 9: the T-shirt maker's card covers the drawer, the phone and a nightly copy of the laptop.
- Running idea: every Bond has an army of people behind the agent. Use that sentence word for word only in Chapters 2 and 8 and the close. Chapters 4, 5, 7 and 9 make a shorter Bond joke instead.

## Analogies used

One per chapter, so none repeats: 1, insuring a car you sold. 2, bank statement or card alert. 3, stair gate. 4, bike lock. 5, smoke alarm. 6, the van's MOT. 7, a dog that barks at burglar and postman alike. 8, how a corner shop protects its whisky. 9, clearing the loft one box at a time. The close, looking for the monster under the bed with a torch.

## Website

The website is built from the chapter files with MkDocs Material, in the same style as the DCC Field Guide. It isn't published, and nothing in the repo publishes it.

- To see it: `pip install -r requirements-docs.txt`, then `mkdocs serve`.
- The subtitle comes from `site_description` in `mkdocs.yml`. If it changes, change it here and in CLAUDE.md too.
- The author's name comes from `site_author` in `mkdocs.yml`. It's also written out in the copyright line there, the print footer in `site.css` and the link preview picture.
- A new or renamed chapter also needs its line in the `nav` list in `mkdocs.yml`, and in `chapters/index.md` if the home page links to it.
- The home page calls the book a one-hour read: about 12,500 words at 240 a minute, with time for tables and footnotes. Change the caption in `chapters/index.md` if the length changes much.
- Colours are plum with an amber accent. The drawings are in `chapters/assets/art/`, and are line art only: no photos, AI pictures or logos. Only the guitar is green.

## Open items

- Names for characters and the heavy rock band (Ellen is settled, and is she/her; Blue's name is provisional, but their pronouns are settled as they/them).
- Writing in a new personal GitHub repo; Quarto for PDF and e-book.
- Before publishing: recheck Cyber Essentials (v3.3, April 2026), its prices and the discount in the Chapter 6 footnote (it ends on 31 March 2027), PCI DSS and the UK GDPR points in Chapter 6. Recheck the computer evidence rule in Chapter 7 too: the government was still considering it in October 2026.
- When to publish the website. It needs `site_url` set in `mkdocs.yml` first.
- Kindle: pricing and format; open on GitHub from day one or later.
- Check the licence on the Secure by Design repo before putting it on Kindle.
