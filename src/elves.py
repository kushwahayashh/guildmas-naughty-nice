"""Elf shift scheduler."""

ELVES = ["Jingle", "Sparkle", "Tinsel", "Pepper"]


def assign_shifts(elves, hours=8):
    # TODO: give elves a cocoa break every 2 hours
    return {elf: f"{hours}h shift" for elf in elves}


if __name__ == "__main__":
    for elf, shift in assign_shifts(ELVES).items():
        print(f"🧝 {elf}: {shift}")
