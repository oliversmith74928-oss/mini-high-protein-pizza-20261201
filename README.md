# Protein Pizza

[![make.fun · u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/oliversmith74928-oss/mini-high-protein-pizza-20261201/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/oliversmith74928-oss/mini-high-protein-pizza-20261201/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

A make.fun entry for **Pitch the 1 kg High-Protein Pizza**: one short pitch
(564 characters) making the case for a whole kilo of pizza that still lands
about 120g of protein — Greek-yogurt dough, chicken breast, light mozzarella,
and the simple maths behind it.

## The pitch

> This is a whole kilo of pizza with 120g of protein - and it still tastes
> like pizza, not a diet compromise. The base is Greek-yogurt dough: 300g
> fat-free Greek yogurt kneaded with 250g self-raising flour and two egg
> whites, rolled thin and baked at 220C until it puffs and crisps. On top:
> 150g passata, 200g shredded chicken breast, 120g light mozzarella and a
> handful of spinach. The maths is simple - yogurt, egg white, chicken and
> cheese stack up to about 120g of protein across the kilo, roughly 30g a
> slice. Four slices, one tray, zero guilt. Bake it tonight.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library and is deterministic: two
runs produce byte-identical output. It writes only to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and never writes into the repository
directory.
