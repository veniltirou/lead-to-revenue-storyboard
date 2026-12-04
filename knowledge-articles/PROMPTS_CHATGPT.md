# Chapter 6 — ChatGPT Image Prompts (one conversation, 13 messages)

**Chapter:** "Alex Turns the Fix into Knowledge" (Knowledge-Centered Service in Oracle Fusion B2B Service)

Generate all twelve scenes in **one ChatGPT conversation**. Message 0 sets the
style, cast and rules once; each scene after that is a short message. Scene 13
(the lifecycle ledger) is built by Claude, so it isn't here.

Afterwards, attach the twelve images back in Claude. Claude crops them to the
series size, adds the footer strip, checks every on-screen word, and builds
the chapter page, the video images and the captions.

## Before you start: download these four images

| Attach | Download from |
| --- | --- |
| Style + Alex in context | https://veniltirou.github.io/lead-to-revenue-storyboard/rma-loaner-repair/Scene03.png |
| Alex reference | https://raw.githubusercontent.com/veniltirou/lead-to-revenue-storyboard/main/characters/alex-reference.png |
| Cynthia reference | https://raw.githubusercontent.com/veniltirou/lead-to-revenue-storyboard/main/characters/cynthia-reference.png |
| Mile High City Bank emblem | https://veniltirou.github.io/lead-to-revenue-storyboard/commerce-mile-high/mhcb_logo.png |

## Tips

- One scene per message. If an image comes back with a typo, reply only:
  **"Same image, fix the text: [what it should say]."**
- If Alex or Cynthia drift, reply: **"Redraw. Alex must match the reference exactly."**
- Ignore the small copyright badge in the attached style image. The setup
  message tells ChatGPT not to copy it; if it appears anyway, ask:
  **"Same image, remove the badge in the bottom-right corner."**
- If ChatGPT asks about size, answer: **landscape**.

---

## Message 0 — setup (attach all four images)

```
I'm going to ask you for 12 illustrations for one storyboard chapter, one per message. Please read these rules once and apply them to every image in this conversation. Don't generate anything yet; just reply "Ready".

STYLE (match the first attached image): warm, clean flat-cartoon illustration, soft cel shading, gentle outlines, warm peach and beige palette with teal and navy accents, bright natural light, modern offices, friendly expressive characters. Landscape format. Keep all important content away from the top and bottom 8% of the frame (I will crop to 16:9).

TEXT RULES: Only the on-screen words I list for each scene, spelled exactly. Software screens are simple generic white UI cards (thin header bar, a few labelled rows, simple buttons), never real product screenshots and never any company logo on screens. NO footer, NO watermark, NO copyright text, NO signatures, NO badge in the corner — ignore the small badge in the first attached image; I add those myself.

CAST
- ALEX (ABC Corporation service agent): match the attached Alex reference exactly — man in his early thirties, warm brown skin, short neat black curly hair with a fade, trimmed short beard, rectangular dark-framed glasses, navy quarter-zip pullover over a light-blue collared shirt, navy lanyard with a white badge reading "Alex", slim headset (often around his neck). Calm, thoughtful, friendly.
- CYNTHIA (Mile High City Bank, facilities): match the attached Cynthia reference exactly — East Asian woman in her thirties, straight black shoulder-length hair with side part, teal blazer, blush blouse, white badge reading "Cynthia".
- THE VENDING MACHINE: modern refrigerated beverage vending machine, glass front, rows of bottles and cans, white body with a navy side panel, small serial plate "BV-48213".
- MILE HIGH CITY BANK settings: warm wooden interiors and plants, with the attached round navy mountain emblem.
- ABC'S SERVICE CENTER: open-plan office, warm light, plants, desks with two monitors.

BACKDROP PEOPLE: every scene includes two to four unnamed background people doing their own work, smaller and softer in focus than the main characters. They never look at the camera, hold no readable text, and wear no name badges. Vary age, ethnicity and build, and don't make them look like Alex or Cynthia.
```

---

## Message 1 — Scene 1, Search Before You Write

```
Scene 1. ABC's service center, late afternoon. Alex at his desk. His left monitor shows a resolved service request card with a green check. His right monitor shows a knowledge search box with an empty results area and a small magnifying-glass icon. Alex looks thoughtful, chin on hand. Backdrop: colleagues at nearby desks on headsets, one walking past with a coffee.
On-screen text: left monitor "SR-30417 · Resolved"; right monitor search box "BV-500 cabinet temperature" / results area "No articles found"
```

## Message 2 — Scene 2, Add Action

```
Scene 2. Close-up over Alex's shoulder at his monitor. The service request page has a search box at the top where he has typed a command; a dropdown below it shows one highlighted option. Under the search box, a small "Next Action" box with a button. Alex's hand is on the mouse, about to click. Backdrop, softly blurred: a colleague on a call, another at a whiteboard.
On-screen text: search box "Add Action"; dropdown option "Create an FAQ from this SR"; box title "Next Action"; button "Create Article"
```

## Message 3 — Scene 3, A Draft Full of Case Notes

```
Scene 3. Alex at his desk looking at a new draft article on his monitor. The draft is cluttered: a title row and a long body of small grey case-note lines, with a few lines highlighted in yellow. Alex raises an eyebrow, amused, as if thinking "this needs work". Backdrop: two colleagues at neighbouring desks typing.
On-screen text: header "New article · Draft"; title row "SR-30417 Cooling performance degrading"; a small tag "Copied from SR"
```

## Message 4 — Scene 4, From Notes to Knowledge

```
Scene 4. Alex typing with focus, a small smile. His monitor shows a clean article layout with three bold section headings, each followed by one short line; in the corner, a small card is crossed out with a red line. Backdrop: a colleague leaning back stretching, another reading a printout.
On-screen text: "Problem: cabinet warming, compressor duty 92%" / "Cause: failing condenser fan motor" / "Fix: replace motor, update firmware to 4.3"; crossed-out card "Mile High City Bank"
```

## Message 5 — Scene 5, Put It in the Right Place

```
Scene 5. Close-up of Alex's monitor showing the article's settings panel with three dropdown fields, each with a small icon (a box for product, a folder for category, a group of people for user group), and a "Create" button that Alex is clicking. Alex's hand and profile visible at the edge. Backdrop, softly blurred: a colleague walking past.
On-screen text: "Product: BV-500" / "Category: Cooling" / "User group: Agents" / button "Create" / small status chip "Draft · Version 0.1"
```

## Message 6 — Scene 6, Published for Agents

```
Scene 6. Alex at his desk clicking "Publish", pleased. His monitor shows the article card with a green "Published" chip and a small row of counters, all at zero. Above the monitor, a few faint dotted lines fan out toward small agent icons at other desks, suggesting it is now visible to the team. Backdrop: colleagues at their desks, one glancing at her own screen.
On-screen text: "FAQ-1042 · Published · Version 1.0" / "User group: Agents" / "Views 0 · Ratings 0 · Linked SRs 0" / "Review date: in 6 months" / button "Publish"
```

## Message 7 — Scene 7, Three Weeks Later

```
Scene 7. ABC's service center, morning, a small wall calendar with three pages flipping. Alex has a new service request open; a side panel on his monitor shows a recommended knowledge article with a "Link" button that he is clicking. He looks quietly satisfied. Backdrop: colleagues starting their day, one hanging up a jacket.
On-screen text: SR card "SR-31188 · Cooling performance degrading" / "Customer: Front Range Fitness"; side panel title "Recommended answers"; article row "FAQ-1042 · BV-500: check condenser fan motor"; button "Link"
```

## Message 8 — Scene 8, Feedback Makes Version 2.0

```
Scene 8. Alex reading a small yellow feedback card that has popped up next to the article on his monitor, nodding, then editing. A version chip on the article shows an arrow from one number to another. Five small stars below the article, four filled. Backdrop: a colleague at the next desk giving a small wave toward Alex, face partly turned away.
On-screen text: feedback card "Agent feedback: Also check the fan connector. It was loose on our unit." / version chip "1.1 → 2.0" / button "Publish"
```

## Message 9 — Scene 9, A Version for Customers

```
Scene 9. Alex at his desk writing a second, simpler article meant for customers; his monitor shows a friendly article with three numbered checks and a small house icon, and a button he is clicking. A status chip appears next to it. Backdrop: colleagues in a small huddle by a whiteboard.
On-screen text: title "Is your BV-500 getting warm? 3 quick checks" / "User group: Customers" / button "Submit for review" / status chip "In review"
```

## Message 10 — Scene 10, Approved

```
Scene 10. Next morning. Alex arrives at his desk with a coffee and smiles at a notification card on his monitor with a green check mark. A small calendar icon next to it. No approver is shown. Backdrop: colleagues settling in, one opening blinds.
On-screen text: notification "FAQ-1057 · Approved" / "Comment: Removed internal part number." / "Scheduled publish: Monday 8:00 AM"
```

## Message 11 — Scene 11, Cynthia Helps Herself

```
Scene 11. Two panels side by side. Left: Cynthia at her desk at Mile High City Bank reading the customer article on a self-service web page on her laptop, lightbulb moment. Right: the bank's staff lounge, Cynthia moving two cardboard boxes away from the back of the vending machine BV-48213, a small green check above the machine. Backdrop: a bank colleague passing her door (left); an employee at a lounge table (right).
On-screen text: laptop page title "ABC Customer Support"; article "Is your BV-500 getting warm? 3 quick checks" / "1. Keep 4 inches clear behind the machine"; five small stars, all filled
```

## Message 12 — Scene 12, Knowledge at Work

```
Scene 12. Late afternoon at ABC. Alex leans back in his chair, satisfied, looking at a simple dashboard on his monitor with two article cards, each with small bar charts. Warm sunset light. Backdrop: colleagues packing up; one gives Alex a passing thumbs-up from behind (face not shown).
On-screen text: card 1 "FAQ-1042 · Agents · v2.0" / "Linked SRs 9 · Rating 4.7"; card 2 "FAQ-1057 · Customers · v1.0" / "Views 212 · Rating 4.5"
```
