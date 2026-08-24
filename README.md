<p align="center">
  <img src="source/icon_big.png" alt="TempGBA4PSP-mod-cn" width="720">
</p>

<h1 align="center">TempGBA4PSP-mod-cn</h1>

<p align="center">
  <strong>Unofficial Chinese enhanced fork of TempGBA4PSP-mod</strong><br>
  面向 PSP 实机的 TempGBA 中文增强版
</p>

<p align="center">
  <a href="../../releases">Releases</a> ·
  <a href="BUILDING.md">构建说明</a> ·
  <a href="CHANGELOG.md">更新记录</a> ·
  <a href="docs/UPSTREAM.md">上游与署名</a>
</p>

---

## 项目定位

`TempGBA4PSP-mod-cn` 是一个由个人维护的非官方中文增强 fork，基于：

- [`andymcca/TempGBA4PSP-mod`](https://github.com/andymcca/TempGBA4PSP-mod) `20260807`；
- [`lakent/TempGBA4PSP-cc`](https://github.com/lakent/TempGBA4PSP-cc) 的中文编码、中文文件名与字体处理思路；
- TempGBA4PSP-cc 修复后的 65536 项 RGB5551 颜色修正 LUT。

本项目不隶属于原作者，也不代表原作者提供支持。目标是在保留 `20260807` 模拟核心、双 renderer、性能与兼容性改进的基础上，提供适合中文 PSP 用户的菜单、文件名和可选 GBA 色彩修正。

## 中文增强功能

- 简体中文、繁体中文菜单；日文、英文和意大利文继续可用。
- 中文 ROM 文件名和中文目录名显示、打开支持。
- 菜单字符串在构建时由 UTF-8 转换为运行时 GBK，源码仍保持 UTF-8，方便维护。
- 统一使用内置 GBK 字库绘制菜单与按键图标。
- 随程序加载 `cp_fix_gbk.prx`，为真实 PSP 自制系统提供 CP936 文件名支持。
- 保留新版 Box Art、Carousel、最近游戏、主题、双视频 renderer 和单游戏启动器等功能。

## GBA 色彩修正

图形选项中提供 `GBA 色彩修正` 开关，默认关闭，并可保存到全局配置或单游戏配置。

| 状态 | 效果 |
|---|---|
| OFF | 保持模拟器原始、较鲜艳的 PSP 显示效果；完全走 `20260807` 原始呈现路径。 |
| ON | 使用 65536 项 RGB5551 LUT 调整 gamma 与色彩混合，降低饱和度，更接近真实 GBA 液晶屏观感。 |

最终版已修复早期测试版的白屏问题：只有 ON 才会生成并切换修正纹理；OFF 不查 LUT、不访问第二纹理，也不额外修改 GU texture 状态。

实现与排查记录见：

- [中文支持移植报告](docs/CHINESE-PORT.md)
- [颜色修正移植报告](docs/COLOR-CORRECTION-PORT.md)

## 实机验证

当前版本已在 PSP 实机完成以下验证：

- PSP 启动、菜单和 ROM 浏览正常；
- 简体中文菜单、中文 ROM 文件名和中文目录正常；
- GBA ROM 启动与运行正常；
- 色彩修正 OFF 时画面和游戏运行正常；
- 色彩修正 ON 时 LUT 效果正确，游戏运行稳定；
- 最终验证 EBOOT SHA-256：

```text
5ef7a07e77e3781b264a40a076b907237c769e76db0c4f6c5b5ef8d27bd8dd53
```

## 安装

1. 从 [Releases](../../releases) 下载 PSP 安装包。
2. 备份原模拟器目录、存档和配置。
3. 将 `tempgba4psp-mod` 整个目录复制到 `PSP/GAME/`。
4. 自行放入合法导出的 `gba_bios.bin`。
5. 将自己的 ROM 放入 `roms/`，或在 `dir.ini` 中设置 ROM 路径。

从早期颜色修正测试版升级时，建议删除其 `tempgba.cfg` 和 `cfg/*.cfg` 后重新设置。正常升级时可保留 `save/`、`state/`、`cheats/` 和 BIOS。

> 本仓库和 Release 均不提供 GBA BIOS、ROM 或商业游戏资源。

## 构建

推荐使用官方 PSPDEV 工具链或 `pspdev/pspdev` Docker 镜像：

```sh
cd source
python3 tools/verify_i18n.py
python3 tools/verify_color_correction.py
make -j2
```

完整环境、Docker 和产物说明见 [BUILDING.md](BUILDING.md)。

## 仓库结构

```text
TempGBA4PSP-mod-cn/
├── .github/                 # CI 与问题模板
├── docs/                    # 上游、移植与技术说明
├── documents/               # TempGBA 传统格式说明
├── source/                  # PSP 模拟器源码、资源和构建系统
│   ├── prx/                 # exception 与 CP936 文件名插件
│   ├── single-game_launcher/
│   ├── src/
│   └── tools/               # 静态验证脚本
├── BUILDING.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 上游与许可证

模拟器源代码沿用上游 GPL-2.0-or-later 条款，详见 [LICENSE](LICENSE) 和 [`source/copyright`](source/copyright)。各阶段作者、项目谱系和移植来源见 [docs/UPSTREAM.md](docs/UPSTREAM.md)。

部分图标、单游戏启动器工具、FFmpeg 和 yt-dlp 等资源使用各自许可证；详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)、[`source/copyright`](source/copyright) 和 `source/single-game_launcher/tool/LICENSES/`。这些资源不因本仓库的代码许可证而改变原有授权条件。

Nintendo、Game Boy Advance、PlayStation 和 PSP 是其各自权利人的商标。本项目仅用于自制软件与合法备份研究。

---

## English summary

TempGBA4PSP-mod-cn is an unofficial, independently maintained Chinese enhanced fork of TempGBA4PSP-mod `20260807`. It adds GBK-based Chinese UI and filename support plus optional, per-game GBA LCD color correction using the fixed 65536-entry RGB5551 LUT from TempGBA4PSP-cc. BIOS and ROM files are not included. See [BUILDING.md](BUILDING.md) for build instructions and [docs/UPSTREAM.md](docs/UPSTREAM.md) for attribution.
