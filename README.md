# Snoozey Google Profile Posts and Review Replies

**A month of Google profile posts and a reply to every review, in the owner's voice.**

A free Claude Code skill from [snoozey](https://snoozeyai.com). Give it the business facts once and two things the owner wrote. It writes four weekly Google Business Profile posts and a reply for each review, then checks them against Google's rules before anything is pasted in.

## What you get

- Four posts, each with a different job: answer a question, explain a service, help someone prepare, invite the next step.
- A button and a real photo idea for each post.
- A reply for every review that names what the customer actually said, with no two openings the same.
- Unhappy reviews moved to a private contact, with no arguing and no private details in public.
- A checker that fails posts over Google's limit, phone numbers or links in the text, buttons Google doesn't offer, and placeholders left in.

It only uses facts you give it. Anything missing comes back as a question.

## Install

```bash
git clone --depth 1 https://github.com/lukedlsantos/snoozey-google-profile-posts-and-review-replies
cp -r snoozey-google-profile-posts-and-review-replies/snoozey-google-profile-posts-and-review-replies ~/.claude/skills/
```

Needs Python 3. Nothing else.

## Use

The first time, it gives you a short facts file to fill in. After that:

```text
write this month's Google posts
reply to these reviews: [paste]
how do I answer this 2-star review?
```

See a full run for a made-up dog groomer in [example.md](snoozey-google-profile-posts-and-review-replies/references/example.md). Pairs well with [snoozey-seo](https://github.com/lukedlsantos/snoozey-seo).

## License

[MIT](LICENSE).
