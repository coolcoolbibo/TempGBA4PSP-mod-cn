# TempGBA4PSP-mod 20260807 中文支持移植报告

## 基线

- 新版基线：[andymcca/TempGBA4PSP-mod `20260807`](https://github.com/andymcca/TempGBA4PSP-mod/releases/tag/20260807)，发布提交 `09e6563`。
- 中文参考：[lakent/TempGBA4PSP-cc](https://github.com/lakent/TempGBA4PSP-cc) `master`（Gitee 项目的 GitHub 镜像）。
- 本次只移植中文编码、字库渲染和中文文件名支持；没有移植 cc 的颜色修正和“从 ROM 读取存档类型”开关，以免覆盖新版渲染器、存档和配置结构。

## 源码比较结论

| 环节 | TempGBA4PSP-cc | 20260807 原版 | 结论 |
|---|---|---|---|
| 菜单资源 | 4 种语言、每种 178 条，源码文件本身为 GBK | 5 种语言、每种 289 条，源码为 UTF-8 | 新版翻译更完整，但编译时没有转成绘字器所需的 GBK |
| 中文字库 | `gbkfont.c` | `gbkfont.c` | 两份文件 SHA-256 完全相同：`4ce26153883dde00751909bfe6292ffea367f93b1c7ded2658e347c663c5629a` |
| 中文绘字器 | `ch_print.c` | `ch_print.c` | 核心代码相同，都按 GBK 双字节索引字库 |
| 日文绘字器 | 已从构建中删除，日文也统一走 GBK | 另带 Shift-JIS `mh_print`/`shinonomefont` | 新版同时保留两套代码页，但 UTF-8 资源与两套绘字器都不匹配 |
| 中文文件名 | `cp_fix_gbk.prx` 把固件 CP932 请求重定向到 CP936，并由 `main.c` 加载 | 没有插件，也没有加载逻辑 | 这是 cc 能列出并打开中文 ROM 名的关键，不是 `sceIoDread()` 本身的源码差异 |

## 已实施的移植

1. 保留所有 `message_*.h` 为便于维护的 UTF-8，在 PSP 编译参数中增加 `-finput-charset=UTF-8 -fexec-charset=GBK`；编译器只把字符串常量转成运行时 GBK。
2. 所有菜单语言统一使用 `ch_print` 和内置 GBK 字库；`mh_print`/`shinonomefont` 源文件保留作上游参考，但不再参与构建。
3. 为旧的通用 `FONT_*` 名称增加 GBK 图标别名，避免新版 UI、状态栏、手柄设置和图标测试仍混入 Shift-JIS 图标字节。
4. 移植 `cp_fix_gbk` 插件，在获取模拟器目录后、读取配置和最近游戏之前加载。
5. 顶层构建会自动编译并复制 `cp_fix_gbk.prx`，不再要求手工进入插件目录构建。
6. 修复插件的代码页缓存：成功设置后更新 `last_cp`，避免每次收到相同请求都重复调用固件函数。
7. 实际交叉编译时还发现并修复了 20260807 简中、繁中资源中各一个错误的反斜杠转义；原字符串会直接令启用 GBK 转码后的 GCC 构建失败。

主要改动文件：

- `source/Makefile`
- `source/src/common.h`
- `source/src/ch_print.h`
- `source/src/psp_video.c`
- `source/src/main.c`
- `source/src/text/message_chs.h`
- `source/src/text/message_cht.h`
- `source/prx/cp_fix_gbk/*`
- `source/tools/verify_i18n.py`

## 已完成验证

- 主机侧验证：5 个语言文件均为 289 条，全部能严格、无损地从 UTF-8 往返 GBK；非法 C 转义、字库大小和插件接线均已检查。
- 使用 PSPDEV GCC 15.2.0 完整交叉编译成功，已生成 `EBOOT.PBP`、`TempGBA.prx`、`exception.prx` 和 `cp_fix_gbk.prx`。
- 在未加密的 `TempGBA.elf` 中确认“主菜单”“ファイルブラウザ”“繁體中文”只以 GBK 字节存在，未残留 UTF-8 字节。
- 构建中的其余警告来自 20260807 上游代码（旧式 zlib 定义、已有的格式/未使用项和 LTO 类型提示），本次中文移植没有新增编译错误。

主机侧复查命令：

```sh
cd source
tools/verify_i18n.py
make
```

## PSP 实机测试清单

1. 备份原安装、存档和 `tempgba.cfg`。
2. 把发布包中的整个 `tempgba4psp-mod` 目录复制到 `PSP/GAME/`；若覆盖旧安装，至少替换 `EBOOT.PBP` 并新增 `cp_fix_gbk.prx`。
3. 自行放入合法导出的 `gba_bios.bin`。本项目和发布包不提供 BIOS 或 ROM。
4. 放入以下测试文件：
   - `roms/宝可梦 火红.gba`
   - `roms/塞尔达传说 缩小帽.gba`
   - 一个中文目录中的 ROM
   - 一个英文名 ROM 和一个 ZIP ROM
5. 依次验证：文件列表显示、进入中文目录、ROM 打开、即时存档、原生 `.sav` 写入、最近游戏、封面缓存。
6. 切换简中、繁中、日文、英文和意大利文，检查菜单、帮助文字和按键图标。

## 已知边界

- 中文文件名插件依赖真实 PSP 自制系统提供的 kernel/SystemControl 接口；在 PPSSPP 或不支持内核插件的环境中会静默失败，模拟器仍可运行，但不保证中文文件名。
- GBK 字库只覆盖 GBK 字符集；emoji、扩展生僻字和其他 GBK 外 Unicode 文件名无法正确显示。
- 当前验证已覆盖静态检查和完整交叉编译；文件名代码页钩子的最终行为仍必须在 PSP 真机上验证。
- 插件沿用 cc 的做法，在本次模拟器运行期间把固件的 CP932 设置请求改成 CP936。若某个特殊 CFW 与该钩子不兼容，删除 `cp_fix_gbk.prx` 即可回退到“菜单中文可用、中文文件名不保证”的状态。
