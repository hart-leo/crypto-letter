import os

LINE = (
    "Dear friend,\n\n"
    "I know that sick, quiet feeling after the first bad trade — part "
    "embarrassment, part disbelief, staring at a red number that moved without asking you. "
    "I've sat in that exact chair.\n\n"
    "Here is the one lesson worth keeping: never risk money you need to be "
    "right about. Size every trade so being wrong is a bruise, not a "
    "verdict on you.\n\n"
    "You are not behind, and this loss does not get the final word unless "
    "you hand it the pen. Rest, write down what happened while it's "
    "honest, and come back smaller and steadier. I'll be here — coffee's "
    "on me, no charts allowed.\n\n"
    "Your friend"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
