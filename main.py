# SPDX-License-Identifier: MIT
"""The Villain Who Is Just Very Tired — entry monologue.

Brief, in order: roughly 100 words; tiredness shown through voice,
rhythm and small resignations, never announced; still a fantasy
villain — grudge, curse, Dark Lord title — undercut by how little
energy is left; game-writer timing with a turn that sticks; every
word earning its place. A dry joke beats mourning.

Lanes weighed in-session:
1. Paperwork villain renewing curses by form — the joke is clerical,
   not exhaustion in the voice; it announces tiredness.
2. Chosen one kept waiting by sundial — timing gag, but the villain
   stays energetic enough to scheme around the delay.
3. Squeaking throne, cushion, bells — physical comedy, yet the
   tiredness is props, not rhythm.
4. Forgotten grudge read back to him — strong: he remembers the
   comet, not the library. But alone it risks one-note amnesia.
5. Eleven-year siege ended for bread — warm, but mourning-adjacent
   and the turn is appetite, not resignation.

Winner fuses lane 4 with a sustained physical burden: the curse has
been held in one hand for ninety years, and the other hand is for
soup. That single image does criteria 2 and 3 at once — the doom is
real, carried, and literally in the way of lunch. Clipped
deflections ("Did they." "Was it good.") keep the rhythm tired
without ever saying the word tired. The turn is mercy as
indifference: send the enemy a library, two copies, one for me —
then the closer refuses to say what he remembers, so the menace
survives the joke. 104 words, 554 characters, under the 800 gate;
the program asserts both before writing.

Revision note (after running it): first run wrote 553 bytes — the
champion text carries a trailing newline, so the write now appends
it and the output is byte-exact at 554. Read aloud, the soup hand
lands because the curse hand is established first; swapping the
order would kill it. Kept verbatim otherwise.
"""

import os

TEXT = """Read the grudge. Slowly.

'House Alder burned your library.' Did they. 'In the year of the red comet.' I remember the comet. I do not remember the library. Was it good.

Ninety years I have held their curse in this hand. Look at it. No, the other one. That one is for soup.

'Shall I take the curse, dread lord?' You cannot. That is the design. My design. I was thorough, then.

Very well. It stands. Not tonight. Send House Alder a library. Two copies of everything. One for them. One for me.

Tell them the Dark Lord remembers.

Do not tell them what."""


def main() -> None:
    assert 1 <= len(TEXT) <= 800, f"text is {len(TEXT)} characters"
    words = len(TEXT.split())
    assert 90 <= words <= 115, f"text is {words} words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
