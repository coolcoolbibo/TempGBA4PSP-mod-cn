# Contributing

感谢你帮助改进 TempGBA4PSP-mod-cn。

## 提交前

1. 从最新 `main` 创建主题分支。
2. 不要提交 BIOS、ROM、存档、个人配置或来源不明的素材。
3. 尽量把中文体验改动与模拟核心改动分开提交。
4. 不要无理由改变上游兼容性、dynarec 或 renderer 行为。
5. 修改菜单消息时必须同步五种语言的消息数量。

## 本地验证

```sh
cd source
python3 tools/verify_i18n.py
python3 tools/verify_color_correction.py
make -j2
```

涉及显示、文件名、存档或内核插件的修改，应尽可能在真实 PSP 上验证。PPSSPP 结果只能作为辅助，不能替代真机测试。

## Bug 报告

请提供：

- PSP 型号和 CFW；
- 本项目版本或 commit；
- Old/New Renderer、缩放模式和颜色修正状态；
- 能否在未修改配置的全新目录复现；
- 精确复现步骤；
- 不含 ROM、BIOS 和个人隐私的日志或截图。

不要上传商业 ROM、BIOS、存档中的个人数据或受版权保护内容。

## Pull Request

- 一个 PR 聚焦一个问题；
- 说明修改原因、风险和验证方法；
- 核心模拟改动应注明来源或技术依据；
- 移植其他 GPL 项目代码时保留原作者和许可证信息。
