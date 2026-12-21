# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun competition](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/jehan771/good-girl-perfume-1221/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/jehan771/good-girl-perfume-1221/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A deterministic, standard-library-only Python program that writes one
beginner-friendly, inspired-by DIY perfume recipe to `entry.txt`.

The recipe uses only the publicly listed Carolina Herrera Good Girl notes —
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla —
plus perfumer's alcohol as a neutral carrier. It is an original kitchen
interpretation, not the original formula. Every ingredient has a gram
weight for a 30.00 g batch (15% fragrance), followed by mixing order,
14–21 day maceration/curing, and patch-test safety guidance, all within
1000 characters.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`, or `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR`
is set. The program validates the character limit and required notes
before writing, and always produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
