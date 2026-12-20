# Rice_of_hate

Personal rice for an MSI laptop (GF63 Thin 11UC). Artix Linux (OpenRC) + niri + waybar.

Theme: **Sin City / adidas archive**. Black, red and white, taken from the wallpaper `images/adidas/adidaswall.png`.

| | Color | Where |
|---|---|---|
| ink | `#090607` | waybar background |
| red | `#d32317` | main accent: active workspace, clock, VPN |
| blood | `#a21618` | secondary accent: borders, selection, sliders |
| bone | `#fbfafa` | text |
| ash | `#a59ea1` | inactive elements |
| GTK background | `#1f1a1b` | windows of GTK3/GTK4 apps |
| alacritty background | `#151011` | terminal |

## What's inside

```
dotfiles/
├── .config/
│   ├── niri/          # WM; red/blood window border gradient
│   ├── waybar/        # bar + icons/ (trefoil, tray icons)
│   │   ├── backup-gruvbox/          # old theme
│   │   └── backup-sincity-jbmono/   # Sin City variant before the latest tweaks
│   ├── alacritty/     # themes/sincity.toml is imported from alacritty.toml
│   ├── gtk-3.0/       # settings.ini → gtk-theme-name=SinCity
│   ├── gtk-4.0/       # gtk.css: libadwaita colors + rules for non-adwaita apps (pavucontrol)
│   ├── fuzzel/, ranger/, nvim/, wlogout/, qt5ct/, qt6ct/, btop/, cava/, ...
├── .themes/SinCity/   # GTK3 theme (recolored Eonyze), used by nemo
├── .icons/SinCity/    # icon theme: red Adwaita folders and mimetypes
├── .local/share/icons/hicolor/scalable/apps/   # Telegram tray icons (monochrome mode)
├── scripts/           # VPN (sing-box) toggle/start/stop
├── .zshrc
└── .p10k.zsh          # powerlevel10k, blood-red directory segment
images/adidas/         # wallpapers, adidaswall.png is the main one
```

## Install

Copy the files into your home directory:

```sh
git clone git@github.com:TotalFH/Rice_of_hate.git
cd Rice_of_hate/dotfiles
cp -a .config/. ~/.config/
cp -a .themes ~/          # ~/.themes/SinCity
cp -a .icons ~/           # ~/.icons/SinCity
mkdir -p ~/.local/share/icons && cp -a .local/share/icons/. ~/.local/share/icons/
cp .zshrc .p10k.zsh ~/
mkdir -p ~/documents/scripts && cp scripts/* ~/documents/scripts/
mkdir -p ~/images && cp -a ../images/adidas ~/images/
gtk-update-icon-cache -f -t ~/.icons/SinCity
```

Configs use absolute paths under `/home/blxndxdas/` (waybar icons, wlogout icons, VPN scripts). GTK CSS expands neither `~` nor `$HOME`, hence the hardcoding. On another user account, fix them:

```sh
grep -rl '/home/blxndxdas' ~/.config/waybar ~/.config/wlogout ~/.config/niri | xargs sed -i "s|/home/blxndxdas|$HOME|g"
```

### Steps that are not in the repo files

**1. gsettings (GTK theme and icon theme).** These are stored in dconf, not in config files. nemo and some other apps read them from there:

```sh
gsettings set org.gnome.desktop.interface gtk-theme   'SinCity'
gsettings set org.gnome.desktop.interface icon-theme  'SinCity'
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
```

**2. VPN without a password (sudoers).** The scripts call `sudo -n rc-service sing-box ...`. Without this rule, the VPN toggle (waybar click, `Mod+X`/`Mod+Z`) silently does nothing:

```sh
echo "$USER ALL=(root) NOPASSWD: /usr/bin/rc-service sing-box start, /usr/bin/rc-service sing-box stop, /usr/bin/rc-service sing-box restart" \
  | sudo tee /etc/sudoers.d/sing-box >/dev/null
sudo chmod 440 /etc/sudoers.d/sing-box
sudo visudo -cf /etc/sudoers.d/sing-box
```

**3. Telegram tray icon.** In Telegram: Settings → Advanced → enable **Monochrome icon**, then restart Telegram. It will then use the icons from `~/.local/share/icons/hicolor`.

**4. Packages.** waybar, niri, swaybg, alacritty, fuzzel, nemo, nautilus, pavucontrol, flameshot, `ttf-jetbrains-mono-nerd`, zsh + oh-my-zsh + powerlevel10k, sing-box.

## Waybar

- VPN indicator follows the `sbtun` interface: red when on, dimmed when off. Click to toggle.
- Temperature above 85°C: the snowflake becomes a red thermometer.
- First workspace shows the adidas trefoil (`icons/trefoil.png`, `trefoil-active.png`).
- Tray: custom icons for flameshot, MControlCenter, Telegram. The right-click menu highlights the hovered item in red.

To roll back to the old theme:

```sh
cp ~/.config/waybar/backup-gruvbox/* ~/.config/waybar/ && pkill waybar; waybar &
```

## What can break after updates

None of this is reset by a reboot or by `pacman` (everything lives in `$HOME`). Major updates can still shift a few things:

- **GTK4.** The pavucontrol rules (tabs, sliders) depend on the structure of GTK's built-in theme. If a new GTK changes it, the blue accent may come back. Fix in `~/.config/gtk-4.0/gtk.css`.
- **Waybar.** Renamed CSS classes would break the style of the affected module.
- **Adwaita icons.** New folder or mimetype icons in an update stay blue until they are recolored in `~/.icons/SinCity`.
- **Telegram.** An update may bring back its own tray icon.

### Cursor, fetch and the rice layout

- Cursor: [Bibata Modern Classic](https://github.com/ful1e5/Bibata_Cursor) (not vendored). Install it:
  ```sh
  curl -fsSL https://github.com/ful1e5/Bibata_Cursor/releases/download/v2.0.7/Bibata-Modern-Classic.tar.xz | tar -xJ -C ~/.local/share/icons
  gsettings set org.gnome.desktop.interface cursor-theme Bibata-Modern-Classic
  ```
  niri picks it up from its `cursor {}` block; `~/.icons/default/index.theme` covers X11/Qt apps.
- `Mod+[` runs `scripts/rice-layout.sh`: a 2×2 grid on the first free workspace with fastfetch (trefoil logo), btop (`sincity` theme), cava (red gradient) and a shell. Press again to jump back to it. Copy the script to `~/documents/scripts/` or fix the path in `niri/config.kdl`.

### Theme switcher (Sin City ⇄ Aqua)

`Mod+J` opens a fuzzel menu with the themes; `~/.config/themes/theme-switch <name>` does the same from a shell.

- `~/.config/themes/<name>/palette.conf` holds one palette per theme (same color roles in every theme).
- `~/.config/themes/templates/` contains the configs with `{{ROLE}}` placeholders, plus the original Sin City images. The switcher renders waybar, niri, fuzzel, alacritty, cava, btop, hyprlock, wlogout, GTK4, fastfetch, p10k, the Obsidian theme and the PNG icons, then switches the GTK and icon theme (`SinCity` / `Aqua`) and reloads waybar and cava.
- Edits to a live config are folded back into its template on the next switch, so you can keep editing configs normally.
- To add a theme, copy `aqua/palette.conf` and change the colors. Generate its GTK and icon themes with `~/.config/themes/tools/recolor-theme.py ~/.themes/SinCity ~/.themes/<Name> <Name> '#accent'`, and the same for `~/.icons/SinCity`.
- Paths that belong to one machine are set at the top of `theme-switch`: the Obsidian vault and the LibreWolf profile.
- The Obsidian theme lives in `obsidian/Sin City/`. Copy it to `<vault>/.obsidian/themes/`.

### SDDM login screen (SilentSDDM)

`sddm/silent/` holds a Sin City config and background for the [SilentSDDM](https://github.com/uiriansan/SilentSDDM) theme: a dark background with the glowing trefoil, a square red password field with `†` dots, and the clock and date on the lock screen.

```sh
sudo cp sddm/silent/backgrounds/sincity.png /usr/share/sddm/themes/silent/backgrounds/
sudo cp sddm/silent/configs/sincity.conf /usr/share/sddm/themes/silent/configs/
sudo sed -i 's|^ConfigFile=configs/default.conf|ConfigFile=configs/sincity.conf|' /usr/share/sddm/themes/silent/metadata.desktop
```
