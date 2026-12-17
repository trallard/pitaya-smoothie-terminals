# Changelog

All notable changes to the Pitaya Smoothie terminal themes are listed here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project uses [Semantic Versioning](https://semver.org/):

- **Major**: a theme or file is renamed or removed, so existing installs or links break.
- **Minor**: a new terminal or variant is added.
- **Patch**: colours are fixed or tuned.

Each release notes the Pitaya Smoothie palette version it was built from.

## [Unreleased]

## [2.0.0] - Unreleased

Built from the Pitaya Smoothie 3.0.0 palette.

### Added

- Five variants for every terminal: Pitaya smoothie, Pitaya sorbet (soft dark),
  Pitaya milkshake (light), Pitaya neon (high contrast) and Pitaya neon spring
  (high contrast with green accents).
- Themes for Windows Terminal, Ghostty, Alacritty and Warp, alongside iTerm2.
- A build script that generates every theme from the main theme's palette,
  and a pinned copy of that palette in `palette/`.
- Versioned GitHub releases with a zip per terminal, an all-in-one zip, each
  theme file on its own and `SHA256SUMS`.

### Changed

- **Breaking:** the repository is now `pitaya-smoothie-terminals` (it was
  `pitaya-smoothie-iterm`).
- **Breaking:** iTerm2 themes moved from the repository root to `iterm2/`.
- All colours updated to the Pitaya Smoothie 3.0 palette.

## [1.0.0] - 2020-01-06

- First release: the Pitaya Smoothie iTerm2 theme.

[Unreleased]: https://github.com/trallard/pitaya-smoothie-terminals/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/trallard/pitaya-smoothie-terminals/compare/1.0.0...v2.0.0
[1.0.0]: https://github.com/trallard/pitaya-smoothie-terminals/releases/tag/1.0.0
