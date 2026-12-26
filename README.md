# Amoleo · OS for Game Boy Advance

> **Origins.** Amoleo · OS began as a fork of [slot. advance](https://github.com/FrankieT19/slot-advance) by [frankiet19](https://github.com/FrankieT19), and much of it remains their work. slot. advance is itself a port of [slot.](https://github.com/slot-cfw/slot) to the Game Boy Advance. Full credit is due to both projects.
>
> **An experiment and a learning project.** This is a personal project of mine for trying out ideas and learning. You are welcome to use and fork it, but for most users I recommend [slot. advance](https://github.com/FrankieT19/slot-advance) on the Omega DE and EverDrive GBA Pro, and [Krikzz's official OS](https://krikzz.com) on the GBA Mini / X5.

The Amoleo · OS menus for the EZ-FLASH Omega Definitive Edition, EverDrive GBA Pro and EverDrive GBA Mini / X5.

**For the main Amoleo · OS readme, including features, screenshots and installation, please go to [Amoleo-OS](https://github.com/ValadAmoleo/Amoleo-OS).**

## Building

```sh
git clone --recursive https://github.com/ValadAmoleo/Amoleo-OS-GBA.git
cd Amoleo-OS-GBA
python tools/build.py --target omega-de --devkitpro C:/devkitPro
```

`hub/` is the main repository, for the art converters and the files the menus share. In an existing clone, run `git submodule update --init`. See the [build instructions](docs/BUILD.md).

## Licence and trade marks

"Amoleo" and "Amoleo OS" identify my own projects, published at [www.amoleo.com](https://www.amoleo.com), and are not covered by the code's licence. See [Licence and trade marks](https://github.com/ValadAmoleo/Amoleo-OS#licence-and-trade-marks).

## Credits

slot. design by [Brandon Kowalski and contributors](https://github.com/slot-cfw/slot), with cartridge artwork by [Markus](https://github.com/MarkusMaribu). GBA port and DS Style by [frankiet19](https://github.com/FrankieT19), built on the EZ-FLASH kernels and SimpleLight. The EverDrive port uses Krikzz's native loader and in-game menu, with hardware research informed by [EverFront](https://github.com/nelynes/everfront). GB/GBC use a modified [Satoru](https://github.com/Excalica/Satoru) build on Pro and Jagoomba on Omega. The optional Chunky font is [Unscii](https://github.com/viznut/unscii) by viznut.

[Cartridge comparison](docs/CARTRIDGE_PARITY.md) · [Licence](LICENSE) · [Notices](NOTICE.md)
