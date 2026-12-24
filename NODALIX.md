# Nodalix Icon Theme

Tema predeterminado de Nodalix OS, mantenido en un único repositorio:

- **Carpetas, archivos, dispositivos, acciones, estados y controles:** iconos propios de Nodalix, en `nodalix/icons/`. Son 71 de color (`scalable/`) y los símbolos de una sola tinta que GTK tiñe con el color del texto (`symbolic/`). Llevan los nombres estándar de freedesktop, así que los usa cualquier app que respete el tema del sistema. Un nombre que no esté se hereda de **Adwaita** (`Inherits=Adwaita,hicolor`).
- **Aplicaciones:** [Colloid](https://github.com/vinceliuice/Colloid-icon-theme), más los SVG específicos de Nodalix en `src/apps/scalable/` y sus alias en `links/apps/scalable/`.
- **Cursor:** cursores propios de Nodalix, dibujados por `cursors/nodalix/draw.py`. El cursor se elige mediante la configuración independiente `cursor-theme=Nodalix`, no con `icon-theme`.

La instalación principal **no copia iconos de acciones, estados, dispositivos o símbolos de Colloid**. GNOME Shell y algunas apps llevan dentro parte de sus símbolos; esos no los cambia ningún tema.

## Dónde meter un icono nuevo

Copia el SVG en `src/apps/scalable/` con el mismo nombre que el campo `Icon=` del `.desktop`, sin extensión.

Ejemplo: si el escritorio dice `Icon=org.audacityteam.Audacity4portable`, el archivo es `src/apps/scalable/org.audacityteam.Audacity4portable.svg`.

`./install.sh` copia esa carpeta tal cual. La variante oscura enlaza los iconos de aplicaciones a la clara, así que basta con dejarlos una vez en `scalable`.

## Instalar el tema de Nodalix

```sh
./install.sh
# Equivalente: ./install-nodalix.sh
gsettings set org.gnome.desktop.interface icon-theme 'Nodalix-Icons'
```

El instalador crea `~/.local/share/icons/Nodalix-Icons` (o `/usr/share/icons/Nodalix-Icons` con permisos de root). Incluye `apps/scalable`, `scalable/` y `symbolic/`, y hereda de Adwaita lo que falte. No instala cursores: se gestionan de forma independiente desde `cursors/nodalix/`.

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

Cada app Nodalia lleva la cara de la figura histórica de su oficio, dibujada en colores planos y con un rasgo convertido en una pieza de lo que hace la app; el color dice de qué suite es. Es el icono oficial: quien elige otro dibujo dentro de la app lo ve también en el dock, porque la app escribe entonces su propia entrada de escritorio. Van en la retícula de Colloid: baldosa de 224 px dentro del lienzo de 256 (16 px de margen), radio de 51,5 px y la misma sombra suave. Son apps propias, separadas de las Craft: los iconos `ai.storyteller.*` e `io.tangencylabs.solidcraft` siguen siendo los de las Craft, y el de cada app Nodalia va con su propio nombre, `dev.danielmiguelt.<App>`, que es el `Icon=` de su `.desktop`.

Tres apps se instalan con Nodalix y aquí no llevan su cara, que es para los demás sistemas y viaja con cada app: Vinilo enlaza al icono de música de Colloid (`gnome-music.svg`), y Brújula y Buzón llevan el icono de Nodalix (ver más abajo).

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
| Relieve | `dev.danielmiguelt.Relieve.svg` | `relieve` |
| Toma | `dev.danielmiguelt.Toma.svg` | `toma` |
| Torno | `dev.danielmiguelt.Torno.svg` | `torno` |
| Trama | `dev.danielmiguelt.Trama.svg` | `trama` |
| Vortia | `dev.danielmiguelt.Vortia.svg` | `vortia` |

Son dibujos vectoriales sin imágenes incrustadas ni filtros. Los hace `packages/app-icon` de [nodalia-design](https://github.com/getnodalia/nodalia-design), donde `docs/iconography.md` dice quién es cada figura, y se copian aquí tal cual desde `brand/app-icons/linux-theme/` de [foundation](https://github.com/getnodalia/foundation). Ninguno calca una fotografía ni otro cuadro.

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
| Enlace móvil | `nodalix-phone-link.svg` | — |
| Logo de Nodalix OS | `nodalix-logo.svg` | — |

El sistema y sus apps predeterminadas llevan de serie el estilo **Cristal** (Porcelana): la misma baldosa blanca para todas, y el color y el volumen en el objeto, iluminado desde arriba. Son los iconos que usan los `.desktop` de las apps propias de Nodalix; los de GNOME System Monitor y GNOME Settings no cambian.

- **Logo de Nodalix OS:** la N plegada, en azul y turquesa.
- **Archivador:** una carpeta azul con un papel.
- **Ajustes:** un engranaje de acero.
- **Monitor del sistema:** una pantalla con un pulso verde.
- **Nodalix Store:** una bolsa violeta, sin letra. El icono de Bazaar (`io.github.kolunmi.Bazaar.svg`) se mantiene solo para el Bazaar original.
- **Brújula:** una brújula naranja.
- **Buzón:** un sobre rojo.
- **Notas:** una libreta de cabecera amarilla.
- **Calculadora:** una calculadora de bolsillo.
- **Terminal:** una pantalla con su línea de órdenes.
- **Vista previa:** una foto y una lupa.
- **Editor de texto:** una página con líneas y cursor.
- **Capturas:** una cámara.
- **Calendario:** un mes con el día marcado.
- **Mapas:** un mapa plegado con su chincheta.
- **Recordatorios:** una lista con casillas.
- **Tiempo:** sol y nube.
- **Enlace móvil:** un teléfono que envía una tarjeta.

Los dibuja `tools/nodalix-system-icons.py`, que solo necesita Python: sin argumentos regenera todos y con uno o varios nombres, solo esos. Un icono no se retoca a mano; se cambia el dibujo en el script y se regenera. Los dibujos son originales y vectoriales, sobre una baldosa de 224 px con esquinas continuas en un lienzo de 256. Usan solo trazados, recortes y degradados lineales: sin filtros, patrones, fuentes ni imágenes incrustadas, para que cualquier renderizador de SVG los pinte igual. Las sombras suaves son copias translúcidas de la forma, cada una un poco más ancha.

Cada uno es un archivo propio: no son enlaces a `file-manager.svg`, `preferences-system.svg` ni `utilities-system-monitor.svg`, que siguen siendo los iconos genéricos de Colloid con sus muchos alias.

### Otros estilos para elegir

`nodalix/app-styles/` guarda otros dibujos de estas mismas aplicaciones. El instalador hace con cada carpeta un tema aparte que solo contiene esos iconos y hereda todo lo demás de `Nodalix-Icons`, así que elegir uno no cambia carpetas, símbolos ni otras apps.

| Estilo | Carpeta | Tema instalado |
| --- | --- | --- |
| Cristal (de serie) | `src/apps/scalable/` | `Nodalix-Icons` |
| Plano | `nodalix/app-styles/flat/` | `Nodalix-Icons-Flat` |

El estilo **Plano** es el de los iconos de Nodalia: una baldosa de un solo color y el objeto hecho de piezas macizas separadas por una junta constante. Se elige en Ajustes, en Apariencia, o con `gsettings set org.gnome.desktop.interface icon-theme Nodalix-Icons-Flat`. Un icono que se añada a un estilo tiene que existir antes en `src/apps/scalable/`.

## Regenerar los iconos de Nodalix

Los de Cristal los dibuja `tools/nodalix-system-icons.py`. Los del estilo Plano y los iconos del sistema (`nodalix/icons/`) los dibuja `packages/icons/desktop` de [nodalia-design](https://github.com/getnodalia/nodalia-design): un icono no se retoca aquí a mano, se cambia el dibujo allí y se regenera.

```sh
npm run desktop -w @nodalia/icons    # en la raíz de nodalia-design
cd packages/icons
cp dist/desktop/apps/*.svg    RUTA/nodalix-icon-theme/nodalix/app-styles/flat/
cp -r dist/desktop/scalable   RUTA/nodalix-icon-theme/nodalix/icons/
cp -r dist/desktop/symbolic   RUTA/nodalix-icon-theme/nodalix/icons/
```

Los dibujos son originales y vectoriales, solo trazados rellenos: sin filtros, patrones, fuentes, degradados ni imágenes incrustadas.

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
