# FogPad

A WCLAP port of [FogPad](https://github.com/igorski/fogpad) 1.0.3 by Igor Zinken (MIT). It is not an official build.

Build: `scripts/build-port.sh ../fogpad` in `circuit-forge`. That fetches version 3.8.0 of Steinberg's SDK with VSTGUI, the first one under the
MIT licence. The original's `setup.sh` names 3.7.11, which isn't used here. How the plugin runs in the page is in `docs/vst3.md` there.

VST is a registered trademark of Steinberg Media Technologies GmbH.

## What works

Tried by script in the kit's test page: all twelve knobs, both boxes, the wheel, Command and click for the default, saving and loading the
state with the editor open and after reopening, and all of it with the audio stopped by the host. The editor grows with its window.

The editor draws the same picture as the original's code on a Mac, apart from the lettering (below) and antialiasing. The blue of the background is the one in the file,
#85bad7: macOS changes it a little on the way to the screen.

150 random settings of 3 s, half of them with automation, at 44.1 to 192 kHz: our sources give the same samples as the original, built natively
for both, except where the original reads past the end of its LFO table (below). `module.wasm` is identical in two thirds of them and within
-94 dB in the others, because of the `tan` of another C library.

## Changes to the sources

- The mix buffers are made in `setupProcessing`, not in `process` whenever the size of a block changes.
- The LFO read one value past the end of its table when it had counted to exactly the sample rate, and many when the sample rate got lower.
- At sample rates below 40 kHz the filter's range goes above half of it, where it isn't stable. There it stops just below.
- Denormal numbers in the reverb become 0, as `undenormalise` was meant to do: WebAssembly can't switch them off, and they are slow on Intel.
- Filter, decimator and bit crusher are written new from what they do. The original's versions of these few lines came from musicdsp.org (entries
  38, 124 and 96), which states no licence. They give the same samples.
- The version in the plugin's description is 1.0.3. It was the names of the macros.
- A state with a value that isn't 0..1 is refused. Its text field starts empty instead of with whatever was in memory.

## Changes to the pictures

The labels in `background.png` and `version.png` were set in Moon Flower, which is free for personal use only. `wclap/lettering.py` sets them
new in Amatic SC Bold, with the same places, sizes and colours; nothing else in the pictures is changed. Amatic SC is Copyright 2015 The
Amatic SC Project Authors (https://github.com/googlefonts/AmaticSC), SIL Open Font License 1.1. No font file is included. The design file,
which contains parts of the old font, is removed from this branch.

## As in the original

- Filter resonance and Bypass have no control in the editor, only in the host's list.
- The delay lines get their lengths when the plugin is made, for 44.1 kHz or the rate of an instance before. So the reverb is shorter at higher rates.
- Drift ("Wobble") has one read position for both channels, so the right one is a block ahead of the left one.
- The reverb's tail stays when the host resets the plugin.
- It has a note input that does nothing.
