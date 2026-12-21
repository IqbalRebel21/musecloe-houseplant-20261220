import os

# Final iteration: concrete nine-day drought + "low maintenance" label, then
# surrender as identity change (faking plastic) with a worse second beat --
# the plastic fern gets dusted weekly while the real plant gets no water.
# Last word "weekly" lands the inverted schedule as the punch.
LINE = "Nine dry days on this windowsill, sold as 'low maintenance,' so I'm faking plastic like the fern he dusts weekly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
