# Nodalix icon theme

Nodalix maintains this repository as the source of its desktop artwork:
Nodalix's own folders, files, devices, actions and status icons in `nodalix/icons`;
**Colloid** plus Nodalix artwork for application icons; and Nodalix's own cursors as
a separate theme. **Adwaita** provides any name the theme does not have. Upstream Colloid credits and licensing are
preserved below.

Custom application artwork lives in `src/apps/scalable`. Application IDs and
short-name aliases live in `links/apps/scalable`. Add a new SVG using its desktop
application ID and rerun the installer to include it in all theme variants.

The Nodalia app icons are included on Colloid's tile, drawn by `packages/app-icon` in
nodalia-design (see `NODALIX.md` for the list), as is the
Craft, ArtCraft Launcher, SolidCraft, Audacity 4 Portable, LACT and The
Witcher 3 artwork. The Nodalia apps are separate from the Craft apps and keep
their own icon names. `nodalix/legacy-icons.json` records hashes of
the previous generated icons so Nodalix OS can adopt those copies while
preserving independently edited icons. Application names and logos belong to
their respective projects.

The Nodalix cursors, their drawing script and build tool live in
`cursors/nodalix`. Nodalix OS pins a commit of this repository for both the icon
and cursor packages so a release uses a reproducible set of artwork.

## Default Nodalix icon theme

Run `./install.sh` (or `./install-nodalix.sh`) to build `Nodalix-Icons`.
It installs `apps/scalable` and the system icons of `nodalix/icons`, with
`Inherits=Adwaita,hicolor`, so Colloid never overrides Wi-Fi, Bluetooth,
volume, Settings, or other Shell/control symbols. Select it with
`gsettings set org.gnome.desktop.interface icon-theme Nodalix-Icons`.
It also builds `Nodalix-Icons-Flat`, which inherits everything and only redraws
Nodalix's own applications (`nodalix/app-styles/flat`).
The independent Nodalix cursor is selected using `cursor-theme=Nodalix`.

The legacy Colloid installer is retained for backwards compatibility and
requires explicit flags (for example, `./install.sh -n Colloid -t teal -b`).
New Nodalix desktop packages should install the Nodalix theme instead.

## Colloid icon theme

![1](preview.png?raw=true)

## Donate

If you like my project, you can buy me a coffee:

<span class="paypal"><a href="https://www.paypal.me/vinceliuice" title="Donate to this project using Paypal"><img src="https://www.paypalobjects.com/webstatic/mktg/Logo/pp-logo-100px.png" alt="PayPal donate button" /></a></span>

## Install tips

Usage:  `./install.sh`  **[OPTIONS...]**

```
-d, --dest DIR          Specify destination directory (Default: $HOME/.local/share/icons)
-n, --name NAME         Specify theme name (Default: Colloid)
-s, --scheme VARIANTS   Specify folder colorscheme variant(s) [default|nord|dracula|gruvbox|everforest|catppuccin|all]
-t, --theme VARIANTS    Specify folder color variant(s) [default|purple|pink|red|orange|yellow|green|teal|grey|all] (Default: blue)
-a, --alternative       Install alternative icons for software center and file-manager
-p, --kde-plasma        Replaces Apple logo with KDE Plasma logo.
-b, --bold              Install bolder panel icons version (1.5px size)
-notint, --notint       Disable Follow ColorSheme for folders on KDE Plasma
-h, --help              Show help
```
> For example: install teal nord version -> run: `./install.sh -s nord -t teal`

> For more information, run: `./install.sh -h`

![bold](https://github.com/vinceliuice/WhiteSur-icon-theme/blob/master/bold-size.png?raw=true)

![folders](folders.png?raw=true)

![schemes](schemes.png?raw=true)
