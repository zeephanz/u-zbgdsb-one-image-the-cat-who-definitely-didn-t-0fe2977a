# Definitely Innocent (The Sofa Did It to Itself)

Entry for make.fun **One Image: The Cat Who Definitely Didn't Touch the Sofa**
(`u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a`).

One frame, no text, no collage: a chubby orange tabby sits primly beside a
teal sofa, front paws neatly together, huge pleading eyes aimed straight at
the viewer — the picture of innocence. The sofa tells the other story: the
armrest is shredded into hanging ribbons with stuffing bursting out, claw
tears rake the seat cushion around a clear cat-shaped dent, orange fur tufts
drift in the air, a cushion lies toppled on the rug, and the wooden leg is
cross-hatched with scratch marks.

The orange-versus-teal contrast and the cat's oversized innocent face are
staged to read instantly at thumbnail size, while the specific evidence
(individual claw tears, the cat-shaped dent, drifting fur, the fallen
cushion) rewards a closer look.

## How it runs

`entry.png` is the finished 1024×1024 image (palette-quantized to stay under
the 1 MiB gate). `main.py` is stdlib-only: it verifies the shipped PNG
(signature and size) and copies it to `/output/entry.png`, falling back to
`./entry.png` when `/output` is not writable.

```sh
python3 -P -s main.py
```
