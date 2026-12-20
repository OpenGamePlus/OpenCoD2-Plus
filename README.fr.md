# OpenCoD2-Plus

<p align="center"><img src="docs/banner.svg" alt="OpenCoD2-Plus" width="100%"></p>

![Status: in development](https://img.shields.io/badge/status-in%20development-orange)
[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-blue)](LICENSE)
[![Release](https://img.shields.io/github/v/release/OpenGamePlus/OpenCoD2-Plus)](https://github.com/OpenGamePlus/OpenCoD2-Plus/releases/latest)
![Platforms: Linux | Windows](https://img.shields.io/badge/platform-Linux%20%7C%20Windows-lightgrey)
![Architectures: x86 | x64](https://img.shields.io/badge/arch-x86%20%7C%20x64-lightgrey)
![CoD2 1.0 | 1.3 | 1.3 Plus](https://img.shields.io/badge/CoD2-1.0%20%7C%201.3%20%7C%201.3%20Plus-c9a458)
[![Fork of opencod2/opencod2](https://img.shields.io/badge/fork%20of-opencod2%2Fopencod2-555)](https://github.com/opencod2/opencod2)
[![Last commit](https://img.shields.io/github/last-commit/OpenGamePlus/OpenCoD2-Plus/dev)](https://github.com/OpenGamePlus/OpenCoD2-Plus/commits/dev)
[![Docs](https://img.shields.io/badge/docs-online-c9a458)](https://opengameplus.github.io/OpenCoD2-Plus/)

[Español](README.es.md) · [English](README.md) · [Português](README.pt.md) · **Français** · [Deutsch](README.de.md) · [Русский](README.ru.md)

**Call of Duty 2 est toujours vivant.** OpenCoD2-Plus est le moteur multijoueur de Call of Duty 2 reconstruit à partir de son code source : le client et le serveur dédié, pour Windows et Linux, réalisé par des gens qui jouent encore au jeu et continuent de l'améliorer.

C'est un fork de [opencod2/opencod2](https://github.com/opencod2/opencod2), où le moteur a été rétro-conçu. Son serveur dédié et les parties locales du client tournent sur [OpenCoD2-Plus Server](https://github.com/JotaJazz/OpenCoD2-Plus-Server), le serveur de la même famille, et c'est le client de **CoD2 1.3 Plus**, le nouveau protocole que parle ce serveur.

<table>
  <tr>
    <td><img src="docs/images/carentan.jpg" alt="Carentan : le piano devant le café Jeanne d'Arc"></td>
    <td><img src="docs/images/toujane.jpg" alt="Toujane : le canon antiaérien et la tour de la mosquée"></td>
  </tr>
  <tr>
    <td colspan="2"><img src="docs/images/scoreboard.jpg" alt="Le tableau des scores d'une partie locale avec des bots"></td>
  </tr>
</table>
<p align="center"><sub>Carentan, Toujane et une partie locale avec des bots, dessinés par le client Linux avec les shaders du jeu lui-même.</sub></p>

## Ce qui fonctionne aujourd'hui

- **Le jeu en ligne sur les serveurs publics 1.3** avec le client Windows, avec l'éclairage d'origine : Direct3D 9 et les shaders du jeu lui-même. Les mods d'un serveur se téléchargent en HTTP quand il les propose (`sv_wwwBaseURL`), sous Windows aussi.
- **Héberger une partie depuis le client**, que vos amis peuvent rejoindre, avec des bots si vous le souhaitez (libcod).
- **Un serveur dédié pour la 1.3 et la 1.0**, basé sur [OpenCoD2-Plus Server](https://github.com/JotaJazz/OpenCoD2-Plus-Server) (appelé CoD2rev-Plus jusqu'en novembre 2026) : sous Linux, il passe tout le test de fumée de OpenCoD2-Plus Server.
- **Un client Linux**, et un autre sur Vulkan (DXVK) qui dessine lui aussi avec les shaders du jeu lui-même.
- **CoD2 1.3 Plus (en développement) :** avec un serveur Plus (le `make PLUS=1` d'OpenCoD2-Plus Server), le client parle le nouveau protocole 1.3 Plus, aux snapshots plus petits, et ses propres parties locales l'utilisent aussi ; les serveurs 1.3 ordinaires se jouent comme avant.
- **Clients 64 bits (en développement) :** les clients Linux et Windows se compilent aussi pour x86_64 et chargent les cartes ; ils ne sont pas encore identiques aux clients 32 bits: sous Linux, ils dessinent désormais les effets et éclairent le monde comme les clients 32 bits ; celui de Windows joue sur un vrai Windows.
- **Les améliorations de CoD2x, écrites dans le moteur** : `sensitivity_MG`, options de la boussole, `cl_maxpackets` jusqu'à 125, `com_writeConfig`, `cl_hideServerIp`, 4096 dvars et un rapport quand le jeu se fige (`com_freezeWatch`).
- **Un seul moteur pour toutes les compilations :** le client Windows se compile avec MinGW ou avec le clang de Visual Studio (l'ABI MSVC), et tous les clients et serveurs font tourner le jeu d'OpenCoD2-Plus Server par le même pont, avec les calculs en float sur SSE2 comme ce serveur.
- **Vérifié par rapport aux binaires 1.3 d'origine** : prédiction des mouvements, la visée, effets, sons, recul, menus et de nombreuses corrections ([ce qui a changé](docs/changes.md)).

> [!NOTE]
> **Encore en développement.** Attendez-vous à des bugs et à des éléments manquants, et signalez-les dans les [issues](https://github.com/OpenGamePlus/OpenCoD2-Plus/issues).

> [!IMPORTANT]
> **Aucun contenu du jeu n'est inclus — apportez vos propres données.** Ce dépôt ne contient que du code source : ni exécutables, ni archives, ni cartes, modèles, textures, sons ou scripts. Pour lancer quoi que ce soit, vous devez fournir les fichiers de données d'une copie du jeu que **vous possédez légalement**.

## Comment jouer

Des versions prêtes à l'emploi sont sur la page [Releases](https://github.com/OpenGamePlus/OpenCoD2-Plus/releases) : le client Windows et les serveurs dédiés Windows et Linux. Lancez le client depuis votre dossier de Call of Duty 2, celui qui contient `main/`, ou indiquez-lui ce dossier ; sous Linux, il faut le compiler (voir [Compilation](#compilation)) :

```bat
cod2_win32.exe +set fs_basepath "C:\path\to\CoD2" +connect IP:port
```

```sh
./cod2_linux +set fs_basepath /path/to/CoD2 +connect IP:port
```

Sans `+connect`, le client ouvre le menu principal, d'où vous pouvez aussi lancer votre propre partie. Un serveur dédié pour votre réseau local :

```sh
./cod2_lnxded +set fs_basepath /path/to/CoD2 +set dedicated 1 +map mp_toujane
```

## Versions du jeu

| Compilation | Joue sur |
| --- | --- |
| Celle de CMake par défaut (1.3) | Les serveurs 1.3 (protocole 118), et les serveurs `make PLUS=1` d'OpenCoD2-Plus Server avec le protocole 1.3 Plus |
| `-DCOD2_PLUS_PROTOCOL=OFF` (1.3 standard) | Les serveurs 1.3 ; son propre serveur et ses parties locales acceptent tout joueur 1.3, CoD2x compris, et toutes les autres améliorations restent |
| `-DCOD2_FEATURE_CFLAGS=-DCOD2_PATCH_10` (1.0) | Les serveurs 1.0 (protocole 115) ; cette compilation est moins testée |

- **CoD2 1.3 Plus** est encore en développement : des snapshots plus petits en route vers 40–60 Hz, et une poignée de main qui dit aux autres clients de se mettre à jour. Son protocole est dans [la documentation d'OpenCoD2-Plus Server](https://github.com/JotaJazz/OpenCoD2-Plus-Server/blob/dev/docs/architecture/plus-protocol.md).

## Pour les contributeurs

Toute aide compte : jouer et signaler des bugs, tester sur d'autres systèmes, ou du code. Le travail se fait sur la branche `dev`, qui passe dans `main` quand ses changements sont stables. La documentation technique, en anglais, commence dans [docs/README.md](docs/README.md) ; [AGENTS.md](AGENTS.md) est le point d'entrée pour les agents de programmation IA.

## Compilation

Toutes les cibles sont pilotées par **CMake (≥ 3.16)**, chacune compilée hors des sources dans son propre dossier.

### Linux

Le moteur est un binaire x86 32 bits. Sur un système Debian ou Ubuntu 64 bits, il faut l'architecture et les bibliothèques 32 bits :

```sh
sudo dpkg --add-architecture i386 && sudo apt update
sudo apt install build-essential gcc-multilib g++-multilib cmake \
     libsdl2-dev:i386 libgl1-mesa-dev:i386 libx11-dev:i386 \
     libcurl4-openssl-dev:i386 zlib1g-dev:i386 libstdc++6:i386 \
     meson ninja-build libvulkan1:i386
```

```sh
scripts/build_linux_vk_deps.sh
cmake -S . -B build-native
cmake --build build-native -j
# -> build-native/cod2_linux    (client)
# -> build-native/cod2_lnxded   (dedicated server)
```

Les bibliothèques du client sont nécessaires pour compiler les deux, mais `cod2_lnxded` s'exécute avec seulement libc, libm, libz et libstdc++ en 32 bits.

`cod2_linux` dessine avec les shaders du jeu lui-même sur Vulkan : `scripts/build_linux_vk_deps.sh` compile DXVK native et vkd3d-shader (32 bits, depuis des versions fixées ; `x64` : 64 bits, pour le client `-DCOD2_X64=ON`), et la compilation les copie à côté. Il faut un périphérique Vulkan. `-DCOD2_LINUX_DXVK=OFF` le compile plutôt sur le périphérique GL, sans ce script, avec des shaders de remplacement (pas de soleil, ciel blanc).

### Windows (compilation croisée depuis Linux avec MinGW)

Nécessite les compilateurs MinGW-w64 32 bits (`g++-mingw-w64-i686`) et la zlib statique pour MinGW (`libz-mingw-w64-dev`).

```sh
cmake -S . -B build-win32 -DCMAKE_TOOLCHAIN_FILE=cmake/toolchain-mingw32.cmake
cmake --build build-win32 -j
# -> build-win32/cod2_win32_ded.exe   (dedicated server)
```

Ajoutez `-DCOD2_WIN32_CLIENT=ON` pour le client, qui dessine avec Direct3D 9 et les shaders du jeu (`-DCOD2_WIN32_REAL_D3D9=OFF` : le périphérique GL) (fournissez les bibliothèques statiques de SDL2 dans `src/win32/sdl2/lib/` ; le serveur dédié n'en a pas besoin). Comme le client Linux, il fait tourner ses parties locales sur le serveur, le game et le bgame de OpenCoD2-Plus Server, et trace avec sa collision. Sans Windows, `scripts/portable_wine.sh DIR` installe un Wine 32 bits sans root (Debian ou Ubuntu avec i386 activé) et écrit `DIR/wine.sh` pour le lancer ; `COD2_CONSOLE_STDOUT=1` copie la console sur stdout, et `scripts/listen_test.py --host-binary cod2_win32.exe --host-wine DIR/wine.sh` lui fait héberger une partie que rejoint le client Linux.

<details>
<summary><b>Windows (ABI MSVC, natif)</b></summary>

Le client sur l'ABI MSVC : clang pour `i686-pc-windows-msvc`, lld-link, le runtime MSVC et le SDK Windows, par la même branche CMake que MinGW (avec le pont, OpenCoD2-Plus Server et libcod). Il faut Visual Studio Build Tools 2019 ou plus récent avec le toolset x86 et le composant "C++ Clang tools" (ou tout clang récent avec lld-link : `-DCOD2_CLANG_DIR=<son bin>`), et le paquet de développement VC de SDL (`SDL2-devel-<version>-VC.zip`) dans `third_party/SDL2-<version>/`. Depuis une invite "x86 Native Tools for VS" :

```bat
cmake --preset msvc-client
cmake --build --preset msvc-client
:: -> build/msvc/cod2_win32.exe + third_party/SDL2-<version>/lib/x86/SDL2.dll
```

Copie `SDL2.dll` à côté de l'exécutable. Sous WSL, `python3 scripts/build_check.py msvc-client` le compile sur une copie de l'arborescence sur un disque Windows (`scripts/msvc_build.py`), et `python3 scripts/msvc_run_test.py --exe <exe>` y joue une partie locale.

</details>

<details>
<summary><b>Options CMake</b></summary>

| Option | Valeur par défaut | Description |
| --- | --- | --- |
| `COD2_CXX_ALL` | `ON` | Compile le moteur en C++ sous Linux et MinGW. `OFF` compile en C. |
| `COD2_CXX_DIRS` | `""` | Avec `COD2_CXX_ALL=OFF`, les modules ou fichiers de `src/` encore compilés en C++. |
| `COD2_PLUS_LIBCOD` | `ON` | La libcod de OpenCoD2-Plus Server (`src/libcod`) dans le serveur dédié et dans les parties locales du client, avec ses modules sauf MySQL ; ni dans le client Windows 64 bits ni dans la version web. |
| `COD2_FEATURE_CFLAGS` | `""` | Options de fonctionnalités ; `-DCOD2_PATCH_10` compile la version 1.0. |
| `COD2_PLUS_PROTOCOL` | `ON` | Les compilations 1.3 parlent CoD2 1.3 Plus (le `make PLUS=1` d'OpenCoD2-Plus Server) : leurs serveurs n'acceptent que le client Plus. `OFF` compile la 1.3 standard, avec des serveurs que tout joueur 1.3 peut rejoindre. |
| `COD2_WIN32_CLIENT` | `OFF` | MinGW : le client au lieu du serveur dédié. |
| `COD2_WIN32_REAL_D3D9` | `ON` | Client MinGW : vrai Direct3D 9 et les shaders du jeu (d3dx9 du système) ; `OFF` garde le périphérique GL. |
| `COD2_MSVC_ABI` | `OFF` | Défini par `cmake/toolchain-msvc-clang.cmake` : la branche Windows sur l'ABI MSVC. |
| `COD2_DEBUG` | `OFF` | `-O0` et sans durcissement, pour le débogage. |
| `COD2_X64` | `OFF` | Cible x86_64 : le client Linux (d'abord `scripts/linux_x64_deps.sh`) et le client Windows (`scripts/mingw64_deps.sh`, `cmake/toolchain-mingw64.cmake`) chargent les cartes ; pas encore identiques aux clients 32 bits. |

Il existe aussi une compilation WebAssembly (`emcmake cmake -S . -B build/web`, avec l'Emscripten SDK), décrite en tête de `CMakeLists.txt`.

</details>

## Tests

<details>
<summary><b>Les scripts de test</b></summary>

Les vérifications ont besoin de la compilation et, pour celles qui démarrent le serveur, d'un dossier du jeu avec les `.iwd` d'origine. Elles démarrent le serveur en mode LAN avec un dossier utilisateur temporaire, le dossier du jeu n'est donc que lu.

```bash
python3 scripts/build_check.py all                      # every variant (linux, linux-10, mingw, mingw-client...) into build/check-*/
python3 scripts/check_c_linkage.py build/check-linux    # no unexpected C++ names in the engine
python3 scripts/layout_parity.py                        # types shared with OpenCoD2-Plus Server's VM lay out alike
python3 scripts/check_c_decls.py build/check-linux     # chaque appel du moteur correspond aux types de sa définition
python3 scripts/check_var_sizes.py build/check-linux    # aucune globale n'est utilisée plus grande qu'elle n'est définie
python3 scripts/opencod2_smoke.py /path/to/CoD2 --protocol 118
python3 scripts/two_players_test.py /path/to/CoD2 --protocol 118
python3 scripts/listen_test.py /path/to/CoD2 --protocol 118
python3 scripts/map_reload_test.py /path/to/CoD2 --protocol 118
python3 scripts/rcon_drop_test.py /path/to/CoD2 --protocol 118
python3 scripts/anim_builtins_test.py /path/to/CoD2 --protocol 118
python3 scripts/prediction_test.py /path/to/CoD2 --protocol 118
python3 scripts/fx_test.py /path/to/CoD2 --protocol 118
python3 scripts/hud_align_test.py /path/to/CoD2 --protocol 118
python3 scripts/www_download_test.py /path/to/CoD2
python3 scripts/bots_test.py /path/to/CoD2 --binary build/check-linux/cod2_lnxded
python3 scripts/http_test.py /path/to/CoD2 --binary build/check-linux/cod2_lnxded
python3 scripts/vendor_check.py /path/to/OpenCoD2-Plus-Server   # files copied from OpenCoD2-Plus Server are unchanged
python3 -m unittest discover -s test
```

- `opencod2_smoke.py` lance le `scripts/smoke_test.py` de OpenCoD2-Plus Server, sans modification, et compare ses échecs avec `test/smoke_expected_failures_<protocol>.txt` : les vérifications que ce serveur ne passe pas encore. Il échoue sur un nouvel échec et sur une vérification listée qui passe désormais, de sorte que les listes ne font que raccourcir. `--protocol 115` teste la compilation 1.0. `--protocol 118 --binary build/check-mingw/cod2_win32_ded.exe --wine DIR/wine.sh` le lance contre le serveur dédié Windows sous Wine (`scripts/portable_wine.sh`), avec sa propre liste, `test/smoke_expected_failures_wine.txt` : sous Wine, le serveur n'affiche que dans sa fenêtre et un signal ne l'atteint pas comme tel (un SIGSEGV envoyé avec `kill` est ignoré, SIGTERM le termine aussitôt), donc le rapport de plantage, les vérifications de SIGTERM et celles qui lisent sa sortie n'y sont pas faites (le script vérifie `net_strictPort` dans son journal de console). Les listes Linux sont vides : le serveur dédié passe tout le test de fumée.
- `two_players_test.py` fait rejoindre deux clients en tdm, leur fait envoyer des commandes, déconnecte l'un puis le fait revenir, et kicke l'autre ; le serveur, avec `developer 1` pour qu'une erreur de script arrête la carte, doit répondre après chaque étape.
- `listen_test.py` lance un client qui crée une partie et un second qui la rejoint, et les vérifie après un `map_restart` et un changement de carte ; il faut une clé CD dans `~/.cod2/preferences`.
- `map_reload_test.py` charge des cartes par rcon, en alternant `map_restart` et `map` entre deux cartes, et vérifie chaque chargement ; `rcon_drop_test.py` lève une erreur drop depuis rcon (`error drop`) et vérifie que le serveur reste en marche.
- `anim_builtins_test.py` exécute `getAnimLength`, `animHasNotetrack`, `getMoveDelta` et `getAngleDelta` depuis le script de niveau d'un mod de test.
- `prediction_test.py` compte les erreurs de prédiction d'un vrai client (avec une clé CD) qui marche, s'accroupit, se couche, saute et tire ; `--max-misses` fixe combien il en admet.
- `fx_test.py` fait jouer à un vrai client (avec une clé CD) un sprite, un impact de balle et deux explosions devant lui, et vérifie que chacun change la capture d'écran.
- `hud_align_test.py` donne à un vrai client (avec une clé CD) trois carrés de couleur avec des paires `horzAlign`/`vertAlign` différentes, comme le titre d'une killcam, et vérifie sur une capture que chacun se place là où la 1.3 le met.
- `www_download_test.py` fait rejoindre à un client un serveur dont il n'a pas le mod et le lui fait télécharger depuis un serveur HTTP local ; `--wine DIR/wine.sh --binary build/check-mingw-client/cod2_win32.exe` lance le client Windows, `--disconnect` laisse le serveur lui demander de partir, télécharger et revenir.
- `bots_test.py` et `http_test.py` sont ceux de OpenCoD2-Plus Server, sans modification, pour libcod : les bots de `mods/bots` doivent trouver leurs chemins, enregistrer et relire leur graphe et se battre sur une vraie carte ; `httpFetch` et `webSocket*` doivent fonctionner avec des serveurs locaux HTTP, HTTPS, WS et WSS (ils nécessitent `openssl`). Passez-leur `--binary build/check-linux/cod2_lnxded`.
- `scripts/cxx_errors.py` compte les erreurs C++ d'un module (`--return-type` trouve les fonctions non void qui peuvent se terminer sans return, ce qui est indéfini en C++) ; `scripts/gen_script_bridge.py --module script|server|client_server` régénère le pont vers la machine virtuelle de scripts ou vers le serveur, et `scripts/engine_abi.py --module server` enregistre, avec gdb, l'ABI du moteur par rapport à laquelle le pont vérifie (`test/server_abi.txt`).

</details>

## Structure du dépôt

<details>
<summary><b>Ce qui se trouve où</b></summary>

| Chemin | Contenu |
| --- | --- |
| `src/PC` | Le moteur reconstruit : client (`client_mp`, `cgame_mp`, `ui_mp`), le bgame de cgame (`bgame`), moteur de rendu (`gfx_d3d`), code commun (`qcommon`, `universal`) et animations (`xanim`). Le serveur, le jeu, la machine virtuelle de scripts et la collision sont ceux d'OpenCoD2-Plus Server dans toutes les compilations ; les serveurs dédiés laissent aussi de côté le noyau qu'il remplace (`test/plus_replaces.txt`). |
| `src/Mac` | La couche de plateforme du portage Mac dont provient la reconstruction : OpenGL derrière une interface Direct3D, et entrées. |
| `src/snd_sdl` | Notre propre moteur audio sur SDL2, derrière les appels `AIL_*` de Miles : le son des deux clients, sans `mss32.dll`. |
| `src/script` | La machine virtuelle de scripts de OpenCoD2-Plus Server, copiée sans modification, avec les en-têtes dont elle a besoin dans `src/qcommon`, `src/universal`, `src/game`, `src/bgame`, `src/server`, `src/xanim`, `src/zlib`, `src/misc` et `src/libcod`. |
| `src/server` | Le serveur de OpenCoD2-Plus Server, copié sans modification ; le serveur dédié l'utilise. |
| `src/game`, `src/bgame` | Le game et le bgame de OpenCoD2-Plus Server, copiés sans modification ; le serveur dédié les utilise. |
| `src/universal`, `src/qcommon`, `src/xanim`, `src/unix`, `src/win32` | Le noyau et le code de plateforme de OpenCoD2-Plus Server, copiés sans modification ; le serveur dédié tourne dessus. `test/plus_replaces.txt` liste les sources du moteur qu'ils y remplacent. |
| `src/libcod`, `mods/bots` | La libcod de OpenCoD2-Plus Server et ses bibliothèques (yyjson, SQLite, Mbed TLS ; son Speex n'est pas compilé, celui du moteur est utilisé), et son mod de bots, copiés sans modification ; le serveur dédié et les parties locales du client les utilisent. |
| `src/compat` | Les ponts entre les noms C du moteur et la machine virtuelle C++, le serveur et le noyau de OpenCoD2-Plus Server ; en grande partie générés. |
| `src/headers`, `src/imports` | Types communs, offsets vérifiés par rapport au binaire d'origine, et déclarations des fonctions importées. |
| `src/blobs`, `build/native_gen`, `build/win_gen` | Données extraites du binaire d'origine, encore utilisées par le moteur. |
| `src/unix`, `src/win32`, `src/stubs`, `src/web` | Code de plateforme et stubs. |
| `scripts` | Scripts de compilation et de test, et le client de test de OpenCoD2-Plus Server. |
| `test` | Tests unitaires et les listes que lisent les vérifications. |
| `docs` | La [documentation](docs/README.md) et la bannière. |

</details>

## Transparence

- **Qui maintient ce dépôt :** je suis JotaJazz. J'aime les vieux jeux, et c'est la raison d'être de ce fork : je veux continuer à jouer à CoD2 avec mes amis, et garder le jeu vivant pour la communauté qui y joue encore, avec un projet ouvert.
- **Comment le travail est fait :** je travaille avec [Claude Code](https://claude.com/claude-code), l'assistant de programmation d'Anthropic. Les modifications de ce fork, y compris ce README et ses traductions, sont écrites avec son aide. Les commits réalisés ainsi portent la ligne `Co-Authored-By: Claude` dans leur message, ce qui permet de les identifier dans l'historique avec `git log`.
- **Relation avec l'original :** la reconstruction est l'œuvre des auteurs d'opencod2 (riicchhaarrd) et de Sipex. Ce fork ne récupère plus leurs modifications ; il intègre à la place du code de OpenCoD2-Plus Server, copié sans modification pour que ses commits s'appliquent aussi ici.
- **Ce que ce n'est pas :** ce n'est pas un projet officiel et il n'est affilié ni à Activision, ni à Infinity Ward, ni aux auteurs du dépôt d'origine. Il ne contient aucun fichier du jeu.

## Avis

Ceci est une reconstruction indépendante, au niveau du code source, du moteur de Call of Duty 2. Elle n'est ni affiliée à, ni autorisée, ni parrainée, ni approuvée par Activision Publishing, Inc., Infinity Ward ou l'une quelconque de leurs sociétés affiliées.

« Call of Duty » et « Call of Duty 2 » sont des marques d'Activision Publishing, Inc. Elles ne sont utilisées dans ce dépôt qu'à des fins d'identification et d'interopérabilité, pour décrire ce que le code reconstruit. Aucun droit n'est revendiqué sur ces marques.

Ce projet ne fournit pas de données de jeu protégées par le droit d'auteur et n'aide pas à les obtenir. Pour l'utiliser avec le véritable contenu du jeu, vous devez fournir les fichiers de données d'une copie de Call of Duty 2 que vous possédez légalement.

Le code source du moteur reconstruit est une œuvre dérivée créée à des fins de préservation, d'interopérabilité, de recherche et d'éducation. Il est fourni tel quel, sans garantie d'aucune sorte, expresse ou implicite.

Si vous êtes titulaire de droits et estimez que quelque chose ici ne devrait pas être distribué, veuillez ouvrir une issue ou contacter le mainteneur, et la question sera traitée rapidement.

Les captures d'écran montrent du contenu de Call of Duty 2, propriété d'Activision Publishing, Inc., à des fins d'identification uniquement.

## Licence

OpenCoD2-Plus est distribué sous la GNU Affero General Public License v3.0 ([LICENSE](LICENSE)), la licence de OpenCoD2-Plus Server, dont il contient le code. Les bibliothèques tierces gardent la leur : SQLite (domaine public), Mbed TLS (Apache-2.0, `src/libcod/mbedtls/LICENSE`), yyjson et le code que libcod reprend de zk_libcod (MIT), Speex (BSD), libjpeg (IJG) et SDL2 (zlib) ; les archives de chaque release contiennent leurs avis dans `THIRD_PARTY.txt`.

## Crédits

- [opencod2](https://github.com/opencod2/opencod2) (riicchhaarrd), la reconstruction du moteur
- [Sipex18/opencod2-web](https://github.com/Sipex18/opencod2-web) (Sipex), durcissement et corrections réseau
- [OpenCoD2-Plus Server](https://github.com/JotaJazz/OpenCoD2-Plus-Server) et [voron00/CoD2rev_Server](https://github.com/voron00/CoD2rev_Server), le serveur dédié et la machine virtuelle de scripts
- id Software
- Activision / Infinity Ward
