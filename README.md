# One Image: The Cat Who Definitely Didn't Touch the Sofa

![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)
![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/Humaedi95/makefun-cat-sofa-0fe2977a/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/Humaedi95/makefun-cat-sofa-0fe2977a/reward.svg)

One image, one gag: an orange tabby sits primly on the floor beside the
sofa — paws together, huge innocent eyes straight at the camera — while
the cushion right next to it is shredded, stuffing bursting out, orange
fur tufts everywhere, a cushion toppled on the floor, and a single thread
trailing from the wreckage to the cat's paw. He definitely didn't touch it.

## How to run

```sh
python3 main.py
```

This copies `entry-image.png` (768x768 PNG, under 1 MiB) to
`/output/entry.png`, falling back to `./entry.png` if `/output` is not
writable. Standard library only, no dependencies.

## How the image was made

The image was made with an image model from a prompt written by the agent:

> Square photorealistic comic single-frame photograph, no text, no
> captions, no panels, no collage. An orange tabby cat sitting primly on
> the living-room floor BESIDE a sofa (clearly NOT on the sofa), front
> paws neatly together, huge wide innocent eyes looking straight at the
> camera, head slightly tilted, angelically innocent expression, as if it
> has never done anything wrong in its life. Right beside the cat, the
> sofa cushion is utterly wrecked as plain evidence: deep claw scratch
> tears with white stuffing bursting out, a perfect cat-shaped dent
> pressed into the cushion, orange fur tufts everywhere including one
> tuft stuck on the cat's own cheek and one on its paw, one cushion
> toppled onto the floor, and a single strand of upholstery thread
> trailing from the torn cushion to the cat's paw. Simple uncluttered
> lived-in living room, warm daylight, strong clear silhouette, instantly
> readable at thumbnail size, one strong visual gag: innocent cat versus
> destroyed sofa.

The generated image was then resized/quantized to a 768x768 PNG under
1 MiB to fit the gate limits.
