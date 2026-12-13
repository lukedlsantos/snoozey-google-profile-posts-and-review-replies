"""Check Google Business Profile post drafts and review replies before they are pasted in.

Usage: python3 check_drafts.py drafts.md

drafts.md holds sections that start with "## Post: <purpose>" or "## Reply: <reviewer>".
Optional "Key: value" lines right under the heading: Button, Photo (posts), Stars, Review (replies).
Everything after those lines is the text that gets pasted. Exits 1 when anything must be fixed.
"""
import re
import sys
from pathlib import Path

BUTTONS = {"book", "order online", "buy", "learn more", "sign up", "call now", "none"}
POST_MAX, REPLY_MAX = 1500, 4096
PHONE = re.compile(r"(?:\+?\d[\d\s().-]{6,}\d)")
URL = re.compile(r"(https?://|www\.)\S+|\b[\w-]+\.(com|net|org|co|io|biz|info|au|uk|ph|ca)\b", re.I)
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z _/-]*\]|\{\{|TODO|TBD", re.I)
CONTACT = re.compile(r"\b(call|email|message|contact|reach|phone|text us|dm)\b", re.I)
KEY = re.compile(r"^(Button|Photo|Stars|Review):\s*(.*)$", re.I)


def sections(text):
    out, cur = [], None
    for line in text.splitlines():
        m = re.match(r"^##\s+(Post|Reply)\s*:?\s*(.*)$", line, re.I)
        if m:
            cur = {"kind": m[1].lower(), "name": m[2].strip() or "(unnamed)", "meta": {}, "body": []}
            out.append(cur)
        elif cur is not None:
            k = KEY.match(line)
            if k and not any(b.strip() for b in cur["body"]):
                cur["meta"][k[1].lower()] = k[2].strip()
            else:
                cur["body"].append(line)
    for s in out:
        s["text"] = "\n".join(s["body"]).strip()
    return out


def opening(text, n=3):
    return " ".join(re.findall(r"[a-z']+", text.lower())[:n])


def check(items):
    errors, warns = [], []
    posts = [s for s in items if s["kind"] == "post"]
    replies = [s for s in items if s["kind"] == "reply"]
    if not items:
        errors.append("no '## Post:' or '## Reply:' sections found")
    for s in items:
        label = f"{s['kind']} '{s['name']}'"
        t = s["text"]
        if not t:
            errors.append(f"{label}: empty")
            continue
        if PLACEHOLDER.search(t):
            errors.append(f"{label}: unfilled placeholder ({PLACEHOLDER.search(t)[0]}); get the fact or cut the line")
        if s["kind"] == "post":
            if len(t) > POST_MAX:
                errors.append(f"{label}: {len(t)} characters, Google allows {POST_MAX}")
            if PHONE.search(t):
                errors.append(f"{label}: phone number in the text; Google can reject the post. Use the Call now button")
            if URL.search(t):
                errors.append(f"{label}: web address in the text; put the link on the button instead")
            button = s["meta"].get("button", "").lower()
            if not button:
                warns.append(f"{label}: no Button line (Book, Order online, Buy, Learn more, Sign up, Call now or None)")
            elif button not in BUTTONS:
                errors.append(f"{label}: '{s['meta']['button']}' is not a Google button")
            if not s["meta"].get("photo"):
                warns.append(f"{label}: no Photo line; posts with a real photo get more attention")
            first = re.split(r"(?<=[.!?])\s|\n", t, 1)[0]
            if len(first) > 100:
                warns.append(f"{label}: the first sentence is {len(first)} characters; the preview cuts early, lead with the point")
            words = len(t.split())
            if words > 300:
                warns.append(f"{label}: {words} words; 80 to 200 reads best")
        else:
            if len(t) > REPLY_MAX:
                errors.append(f"{label}: {len(t)} characters, Google allows {REPLY_MAX}")
            words = len(t.split())
            if words > 120:
                warns.append(f"{label}: {words} words; keep replies short")
            stars = re.match(r"\d", s["meta"].get("stars", ""))
            if stars and int(stars[0]) <= 3 and not CONTACT.search(t):
                warns.append(f"{label}: {stars[0]}-star review with no private contact step")
            review = s["meta"].get("review", "")
            if review and len(review.split()) >= 6:
                rw = set(re.findall(r"[a-z]{5,}", review.lower()))
                if rw and not rw & set(re.findall(r"[a-z]{5,}", t.lower())):
                    warns.append(f"{label}: shares no detail with the review; mention what they mentioned")
    for group, name in ((posts, "post"), (replies, "reply")):
        seen = {}
        for s in group:
            o = opening(s["text"])
            if o and o in seen:
                warns.append(f"{name} '{s['name']}' opens like '{seen[o]}' ('{o}...'); vary it")
            seen.setdefault(o, s["name"])
    names = [p["name"].lower() for p in posts]
    if len(set(names)) < len(names):
        warns.append("two posts share a purpose; give each week a different job")
    return errors, warns, len(posts), len(replies)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print(__doc__)
        return 2
    errors, warns, np, nr = check(sections(Path(argv[0]).read_text()))
    print(f"{np} posts, {nr} replies")
    for e in errors:
        print("FIX  " + e)
    for w in warns:
        print("WARN " + w)
    print("OK" if not errors else f"{len(errors)} to fix")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
