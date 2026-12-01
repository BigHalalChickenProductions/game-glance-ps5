# Shattered Home

A PS5-style Home and game page for Steam Deck Game Mode, installed through Decky Loader. Built on [Game Glance](https://github.com/michpalm/game-glance) (MIT, by Michael Palma).

## Features
- PS5-style Home: big art, game logo, description, stats and HowLongToBeat time.
- Open, back and launch animations.
- Game sheet under each game page: trailers and screenshots, your stuff, community content, game info, and length & compatibility (HowLongToBeat, ProtonDB, Deck Verified).

## Installing for the first time
In Decky: **Settings → Developer → Install Plugin from URL**:

```
https://github.com/BigHalalChickenProductions/shattered-home/releases/latest/download/shattered-home.zip
```

(or download `shattered-home.zip` from Releases and use **Install Plugin from ZIP File**).

## Updating from the Deck
Quick Access menu → Shattered Home → Updates. When a newer release exists it offers it; Decky asks you to confirm, installs it and reloads.

Coming from Game Glance: update Game Glance as usual, then use its Updates again to switch to Shattered Home. Settings and cached data come along, and Game Glance is removed.

## Publishing a new version
1. Change the files you need (usually `dist/index.js`).
2. Raise `version` in `package.json`.
3. Push to `main`. The `release` workflow builds `shattered-home.zip` and publishes release `v<version>` about a minute later. If that version already has a release, its zip is refreshed.

The updater only offers versions higher than the installed one, so always raise the number.

## Notes
- The repository must stay public so the Deck can read releases.
- Original license and third-party notices are kept in `LICENSE` and `THIRD_PARTY_LICENSES.md`.
