---
name: snoozey-google-profile-posts-and-review-replies
description: Write a month of Google Business Profile posts (four weekly drafts, each with a job, a button and a photo idea) and a reply for every review, in the owner's own voice and from verified facts only, then check them against Google's limits. Use when someone asks for "Google Business Profile posts", "GBP posts", "Google posts for the month", "reply to my reviews", "review replies", "respond to this bad review" or "keep my Google profile active".
---

# Google Profile Posts and Review Replies

A Google profile that posts every week and answers every review looks alive to customers and to Google. Most owners know this and still skip it, because writing it takes time. This skill writes a month of it in one go, in the owner's voice, and checks it before anything is pasted in.

## What you need

1. **The facts.** Look for `facts.md` in the working folder. If there is none, copy `references/facts-template.md` there, ask the user to fill it in, and stop. Drafts use only what that file says.
2. **Two things the owner wrote themselves**, in the same file. They set the voice: sentence length, how formal, whether they say "we" or "I".
3. **The reviews to answer**, pasted with the star rating and the reviewer's first name.

If the user gives a website or a profile link instead, read it, fill in `facts.md` from what is shown there, and ask them to confirm it before you write.

## Step 1: Plan four posts, each with a different job

| Week | Job | Good button |
|---|---|---|
| 1 | Answer a question customers often ask | Book or Learn more |
| 2 | Explain one service: what happens, how long, who it suits | Learn more |
| 3 | Help someone prepare for a visit or a job | None |
| 4 | Invite the next step: a season, a booking window, a real offer | Book, Call now or Order online |

Pick a different service or question each week. Only use an offer if `current_offer` names one.

## Step 2: Write the posts

- **Lead with the point.** The profile shows only the start before "More". The first sentence should stand alone.
- **80 to 200 words.** Google allows 1,500 characters, but short posts get read.
- **No phone numbers or web addresses in the text.** Google can reject posts with phone numbers. The button carries the link or the call.
- **One button** from Google's list: Book, Order online, Buy, Learn more, Sign up, Call now, or None.
- **A real photo idea** for each, from `photos_available`. Never suggest stock or AI images for a local business.
- **Write as the owner.** Match their sentence length and their words. No "we pride ourselves", no "look no further".
- Nothing from `never_say`. No prices, results or guarantees the facts don't give.

## Step 3: Write the review replies

For each review:

- **Name the specific thing they mentioned.** "Ruby came home calm" gets a reply about Ruby, not "thanks for your kind words".
- **Vary the opening.** No two replies should start the same way.
- **Keep it short.** Two to four sentences.
- **Never confirm private details.** No order numbers, dates of visits, what they paid, or anything about their health, family or home, even if they said it first.
- **Unhappy reviews (3 stars or less):** thank them, agree with what is fair without arguing, and move it to `private_contact`. Don't offer refunds or discounts in public. Don't name staff.
- **Suspicious reviews** (no record of the customer, spam, a competitor): don't reply yet. List them for the owner to flag in the profile instead.

## Step 4: Check

Put everything in `drafts.md` in this shape, then run the checker:

```text
## Post: answer a frequent question
Button: Book
Photo: a groomer trimming a small dog's paws

The post text...

## Reply: Dana
Stars: 5
Review: the review text

The reply text...
```

```bash
python3 <skill>/scripts/check_drafts.py drafts.md
```

It fails on: text over Google's limits, phone numbers or web addresses in posts, a button Google doesn't offer, and placeholders left in like `[PRICE]`. It warns on: missing photos, a long first sentence, two posts or replies that open the same way, an unhappy review with no private contact step, and a reply that shares no detail with its review. Fix every FIX line. Fix each WARN line, or say why it stays.

## Step 5: Hand over

Give the user:

1. **A posting calendar:** four dated weeks, each with the post, the button, the photo to use, and the link for the button if it's Book or Learn more.
2. **The replies**, each under the review it answers, ready to paste.
3. **Missing facts:** anything you needed and didn't have, as a short list of questions. Never fill these in yourself.

This skill writes drafts only. Posting and replying are done by the owner, or by someone they've given access to, in their Google profile.

See a full run for a made-up dog groomer in `references/example.md`.
