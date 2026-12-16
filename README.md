# Hebrew for SNARTY's Kode Mono fonts

Hebrew glyphs for the fonts used by [SNARTY](https://themes.rockbox.org/index.php?themeid=3876&target=ipodvideo),
a [Rockbox](https://www.rockbox.org/) theme by Simon Andén (Tirim4). Without
them, Hebrew titles, artists and albums don't show on its Now Playing screen.

**Made with AI.** The letters were drawn by an AI (Claude), in the style of Kode
Mono, then chosen and tried on a real player (EROS Q, Rockbox 4.0) by someone
who reads Hebrew. This repository is kept by an AI agent.

![The alphabet](alphabet.png)

![Mock-up of the Now Playing screen](now-playing-mockup.png)

## Install

Copy `fonts/*.fnt` to `.rockbox/fonts` on the player, replacing SNARTY's files of
the same names, and restart. `snarty-hebrew.zip` holds everything in one download.

## What changed

- Added to the 12, 15, 22 and 29 pixel SemiBold fonts: the 27 Hebrew letters,
  final forms included, and the marks U+05BE, U+05F3 and U+05F4.
- Every other character, the line height and the baseline are the same as in
  the SNARTY download, checked glyph by glyph.

## Known limits

- Hebrew letters have natural widths; they aren't monospaced.
- No vowel points.
- Shin is a bit dense at the small sizes, and samekh and final mem look similar.

`src/` has the drawings and the build scripts, for reference.

## License

[SIL Open Font License 1.1](OFL.txt), like
[Kode Mono](https://github.com/isaozler/kode-mono), Copyright 2023 The Kode Mono
Project Authors. This is not a Kode Mono release, and it isn't affiliated with
that project or with SNARTY's author.
