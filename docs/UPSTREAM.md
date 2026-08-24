# 上游、项目谱系与移植来源

## 基线

本仓库首个版本以以下源码为基线：

- 项目：[`andymcca/TempGBA4PSP-mod`](https://github.com/andymcca/TempGBA4PSP-mod)
- 发布：[`20260807`](https://github.com/andymcca/TempGBA4PSP-mod/releases/tag/20260807)
- 基线提交：`09e6563`

新仓库由该版本的完整源码快照建立，并作为独立维护的非官方 fork 发布，不向原作者仓库直接推送修改。

## 中文支持参考

- 项目：[`lakent/TempGBA4PSP-cc`](https://github.com/lakent/TempGBA4PSP-cc)
- 参考内容：GBK 菜单字符串、中文绘字、CP936 文件名插件和统一字库策略。

本项目没有直接用旧 cc 源码替换新版 UI，而是把编码和文件名方案适配到 `20260807` 的五语言消息、双 renderer 和新版配置结构。

## 颜色修正参考

- 初始颜色修正提交：[`5b2a516`](https://github.com/lakent/TempGBA4PSP-cc/commit/5b2a516700281a3753bed15f26c04dab09b0aa39)
- 65536 LUT 与单游戏配置修复：[`34e8a7b`](https://github.com/lakent/TempGBA4PSP-cc/commit/34e8a7bab036d65034986964f774be16dce7bebf)

必须使用第二个提交修复后的 65536 项 LUT；第一版 32768 项 LUT 不能安全处理 RGB5551 的完整 16 位索引。

## 本 fork 的主要适配

- UTF-8 源文件在构建时转为运行时 GBK；
- 五种语言统一走 GBK 绘字器；
- `cp_fix_gbk.prx` 加入顶层构建和启动加载；
- 颜色修正放在 Old/New Renderer 共用的 PSP 呈现层；
- OFF 保持官方呈现路径，ON 才使用修正纹理；
- 新旧全局配置和单游戏配置均可兼容读取。

更详细的源码差异见 [CHINESE-PORT.md](CHINESE-PORT.md) 与 [COLOR-CORRECTION-PORT.md](COLOR-CORRECTION-PORT.md)。
