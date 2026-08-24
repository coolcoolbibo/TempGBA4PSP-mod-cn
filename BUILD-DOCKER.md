# 使用 Docker 构建 PSP 版本

推荐使用 **Docker Desktop** 和官方 **PSPDEV** 工具链镜像，无需在 Windows 本机安装 Allegrex 编译器。

## Image

```text
pspdev/pspdev:latest
```

Pull once if needed: `docker pull pspdev/pspdev:latest`

## Where to build

The `Makefile` and `SDK/` layout live under **`source/`**. Run `make` with the container working directory set to that folder.

## PowerShell (from repo root)

把示例路径替换为仓库中 `source` 目录的绝对路径。

```powershell
docker run --rm `
  -v "C:/path/to/TempGBA4PSP-mod-cn/source:/build" `
  -w /build `
  pspdev/pspdev:latest `
  make
```

## 在 source 目录执行

From `source/`:

```powershell
docker run --rm -v "${PWD}:/build" -w /build pspdev/pspdev:latest make
```

`$PWD` 必须指向仓库的 `source` 目录。

## Output

`EBOOT.PBP`、`TempGBA.prx`、`exception.prx` 和 `cp_fix_gbk.prx` 会写入宿主机的 `source/`。

## Notes

- 构建前建议先运行 `python3 tools/verify_i18n.py` 和 `python3 tools/verify_color_correction.py`。
- 如果 OneDrive 下的挂载失败，请把仓库移到非同步目录，或在 Docker Desktop 中允许该路径共享。
- For interactive shells: `docker run -it --rm -v "...:/build" -w /build pspdev/pspdev:latest bash`
