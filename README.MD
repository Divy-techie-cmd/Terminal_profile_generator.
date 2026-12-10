# Terminal Profile Generator

<p align="center">
  <img src="./portrait.svg" alt="Divytosh Upadhyay terminal portrait" width="420" />
</p>

<h1 align="center">Hi, I'm Divytosh Upadhyay</h1>

<p align="center"><sub>Portrait made with a modified version of Terminal Profile Generator by Aj Kolaganti (MIT License).</sub></p>

Animated terminal-style portrait of Divytosh Upadhyay ([GitHub](https://github.com/Divya-techie-cmd)). Generate one from a portrait on a plain background and drop it into your GitHub README.

## What it does

- Turns a profile image into a matrix of glowing terminal dots.
- Exports a self-contained animated SVG.
- Works well for GitHub profile READMEs, project READMEs, portfolios, and personal sites.

## Install

Requires Python 3.10 or newer.

```bash
python -m pip install -r requirements.txt
```

## Generate Your Own

Put your profile photo in this folder, then run:

```bash
python generate.py profile.png --output portrait.svg
```

Use the generated SVG in any README:

```html
<p align="center">
  <img src="./portrait.svg" alt="Divytosh Upadhyay terminal portrait" width="420" />
</p>

<h1 align="center">Hi, I'm Divytosh Upadhyay</h1>

<p align="center"><sub>Portrait made with a modified version of Terminal Profile Generator by Aj Kolaganti (MIT License).</sub></p>
```

## Tips

- Use a portrait-style image with the subject centered.
- Higher contrast photos produce clearer dot portraits.
- PNG and JPG inputs are both supported.
- Commit the generated `portrait.svg` with your README so GitHub can render it.

## License

MIT License. Use it, modify it, and publish your own generated README artwork.
