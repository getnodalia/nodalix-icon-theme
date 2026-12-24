#!/usr/bin/env bash
# Compose Nodalix Icons: Nodalix's own system icons and Colloid application artwork.
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NAME=Nodalix-Icons
if (( EUID == 0 )); then
  DEST=/usr/share/icons
else
  DEST="${XDG_DATA_HOME:-$HOME/.local/share}/icons"
fi

usage() {
  cat <<'USAGE'
Usage: ./install-nodalix.sh [-d DESTINATION] [-n THEME_NAME]

Installs Nodalix's own folders, files, devices, actions and status icons with the
Colloid application icons. Adwaita provides any name that neither set has.
Nodalix's own cursor theme is packaged separately from cursors/nodalix and
selected via GNOME's cursor-theme setting.
USAGE
}
while (( $# )); do
  case "$1" in
    -d|--dest)
      if (( $# < 2 )); then echo "Missing destination" >&2; exit 2; fi
      DEST="$2"; shift 2 ;;
    -n|--name)
      if (( $# < 2 )); then echo "Missing theme name" >&2; exit 2; fi
      NAME="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [[ ! "$NAME" =~ ^[A-Za-z0-9._-]+$ || "$NAME" == Nodalix ]]; then
  echo 'Invalid theme name (Nodalix is reserved for the cursor theme).' >&2
  exit 2
fi
for source in "$ROOT/src/apps/scalable" "$ROOT/links/apps/scalable" \
  "$ROOT/nodalix/icons/scalable" "$ROOT/nodalix/icons/symbolic"; do
  if [[ ! -d "$source" ]]; then
    echo "Missing icon source directory: $source" >&2
    exit 1
  fi
done
mkdir -p -- "$DEST"
if [[ -L "$DEST/$NAME" || ( -e "$DEST/$NAME" && ! -d "$DEST/$NAME" ) ]]; then
  echo "Refusing to overwrite a non-directory or symlink: $DEST/$NAME" >&2
  exit 1
fi

STAGING="$(mktemp -d "$DEST/.${NAME}.tmp.XXXXXXXX")"
BACKUP=
cleanup() {
  if [[ -n "${STAGING:-}" && -d "$STAGING" ]]; then rm -rf -- "$STAGING"; fi
  if [[ -n "${BACKUP:-}" && -d "$BACKUP" ]]; then
    if [[ ! -e "$DEST/$NAME" ]]; then mv -- "$BACKUP" "$DEST/$NAME"; fi
  fi
}
trap cleanup EXIT

mkdir -p -- "$STAGING/apps/scalable"
# Preserve custom artwork when a Colloid alias has the same basename.
cp -a -- "$ROOT/src/apps/scalable/." "$STAGING/apps/scalable/"
cp -an -- "$ROOT/links/apps/scalable/." "$STAGING/apps/scalable/"
# Keep the teal application accent already used by Nodalix's Colloid package.
find "$STAGING/apps/scalable" -maxdepth 1 -type f -name '*.svg' -exec sed -i 's/#60c0f0/#4DB6AC/g' {} +

# System icons are Nodalix's own, never Colloid's. Adwaita fills in what is missing.
cp -a -- "$ROOT/nodalix/icons/scalable" "$ROOT/nodalix/icons/symbolic" "$STAGING/"
# Colloid names some file types and devices as if they were apps: Nodalix's drawing wins.
for icon in "$STAGING"/scalable/*/*.svg; do
  alias="$STAGING/apps/scalable/${icon##*/}"
  if [[ -e "$alias" || -L "$alias" ]]; then
    # A link and not a removal: other Colloid names point at this one.
    ln -sfn -- "../../${icon#"$STAGING"/}" "$alias"
  fi
done

context_of() {
  case "$1" in
    actions) echo Actions ;; categories) echo Categories ;; devices) echo Devices ;;
    emblems) echo Emblems ;; emotes) echo Emotes ;; mimetypes) echo MimeTypes ;;
    places) echo Places ;; status) echo Status ;; *) echo UI ;;
  esac
}
DIRECTORIES=apps/scalable
SECTIONS=
for directory in "$STAGING"/scalable/*/ "$STAGING"/symbolic/*/; do
  directory="${directory#"$STAGING"/}"
  directory="${directory%/}"
  size=64
  if [[ "$directory" == symbolic/* ]]; then size=16; fi
  DIRECTORIES+=",$directory"
  SECTIONS+=$'\n'"[$directory]"$'\n'"Size=$size"$'\nMinSize=8\nMaxSize=512\nType=Scalable\n'
  SECTIONS+="Context=$(context_of "${directory##*/}")"$'\n'
done

cat > "$STAGING/index.theme" <<THEME
[Icon Theme]
Name=Nodalix Icons
Comment=Nodalix system icons with Colloid application icons
Inherits=Adwaita,hicolor
Directories=$DIRECTORIES

[apps/scalable]
Size=64
MinSize=16
MaxSize=512
Type=Scalable
Context=Applications
$SECTIONS
THEME

if command -v gtk-update-icon-cache >/dev/null 2>&1; then
  gtk-update-icon-cache -f -t "$STAGING"
fi

# cp -a keeps the checkout owner's uid, so a root install would leave a system
# theme that user could still edit. Take ownership while the tree is private.
if [[ "$EUID" -eq 0 ]]; then chown -R 0:0 -- "$STAGING"; fi
# mktemp makes the staging directory 0700, and a strict umask does the same to
# everything created inside it. An installed theme must be readable by every
# user, or GTK silently falls back to Adwaita for every application icon.
chmod -R u+rwX,go+rX,go-w -- "$STAGING"

if [[ -d "$DEST/$NAME" ]]; then
  BACKUP="$(mktemp -d "$DEST/.${NAME}.bak.XXXXXXXX")"
  rmdir -- "$BACKUP"
  mv -- "$DEST/$NAME" "$BACKUP"
fi
mv -- "$STAGING" "$DEST/$NAME"
STAGING=
if [[ -n "$BACKUP" ]]; then rm -rf -- "$BACKUP"; BACKUP=; fi
printf 'Installed %s (Nodalix system icons + Colloid apps) at %s\n' "$NAME" "$DEST/$NAME"
