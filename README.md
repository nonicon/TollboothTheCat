[![make.fun](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/nonicon/TollboothTheCat/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/nonicon/TollboothTheCat/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

# Tollbooth the Cat

One line: a cat's name and why it is called that.

> Tollbooth, because she parks in the hallway and won't let anyone pass without a pet — exact change only.

## The entry

`main.py` (standard library only, no network) writes that single line of
plain text to `entry.txt` in the output directory — the deliverable for
the make.fun competition
[Your Cat's Name and Why It's Called That: One Line](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

The name comes from a habit, not a look: Tollbooth stations herself in
the hallway like a tollbooth and charges every passer-by exactly one pet
before letting them through. The line is 104 characters, one line, plain
UTF-8 text — inside the competition's 1–280 character gate.

## Run it

```sh
python3 main.py
```

The output directory defaults to `/output`; set `MAKEFUN_OUTPUT_DIR` to
write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
