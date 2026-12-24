# Building Dejmon Dock

Dejmon Dock uses Vala, GTK 3, Meson and Ninja.

The following build configuration was used on Zorin OS 18.2.

## Build dependencies

```bash
sudo apt install imagemagick build-essential pkg-config git meson ninja-build valac gettext cmake desktop-file-utils libxml2-utils libgtk-3-dev libgee-0.8-dev libgnome-menu-3-dev libbamf3-dev libwnck-3-dev libcanberra-dev libdbusmenu-glib-dev libdbusmenu-gtk3-dev libxi-dev libxfixes-dev libxtst-dev bamfdaemon
```

This dependency list is based on the upstream Ubuntu build
instructions and has not been independently tested on a clean system.

## Build the DEB package

Run from the root of the source tree:

    ./build-deb.sh

Output:

    dist/dejmon-dock_1.0.0_amd64.deb

Successfully tested on Zorin OS 18.2 on 24 December 2026.
A clean build environment has not yet been tested.
No root privileges are required.

## Licensing

Preserve the original copyright notices and license files.
Distribute the corresponding source code and applicable
build and installation scripts with binary releases.
