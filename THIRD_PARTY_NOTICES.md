# Third-party notices

本文件用于汇总主要来源，不能替代各文件自带的版权与许可证声明。

## Emulator source code

- gpSP — Exophase；
- gpSP Kai / TempGBA lineage — takka、Nebuleon、Normmatt、BassAceGold 及后续贡献者；
- TempGBA4PSP-mod — phoe-nix、andymcca 及贡献者；
- libretro/gpsp — 被上游和颜色修正实现引用的兼容性与色彩算法来源；
- TempGBA4PSP-cc — lakent，中文支持与 65536 项颜色修正 LUT 的直接参考来源。

模拟器代码按 GPL-2.0-or-later 分发。详见 [LICENSE](LICENSE)、[`source/copyright`](source/copyright) 和各源码文件头。

## Artwork and icons

`source/copyright` 记录了上游图标的单独授权条件，包括 CC BY-NC-ND 3.0、CC BY-SA 3.0 和公共领域素材。它们不自动适用 GPL。

## Single-game launcher tool

`source/single-game_launcher/tool/` 包含上游提供的独立工具和资源：

- FFmpeg；
- yt-dlp；
- Python 组件和其他依赖。

请查阅该目录中的 `LICENSE`、`LICENSES/` 和 README。大型可执行文件按上游 `20260807` 布局保留，以免破坏现有单游戏构建工具；其版权与许可证仍归原项目所有。

## Trademarks and game content

Nintendo、Game Boy Advance、Sony、PlayStation 和 PSP 是其各自权利人的商标。本项目不包含也不授权传播 BIOS、ROM 或商业游戏内容。
