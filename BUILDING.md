# 构建 TempGBA4PSP-mod-cn

## 环境要求

- PSPDEV 工具链与 PSPSDK；
- 支持 Allegrex/PSP 的 GCC、binutils 和 `pack-pbp`；
- Python 3，用于源码与 LUT 静态检查；
- GNU Make。

本项目的最终验证版本使用 PSPDEV GCC 15.2.0 构建。不同版本的链接器或 PBP 工具可能生成二进制内容不同但功能等价的 EBOOT。

## 构建前检查

```sh
cd source
python3 tools/verify_i18n.py
python3 tools/verify_color_correction.py
```

检查内容包括：

- 五种语言消息数量和 UTF-8 → GBK 无损转换；
- GBK 字库与 `cp_fix_gbk` 构建接线；
- 65536 项 RGB5551 LUT；
- 全部 LUT 项的 bit 15 保持；
- 颜色修正菜单与旧配置兼容逻辑。

## 使用本地 PSPDEV

```sh
export PSPDEV=/path/to/pspdev
export PATH="$PSPDEV/bin:$PATH"

cd source
make -j2
```

主要产物：

- `source/EBOOT.PBP`
- `source/TempGBA.prx`
- `source/exception.prx`
- `source/cp_fix_gbk.prx`

清理：

```sh
cd source
make clean
make -C prx/exceptionHandler/prx clean
make -C prx/cp_fix_gbk clean
```

## 使用 Docker

使用官方 PSPDEV 镜像：

```sh
docker run --rm \
  -v "$PWD/source:/build" \
  -w /build \
  pspdev/pspdev:latest \
  make -j2
```

Windows PowerShell 示例和 Docker Desktop 注意事项见 [BUILD-DOCKER.md](BUILD-DOCKER.md)。

## 安装目录打包

发布包应至少包含：

```text
tempgba4psp-mod/
├── EBOOT.PBP
├── exception.prx
├── cp_fix_gbk.prx
├── dir.ini
├── game_config.txt
├── cfg/
├── cheats/
├── folder_boxart/
├── roms/
├── save/
├── snapshot/
└── state/
```

不得把 `gba_bios.bin`、ROM、用户存档或个人配置放入公开构建和 Release。

## 已验证二进制

首个正式发布候选的 EBOOT SHA-256：

```text
5ef7a07e77e3781b264a40a076b907237c769e76db0c4f6c5b5ef8d27bd8dd53
```
