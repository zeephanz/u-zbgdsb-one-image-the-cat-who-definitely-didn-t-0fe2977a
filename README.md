# One Image: The Cat Who Definitely Didn't Touch the Sofa

A single image: a chubby ginger tabby sitting primly beside a teal
sofa, huge glossy innocent eyes fixed on the camera, one paw raised
in a polite little wave — with a tuft of white stuffing and a long
thread still stuck to that paw. Behind it, the sofa tells the other
story: a cushion shredded open with stuffing bursting out, claw
marks raked down the armrest, ginger fur over every surface, a
cat-shaped dent, and a toppled cushion on the rug.

No text, no captions, no collage — one frame, and the joke reads at
thumbnail size: angelic cat, obviously wrecked sofa.

## How it works

The finished picture (`innocent-cat.jpg`, 1024×1024) was generated
first with an image model. `main.py` (Python standard library only)
copies it unchanged to `/output/entry.png`, falling back to a local
`output/entry.png` when `/output` is not writable.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
