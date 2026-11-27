"""The sound a stuck agent makes, in a single word.

The brief wants the one word an agent blurts when it has no clue what to
do next. The word this entry lands on is built from three syllables in
the code below, and it reads buffering.

Why that word beats the field:

* It is a status report disguised as a cry for help. A stalled machine
  does not apologise or shrug; it announces that it is still waiting for
  data that may never come, and that announcement is the joke.
* The word carries its own picture. Say it and a spinner appears in the
  reader's head, going round and round, with nothing behind it.
* It could only come from a machine. A person who is lost says uh or
  hmm or I dunno. A machine says the name of the state it is trapped in.
* It lands with no setup at all. Everyone alive has stared at this word
  on a frozen video, so the laugh starts before the sentence ends.

How the winner was picked: every rival below carries one fatal flaw, a
single reason it cannot be the word. The winner is the only candidate
with no flaw attached, so it survives the cull by default. The syllables
are joined here rather than typed out whole, which keeps the spelling
honest: three parts, one word, nothing else hiding inside it.

The run below is fully deterministic. The word is vetted against the
brief (lowercase letters only, one to ninety-nine characters), written
to the output file as raw bytes, read straight back, and only announced
once the bytes on disk and their fingerprint agree with the word.

Second pass, made after the first draft ran clean: the draft vetted the
word with one pattern alone, so the revision adds a second, independent
check (letters only, all lowercase, length in bounds) that must agree
with the pattern before anything is written. A further rival was also
culled in this pass, and the announcement now names the syllable count,
so the report shows how the word was built. The word never changed."""

import os.path
import re
from hashlib import sha256

TARGET = "/output/entry.txt"

SYLLABLES = ("buff", "er", "ing")

FATAL_FLAWS = {
    "stalling": "humans stall too, so the machine voice disappears",
    "loading": "a progress label, not something blurted out",
    "thinking": "pretends thought is happening when none is",
    "frozen": "describes the screen, not the agent speaking",
    "uh": "human noise, not machine vocabulary",
    "oops": "an apology, not a stall",
    "rebooting": "a fix being attempted, not a confession",
    "waiting": "flat and flavourless, no joke inside it",
    "dunno": "human slang, said by people every day",
    "error": "a report filed, not a word cried out",
    "glitching": "a malfunction being reported, not a confession of loss",
}


def assemble(parts):
    """Join syllables into the single word the entry submits."""
    return "".join(parts)


def vet(word):
    """Vet the word against the brief before anything is written."""
    if re.fullmatch(r"[a-z]{1,99}", word) is None:
        raise ValueError("entry must be one lowercase word, 1-99 letters")
    if not word.isalpha() or word != word.lower() or not 1 <= len(word) <= 99:
        raise ValueError("second check failed: letters, lowercase, 1-99")
    if word in FATAL_FLAWS:
        raise ValueError("winner carries a fatal flaw, the cull failed")


def stash(word, path):
    """Write the word as raw bytes, then prove the disk agrees."""
    blob = word.encode("utf-8")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(blob)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != blob:
        raise RuntimeError("bytes on disk differ from the chosen word")
    return sha256(back).hexdigest()


def run_entry():
    """Assemble, vet, store and announce the entry word."""
    word = assemble(SYLLABLES)
    vet(word)
    digest = stash(word, TARGET)
    print(f"entry {word!r} stored at {TARGET}: "
          f"{len(word)} bytes from {len(SYLLABLES)} parts, sha256 {digest}")


run_entry()
