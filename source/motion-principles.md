# Motion principles

Aaron's rules for interface motion. Apply them to every prototype, not just the one they were found on. When a new rule is agreed, add it here.

## 1. Welded groups

Content that reads as one unit moves as one unit. Before building any transition, outline the groups the way you would on a screenshot: blue, red, yellow. Then treat each group as a single rigid piece.

- Every element in a group gets the **same** translate, at the same moment. Never animate them one by one on separate timelines.
- A group still moves while it is invisible. An element fading in from 0% opacity is already travelling with its group. It never fades in on the spot while its neighbours move, because that reads as a heavy clunk.
- Fading in at the end of the move is fine. Rising on its own small offset, apart from the group, is not.
- Example (bag view): Your bag, product name, size row and Add another size are one piece. The hairline, Subtotal and its note are another.

## 2. Nothing moves on a clock of its own

When a sheet or container changes size, everything inside it takes its timing from the container's edge.

- The edge is the one clock. Read where the edge actually is each frame, and place the welded groups from that one number.
- Never give content a separate animation with a "matching" curve and duration. On iPhone the two drift apart, and the content hops or lags behind the edge.
- If the content is anchored to the edge (it sits under the sheet's top), it must stay pinned to that corner for the whole move. No parallax inside the container. iOS doesn't do it either.

## 3. Sections open up and in, close down and out

A section that appears between two groups (the size picker, a payment list):

- **Opening:** it rises into place as one piece, welded under the group above it. It comes out from behind the group below it, clipped at that group's edge, and fades in as it travels.
- **Closing:** the exact reverse. It moves down and out as one piece, slides behind the group below, and fades. Items inside it don't leave one at a time.
- Items inside the section can still cascade in on opening (the size chiclets do), but only inside the section's own move.
- Nothing waits: no hold before the sheet moves. The section, the groups and the sheet edge all move together.

## 4. A group arriving from behind something

When a group arrives in a space where something is already pinned (Subtotal appearing above buttons that are already on screen):

- It rises out from behind the pinned element, clipped at that element's top edge, on the edge's curve.
- The pinned element doesn't move.

## 5. The sheet never slides under the system UI

- A sheet that grows to full height stops below the status bar, with a small margin.
- If the content doesn't fit, tighten the spacing inside the expanding section first: cell heights, gaps, padding. Never let the top group clip off the screen.

## 6. Sequence and timing

- Content comes in sequentially in reading order, top to bottom, with heavily overlapping timelines. Fast and smooth, "like butter".
- One proven curve and timing is reused across a flow. Don't invent a new one per transition.
- UI controls respond quickly. Hero and photo moves can be long and lush.
- Expanding, opening and growing all use the same sheet curve, so the edge and everything welded to it share one motion.

## 7. Checking the work

- Film it frame by frame. For each welded group, the distance between its members must stay constant on every frame (to a tenth of a pixel), and the distance to the edge must stay constant if the group is pinned to the edge.
- Sample after paint, not at the start of a frame: a sample taken before the frame's code runs shows a false one-frame lag.
- Check phone and desktop, and a short screen, every time.

## A cascade is one wave, not a sequence

When many items enter or leave together (a grid of images), they should read as one smooth wave rolling across them, not as items arriving one after another.

- Keep the step between items small (about 30 to 55ms) so the timelines overlap heavily. A large step reads as a sequence.
- Give each item a long, soft fade with no pop at the start: cubic-bezier(0.33, 0, 0.2, 1). Its settle (scale and focus) can run on the faster move curve, slightly longer than the fade.
- Leaving is the entrance in reverse: farthest first, the same small steps, the same soft fade.

## The sheet curve (Predator Precision)

Chosen: **cubic-bezier(0.4, 0.7, 0, 1), 620ms** (E). A softer take-off than the common iOS-style curve (0.32, 0.72, 0, 1), with the same long tail and no slow start, so it still answers a tap at once. Every sheet move and everything welded to it uses it.

## Stacked cards (version 2 bag)

When cards stack (bag card, Buy with Apple Pay, Checkout), the gap between them is part of the weld. Each card sits exactly 4 above the one below it on every frame, so a card that grows pushes the ones above it up with it. Drive every height, width and gap from one progress value on the sheet curve, never from separate animations.

- A button that becomes a bigger thing widens in place and swaps its label as it goes; whatever opens out of it grows from its top edge.
- Content in a card that grows upward is pinned to the card's top edge.
- Going from the short card to the full bag, the picture comes in from the left (fade and a little scale) while the name and size step right on the same clock.
- Say where you are first. The moment a card starts to open, its header (Your bag on the left, the item count on the right) fades in pinned to the card's top corners, with no rise, before the card has finished growing.
- A product is one welded cluster: name, size line and + Add another size share one timeline (same delay, same opacity, same rise). Stagger between products, never inside one.
- A piece that grows from nothing (Apple Pay) starts in the glass of the thing it grows from and turns solid as it reaches full height. Its label shows only once there is room for it, never squashed or clipped.
- Controls a card covers (pagination, grid icon) never get a fade of their own. Their opacity rides the card's progress on the same clock (opacity = (1 - progress)^3), so they leave as it grows and ease back in across the whole close, already arriving as it lands. No hold-then-fade: that reads as clunk in, clunk out.
