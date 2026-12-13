# Example: a made-up dog grooming shop

Everything here is invented to show the method. The shop, the people and the reviews don't exist.

## facts.md (short)

```text
business_name: Fernhill Dog Grooming
category: Pet groomer
services:
  - full groom (bath, cut, nails, ears)
  - walk-in nail trim, Tue to Sat
  - puppy first groom (bath and tidy only)
booking_path: Book button on the profile
photos_available: dogs on the table, before and afters, the shop front, the team
private_contact: the manager's email on the profile
never_say: prices, "best groomer in town"
```

## drafts.md

```text
## Post: answer a frequent question
Button: Book
Photo: a groomer trimming a small dog's paws on the table

How often should a doodle be groomed? Every six to eight weeks keeps the coat from matting close to the skin.

Matts pull when you brush them, so a lot of doodles start to dodge the brush. Regular trims stop that before it starts. Between visits, a slicker brush twice a week on the legs and behind the ears does most of the work.

Book the next trim before you leave, and we'll keep the same day of the week for you.

## Post: explain a service
Button: Learn more
Photo: before and after of a nail trim, close up

Our nail trim is a walk-in service, Tuesday to Saturday, no booking needed.

It takes about ten minutes. We file the edges smooth after the clip, so they don't scratch floors or legs. Nervous dogs can sit on the low table with their owner beside them.

## Post: help someone prepare
Button: None
Photo: a puppy on its first visit, sitting calmly with a towel

First groom coming up? Three things help a puppy settle.

Walk them before you arrive, so they're calm. Bring the treat they love most. And stay for the first ten minutes, then let us take it from there.

We keep first visits short, a bath and a tidy, so the next one feels easy.

## Post: invite the next step
Button: Book
Photo: the front window with the shop name

Christmas weeks fill fast. Our last grooming slots before the 24th open for booking on Monday.

If your dog needs a full groom before family visits, pick a time this week and we'll hold it.

## Reply: Dana
Stars: 5
Review: Ruby came home so fluffy and calm. They even sent me a photo halfway through. Will be back!

Thanks, Dana. Ruby was a joy on the table, and that mid-groom photo is one of our favourite things to send. See you both in six weeks.

## Reply: Glen
Stars: 2
Review: Waited 40 minutes past my booking time and nobody told me why.

Glen, you're right to be annoyed. Forty minutes with no word from us isn't how we want a visit to start. Please email the shop manager on the address in our profile, so we can hear what happened and put it right.

## Reply: Priya
Stars: 4
Review: Great cut on our spaniel, a bit pricey for the nail trim on its own.

Thank you, Priya. Glad the spaniel's cut came out well. Good to hear about the nail trim too; we'll pass it on to the team.
```

## Check

```text
$ python3 scripts/check_drafts.py drafts.md
4 posts, 3 replies
OK
```

A first draft of the week 4 post said "Call 0412 555 019 to book". The checker failed it for the phone number, so the call moved to the Book button. A first reply to Glen opened "Thanks for your feedback", the same as another reply, and gave no way to reach the shop. Both were rewritten.

## Missing facts sent back to the owner

- The date the Christmas slots open: the post says Monday. Is that right?
- Is there a manager's email on the profile? Glen's reply points to it.
