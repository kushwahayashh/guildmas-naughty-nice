"""Santa's workshop: a tiny toy production queue."""

TOYS = ["teddy bear", "train set", "yo-yo", "robot"]


def build_toy(name):
    # TODO: add quality check before wrapping (elves keep shipping squeaky robots)
    return f"🎁 {name} (wrapped)"


def production_run(toys):
    # FIXME: crashes if the toy list is empty on Christmas Eve
    return [build_toy(t) for t in toys]


def count_coal(kids):
    # TODO: implement the naughty-list coal counter
    raise NotImplementedError


if __name__ == "__main__":
    for toy in production_run(TOYS):
        print(toy)
