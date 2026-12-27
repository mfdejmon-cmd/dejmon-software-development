<!-- Modified for Dejmon Dock by Miroslav Fotyi (Dejmon). Modifications released 2026-12-24; attribution updated 2026-12-27. -->
# Dejmon Dock 1.0.1

**Dejmon Software Development**

[Česká dokumentace](README.cs.md)

Dejmon Dock is a native, customizable application launcher
for Linux desktop environments running X11.

Developed by Miroslav Fotyi – Dejmon, based on Plank Reloaded.

## Features

- Dock positioning on all four screen edges.
- Automatic and intelligent hiding.
- Adjustable icon size, zoom and appearance.
- Graphical application picker.
- Application groups with graphical management.
- Drag-and-drop grouping with optional Ctrl requirement.
- Extract applications from groups or dissolve groups.
- Ten integrated docklets.
- Eight selectable Dejmon Dock icons.
- Application language selection.
- Configurable main icon visibility and position.
- Configuration backup, restoration and reset.
- Automatic startup and dock restart.
- Integrated development certificate.

## System requirements

- Linux, x86-64 (amd64).
- X11 desktop session.
- Tested on Zorin OS 18.2.
- Wayland is not supported.
- Other Linux distributions have not yet been validated.

## Installation

Download the DEB package and open a terminal in its directory:

```bash
sudo apt install ./dejmon-dock_1.0.1_amd64.deb
```

Launch Dejmon Dock from the application menu or run:

```bash
dejmon-dock
```

## Uninstallation

```bash
sudo apt remove dejmon-dock
```

User configuration is retained for future installations.

## Documentation

- [Czech documentation](README.cs.md)
- [Installation guide](INSTALACE.md)
- [English user guide](USER-GUIDE.md)
- [Czech user guide](PRIRUCKA.md)
- [Build instructions](BUILD.md)
- [Release history](CHANGELOG.md)
- [Authors and attribution](AUTHORS.md)

## License

Based on [Plank Reloaded](https://github.com/zquestz/plank-reloaded)
and the original Plank project.

Original copyright notices and applicable GPL and LGPL licenses
are retained. See COPYING and COPYING.LGPL2.1.

Copyright 2026 Miroslav Fotyi – Dejmon, for the Dejmon Dock modifications.
