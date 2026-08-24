# v20260807-cn.1

`TempGBA4PSP-mod-cn` 首个正式发布，基于 TempGBA4PSP-mod `20260807`。

## 主要内容

- 中文菜单、中文 ROM 文件名和中文目录支持；
- 保留日文、英文、繁体中文、简体中文和意大利文；
- 可开关、可按游戏保存的 GBA LCD 色彩修正；
- 65536 项 RGB5551 LUT，正确保留 bit 15；
- 修复早期颜色版 OFF 状态进入游戏白屏；
- 保留新版双 renderer、主题、Box Art、Carousel、最近游戏和单游戏启动器。

## 实机验证

- PSP 启动、菜单、中文文件名与 ROM 浏览正常；
- GBA ROM 启动和运行正常；
- 色彩修正 OFF/ON 均稳定；
- ON 时饱和度降低，色彩更接近 GBA 实机。

## 安装

1. 备份原模拟器和存档。
2. 解压后把 `tempgba4psp-mod` 复制到 `PSP/GAME/`。
3. 自行放入合法导出的 `gba_bios.bin`。
4. 不要从早期问题版复制 `tempgba.cfg` 或 `cfg/*.cfg`。

本 Release 不包含 BIOS 或 ROM。

## 校验

```text
EBOOT.PBP SHA-256
5ef7a07e77e3781b264a40a076b907237c769e76db0c4f6c5b5ef8d27bd8dd53

TempGBA4PSP-mod-cn-v20260807-cn.1.zip SHA-256
982ac41f12595c9f438253a33307268c0f98244d5339b305b4e5500e6fda174d
```

## 许可证与署名

代码按 GPL-2.0-or-later 分发；部分上游图标和工具资源适用各自许可证。详情见 `LICENSE`、`THIRD_PARTY_NOTICES.md` 与 `docs/UPSTREAM.md`。
