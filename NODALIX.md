# Nodalix Icon Theme

Tema híbrido predeterminado de Nodalix OS, mantenido en un único repositorio:

- **GNOME Shell, controles, Wi-Fi, Bluetooth, estados y Ajustes:** iconos originales de **Adwaita**, heredados mediante `Inherits=Adwaita,hicolor`.
- **Aplicaciones:** [Colloid](https://github.com/vinceliuice/Colloid-icon-theme), más los SVG específicos de Nodalix en `src/apps/scalable/` y sus alias en `links/apps/scalable/`.
- **Cursor:** [Capitaine](https://github.com/keeferrourke/capitaine-cursors) personalizado, con fuentes en `cursors/nodalix/`. El cursor se elige mediante la configuración independiente `cursor-theme=Nodalix`, no con `icon-theme`.

La instalación principal **no copia iconos de acciones, estados, dispositivos o símbolos de Colloid**. Adwaita se actualiza con el sistema, sin duplicar sus archivos en este repositorio.

## Dónde meter un icono nuevo

Copia el SVG en `src/apps/scalable/` con el mismo nombre que el campo `Icon=` del `.desktop`, sin extensión.

Ejemplo: si el escritorio dice `Icon=org.audacityteam.Audacity4portable`, el archivo es `src/apps/scalable/org.audacityteam.Audacity4portable.svg`.

`./install.sh` copia esa carpeta tal cual. La variante oscura enlaza los iconos de aplicaciones a la clara, así que basta con dejarlos una vez en `scalable`.

## Instalar el tema híbrido de Nodalix

```sh
./install.sh
# Equivalente: ./install-nodalix.sh
gsettings set org.gnome.desktop.interface icon-theme 'Nodalix-Icons'
```

El instalador crea `~/.local/share/icons/Nodalix-Icons` (o `/usr/share/icons/Nodalix-Icons` con permisos de root). Solo incluye `apps/scalable` y hereda todo lo demás de Adwaita. No instala cursores: se gestionan de forma independiente desde `cursors/nodalix/`.

Para mantener compatibilidad con paquetes históricos, `./install.sh -n Colloid -t teal -b` conserva la instalación completa de Colloid, **pero no debe seleccionarse como tema global de Nodalix**.

## Iconos de Nodalix

| Aplicación | Archivo |
| --- | --- |
| Craft Launcher | `ai.storyteller.artcraft-launcher.svg` |
| CADCraft | `ai.storyteller.cadcraft.svg` |
| Craft Anything | `ai.storyteller.craft-anything.svg` |
| DeckCraft | `ai.storyteller.deckcraft.svg` |
| DesignCraft | `ai.storyteller.designcraft.svg` |
| EffectCraft | `ai.storyteller.effectcraft.svg` |
| FigCraft | `ai.storyteller.figcraft.svg` |
| FilmCraft | `ai.storyteller.filmcraft.svg` |
| GridCraft | `ai.storyteller.gridcraft.svg` |
| LightCraft | `ai.storyteller.lightcraft.svg` |
| MaterialCraft | `ai.storyteller.materialcraft.svg` |
| PDFCraft | `ai.storyteller.pdfcraft.svg` |
| PhotoCraft | `ai.storyteller.photocraft.svg` |
| SoundCraft | `ai.storyteller.soundcraft.svg` |
| TextureCraft | `ai.storyteller.texturecraft.svg` |
| VectorCraft | `ai.storyteller.vectorcraft.svg` |
| WordCraft | `ai.storyteller.wordcraft.svg` |
| SolidCraft | `io.tangencylabs.solidcraft.svg` |
| Audacity 4 portable | `org.audacityteam.Audacity4portable.svg` |

Craft Launcher, SolidCraft y Audacity 4 portable usan el fondo de baldosa de Colloid. El resto de Craft entra con el margen del tema, sobre el lienzo de 256. Las apps Nodalia tienen su propia tabla abajo.

## Aplicaciones Nodalia

Cada app Nodalia lleva la figura histórica de su oficio, dibujada en colores planos sobre un dibujo grande de lo que hace la app; el color y el fondo dicen de qué suite es. Van en la retícula de Colloid: baldosa de 224 px dentro del lienzo de 256 (16 px de margen), radio de 51,5 px y la misma sombra suave. Son apps propias, separadas de las Craft: los iconos `ai.storyteller.*` e `io.tangencylabs.solidcraft` siguen siendo los de las Craft, y el de cada app Nodalia va con su propio nombre, `dev.danielmiguelt.<App>`, que es el `Icon=` de su `.desktop`.

Tres apps se instalan con Nodalix y aquí no llevan su retrato, que es para los demás sistemas y viaja con cada app: Vinilo enlaza al icono de música de Colloid (`gnome-music.svg`), y Brújula y Buzón llevan un objeto (ver más abajo).

| Aplicación | Archivo | Alias |
| --- | --- | --- |
| Ábaco | `dev.danielmiguelt.Abaco.svg` | `abaco` |
| Ágora | `dev.danielmiguelt.Agora.svg` | `agora` |
| Ánima | `dev.danielmiguelt.Anima.svg` | `anima` |
| Celdas | `dev.danielmiguelt.Celdas.svg` | `celdas` |
| Circuito | `dev.danielmiguelt.Circuito.svg` | `circuito` |
| Código | `dev.danielmiguelt.Codigo.svg` | `codigo` |
| Forja | `dev.danielmiguelt.Forja.svg` | `forja` |
| Hito | `dev.danielmiguelt.Hito.svg` | `hito` |
| Lámina | `dev.danielmiguelt.Lamina.svg` | `lamina` |
| Letra | `dev.danielmiguelt.Letra.svg` | `letra` |
| Lienzo | `dev.danielmiguelt.Lienzo.svg` | `lienzo` |
| Lumbre | `dev.danielmiguelt.Lumbre.svg` | `lumbre` |
| Luz | `dev.danielmiguelt.Luz.svg` | `luz` |
| Orbe | `dev.danielmiguelt.Orbe.svg` | `orbe` |
| Papel | `dev.danielmiguelt.Papel.svg` | `papel` |
| Pliego | `dev.danielmiguelt.Pliego.svg` | `pliego` |
| Pluma | `dev.danielmiguelt.Pluma.svg` | `pluma` |
| Pulso | `dev.danielmiguelt.Pulso.svg` | `pulso` |
| Toma | `dev.danielmiguelt.Toma.svg` | `toma` |
| Torno | `dev.danielmiguelt.Torno.svg` | `torno` |
| Trama | `dev.danielmiguelt.Trama.svg` | `trama` |
| Vortia | `dev.danielmiguelt.Vortia.svg` | `vortia` |

Son dibujos vectoriales sin imágenes incrustadas ni filtros. Los hace `tools/app-icon` de [nodalia-design](https://github.com/getnodalia/nodalia-design), donde `docs/iconography.md` dice quién es cada figura, y se copian aquí tal cual desde `brand/app-icons/linux-theme/` de [foundation](https://github.com/getnodalia/foundation). El retrato de partida es de dominio público y su fuente está en el registro de atribución de cada app.

`tools/nodalia-app-icon.py` queda para ajustar a la retícula un icono que solo exista como imagen: el primer argumento es la imagen, el segundo el `Icon=` del `.desktop`, y escribe `src/apps/scalable/<nombre>.svg`. Solo necesita Pillow.

## Aplicaciones de Nodalix

| Aplicación | Archivo | Alias |
| --- | --- | --- |
| Nodalix Store (Tienda) | `os.nodalix.Store.svg` | `nodalix-store`, `os.nodalix.Store.Devel` |
| Monitor del sistema | `os.nodalix.Monitor.svg` | — |
| Ajustes | `os.nodalix.Settings.svg` | — |
| Archivos (Archivador) | `os.nodalix.Archivador.svg` | — |
| Terminal | `os.nodalix.Terminal.svg` | — |
| Vista previa | `os.nodalix.Vista.svg` | — |
| Calculadora | `os.nodalix.Calculator.svg` | — |
| Editor de texto | `os.nodalix.Editor.svg` | — |
| Capturas | `os.nodalix.Screenshot.svg` | — |
| Calendario | `os.nodalix.Calendar.svg` | — |
| Mapas | `os.nodalix.Maps.svg` | — |
| Notas | `os.nodalix.Notes.svg` | — |
| Recordatorios | `os.nodalix.Reminders.svg` | — |
| Tiempo | `os.nodalix.Weather.svg` | — |
| Brújula | `dev.danielmiguelt.Brujula.svg` | `brujula`, `org.gnome.Epiphany` |
| Buzón | `dev.danielmiguelt.Buzon.svg` | — |

Las apps Nodalia llevan el retrato de una persona; las del sistema llevan un **objeto**: dibujado como un grabado (contorno de tinta, relleno de papel y sombra rayada), en blanco y negro sobre el color de la app y saliendo del borde inferior de la baldosa. Son los iconos que usan los `.desktop` de las apps propias de Nodalix; los de GNOME System Monitor y GNOME Settings no cambian.

- **Archivador:** un archivador de tres cajones sobre turquesa (`#1FAED2` a `#0A7C9B`).
- **Ajustes:** un regulador centrífugo, el mecanismo que mantiene una máquina en su punto, sobre violeta (`#8468F2` a `#5636CC`).
- **Monitor del sistema:** un manómetro sobre verde (`#16B598` a `#0A826C`).
- **Nodalix Store:** una balanza de tienda, con género en un plato y una pesa en el otro, sobre naranja (`#F7A224` a `#D97400`). Sustituye al icono de Bazaar (`io.github.kolunmi.Bazaar.svg`), que se mantiene solo para el Bazaar original.
- **Terminal:** un manipulador de telégrafo, la primera forma de teclear una orden en un cable, sobre gris pizarra (`#5A6478` a `#2A3040`).
- **Vista previa:** una lupa sobre una lámina con un paisaje, sobre azul (`#3D8CF5` a `#1A5CC4`).
- **Calculadora:** un ábaco sobre rojo coral (`#F0655C` a `#C43530`).
- **Editor de texto:** una pluma en su tintero, sobre rosa (`#DF5A9C` a `#AC2C6E`).
- **Capturas:** una cámara de fuelle, sobre verde oliva (`#93A344` a `#616F24`).
- **Brújula:** un compás de barco colgado de su horquilla, sobre el verde de la app (`#55DA96` a `#19A662`).
- **Buzón:** un buzón de columna con una carta entrando, sobre el rojo de la app (`#F76558` a `#C9271D`).
- **Calendario:** un calendario de taco sobre su peana, sobre teja (`#EE7C4B` a `#B9461C`).
- **Mapas:** un globo terráqueo de sobremesa en su meridiano, sobre ocre (`#CBA063` a `#936A2E`).
- **Notas:** un cuaderno con su cinta y un lápiz encima, sobre amarillo (`#F5C73A` a `#C99500`).
- **Recordatorios:** una lista en su tablilla, con lo hecho marcado, sobre índigo (`#6472EA` a `#3540B2`).
- **Tiempo:** una veleta de gallo, sobre azul cielo (`#66C1F2` a `#2886C6`).

Los dibuja `tools/nodalix-system-icons.py`, que solo necesita Python: sin argumentos regenera todos y con uno o varios nombres, solo esos. Un icono no se retoca a mano; se cambia el dibujo en el script y se regenera. Los dibujos son originales y vectoriales, sobre la retícula de Colloid (baldosa de 224 px en el lienzo de 256, radio de 51,5 px y una franja de sombra de una sola pieza). Usan solo trazados, recortes y un degradado de dos tonos: sin filtros, patrones, fuentes ni imágenes incrustadas, para que cualquier renderizador de SVG los pinte igual. El rayado son líneas reales recortadas a su forma, y la sombra del objeto es el propio objeto en negro, dos veces y desplazado.

Cada uno es un archivo propio: no son enlaces a `file-manager.svg`, `preferences-system.svg` ni `utilities-system-monitor.svg`, que siguen siendo los iconos genéricos de Colloid con sus muchos alias.

## Iconos Colloid para más aplicaciones

`tools/colloid-glyph-icons.py` dibuja iconos con la retícula de Colloid (baldosa de 224 px en el lienzo de 256, radio de 51,5 px, sombra suave, degradado de dos tonos y un glifo blanco) para aplicaciones que el tema aún no cubría. Los glifos son originales: sugieren lo que hace la app y no copian su logotipo, y no usan texto, así que no dependen de ninguna fuente. Sin argumentos regenera todos; con uno o varios nombres, solo esos.

| Aplicación | Archivo |
| --- | --- |
| Contrast | `org.gnome.design.Contrast.svg` |
| Emblem | `org.gnome.design.Emblem.svg` |
| Palette | `org.gnome.design.Palette.svg` |
| Helvum | `org.pipewire.Helvum.svg` |
| Packet | `io.github.nozwock.Packet.svg` |
| Embellish | `io.github.getnf.embellish.svg` |
| Podman Desktop | `io.podman_desktop.PodmanDesktop.svg` |
| DistroShelf | `com.ranfdev.DistroShelf.svg` |
| Network Displays | `org.gnome.NetworkDisplays.svg` |
| Ignition | `io.github.flattool.Ignition.svg` |
| Binary | `io.github.fizzyizzy05.binary.svg` |
| Cavalier | `org.nickvision.cavalier.svg` |
| Hidamari | `io.github.jeffshee.Hidamari.svg` |
| Flowtime | `io.github.diegoivanme.flowtime.svg` |
| Save Desktop | `io.github.vikdevelop.SaveDesktop.svg` |
| Speech Note | `net.mkiol.Speech-Note.svg` |
| Tagger | `org.nickvision.tagger.svg` |
| Money | `org.nickvision.money.svg` |
| Kasts | `org.kde.kasts.svg` |

Además, varias apps de Flathub traen un ID distinto del que el tema ya conocía y ahora reutilizan el icono existente mediante alias: Zen Browser (`io.github.zen_browser.zen`), LibreOffice (`org.libreoffice.LibreOffice`), Telegram Desktop (`io.github.tdesktop_x64.TelegramDesktop`), Element (`im.element.Element`), Notion (`com.notion.Notion`), Proton Mail (`me.proton.Mail`), Ryujinx (`io.github.ryubing.Ryujinx`), RawTherapee (`org.rawtherapee.RawTherapee`), VirtualBox (`org.virtualbox.VirtualBox`), VMware Workstation (`com.vmware.Workstation`) y Jellyfin Desktop (`org.jellyfin.JellyfinDesktop`).
