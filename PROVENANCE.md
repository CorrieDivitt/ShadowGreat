# Provenance

Where every piece of knowledge and every file in this project came from.
Add a line whenever a new fact or source is used.

## Reference material

| Source | What we used | Notes |
|---|---|---|
| [Data Crystal: Shadowgate](https://datacrystal.tcrf.net/wiki/Shadowgate) | Mapper 4 (MMC3), cartridge layout | Matches the ROM header |
| [Data Crystal: Shadowgate RAM map](https://datacrystal.tcrf.net/wiki/Shadowgate/RAM_map) | Cursor, selection, command, room, screen and text buffer addresses | Entries marked unverified until tested |
| Data Crystal: Shadowgate text table | Letter mapping (`7F` space, `80`-`89` digits, `8A` !, `B1`-`CA` A-Z) | |
| [nesdev wiki](https://www.nesdev.org/wiki/) | General NES hardware behaviour | |
| [TASVideos submission 1651S](https://tasvideos.org/1651S) (Randil) | `$AB`/`$AC` cursor; `$F0` text wait state; `$F5` text starting flag; `$04F4`/`$04F7` torch charges; `$0035` event randomness | Unverified until tested; `$F5` conflicts with Data Crystal |
| [TASVideos submission 3185S](https://tasvideos.org/3185S) (Randil, ZenicReverie) | Inventory `$0496`-`$04DA`, item IDs `00`-`67`, `$04DE`, timer-based randomness | Unverified |
| [TASVideos submission 3248S](https://tasvideos.org/3248S) (Randil) | `$04ED` talisman flag; item ID behaviour | Unverified |
| [TCRF: Shadowgate (NES)](https://www.tcrf.net/Shadowgate_(NES)) | Message-debug Game Genie codes (message index + library 0-2); decoded by us to the patch site `$A277` | Unverified |
| [mstan/nesrecomp](https://github.com/mstan/nesrecomp) | Recompiler and runtime (dependency, not copied) | PolyForm Noncommercial 1.0.0 |
| [troyedwardsjr/z2rs](https://github.com/troyedwardsjr/z2rs) | Ideas for this policy, the commit check and this file | No code copied |
| [open-dict-data/ipa-dict](https://github.com/open-dict-data/ipa-dict) | French (`fr_FR.txt`), German (`de.txt`), and Swedish (`sv.txt`) IPA pronunciation dictionaries (downloaded at runtime by `fetch.py`, pinned to commit `972cd67dd5f96bc5660e28070cde26e3928abcd7`) | MIT |
| [MontrealCorpusTools/swedish_mfa](https://huggingface.co/MontrealCorpusTools/swedish_mfa) | Swedish MFA pronunciation dictionary (`swedish_mfa.dict`, downloaded at runtime by `fetch.py`, pinned to commit `fdc6edcd905a0c89075f93e408cdd4b2294adf11`) | CC-BY-4.0 |

## Our own observations (Mesen 2, user's own ROM)

| Date | Finding | How it was checked |
|---|---|---|
| 2026-11-05 | `$AB` cursor X, `$AC` cursor Y | Editing either byte moves the cursor |
| 2026-11-05 | Scene bounds X `$0F`-`$7F`, Y `$20`-`$90`; list positions for verbs, system and inventory | Read from RAM while moving the cursor |
| 2026-11-05 | Message text starts at `$0640` | Decoded a message on screen from the buffer |
| 2026-11-05 | `A1` is a full stop | Seen at the end of a message that ends with one |
| 2026-11-05 | `$EB`/`$EC`, `$58`/`$59` change while text prints (candidate pointers) | Watched in the memory viewer; not yet confirmed |

## Files in this repository

| Path | What it is | Origin |
|---|---|---|
| `game.toml` | nesrecomp settings for this game | Written for this project |
| `shadowgate-map.toml` | Addresses, text table and cursor positions (no game bytes) | Data Crystal plus our own measurements, per entry |
| `.gitignore`, `.gitattributes`, `.githooks/pre-commit` | Repository safety rules | Written for this project |
| `README.md`, `LEGAL.md`, `PROVENANCE.md` | Documentation | Written for this project |
| `packaging/recomp-ui-art/*.tga` | Launcher logo, fallback logo and controller picture, used in the package in place of recomp-ui's `brand_mark.tga`, `brand_nes.tga`, `pad_nes.tga` | Drawn by `tools/make_recomp_ui_art.py` from shapes and the Lato font (OFL-1.1), after the `shadowgreat.png` icon |
| `tools/package_assets.py` | Which pictures a package may hold | Written for this project (1.1.1, after recompsoftware.com reported other projects' art in the 1.1.0 zip) |

## What is deliberately not here

- The ROM: each player supplies their own.
- Generated code and builds: made on the player's PC from their ROM.
- Screenshots, saves and memory dumps: kept locally only.
