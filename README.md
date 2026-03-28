# Bundles Intelliverse X

Monorepo packaging **QuizVerse** media for **Godot** and other engines. Content lives under `addons/` so you can copy a single folder into your project without name clashes.

| Addon | Contents |
| --- | --- |
| `addons/quizverse-assets` | Sprites, characters, UI-oriented assets, JSON specs, localization metadata |
| `addons/quizverse-audio-assets` | Music (OGG), SFX (OGG/WAV), stingers, notifications, timers, ASMR |

## License

**CC BY 4.0** — see `LICENSE` at the repository root (full legal text). Attribute **IntelliVerseX** where the license requires it.

Each addon folder also contains `LICENSE.txt` with a short reference.

## Using in Godot

1. Copy `addons/quizverse-assets` and/or `addons/quizverse-audio-assets` into your Godot project’s `addons/` directory (or merge paths you need).
2. Sprites: import PNGs; use `SpriteFrames` / `AtlasTexture` as needed; JSON files describe layouts where present.
3. Audio: use `AudioStreamPlayer` with `AudioStreamOggVorbis` (OGG) or `AudioStreamWAV` (WAV).

## Godot Asset Library

See `GODOT_ASSET_LIBRARY.md` for repository URL, download commit hash, and verification notes when you submit to the official Asset Library.
