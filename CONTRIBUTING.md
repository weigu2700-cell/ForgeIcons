# 维护 Forge Icons

项目使用 Python 3.9 及以上版本的标准库构建。`package.json` 直接维护扩展 ID、名称、版本、主题入口和搜索关键词。构建脚本不会覆盖它，VSIX 清单也从中读取元数据。

## 选择修改入口

| 要改什么 | 从哪里开始 |
| --- | --- |
| 新增文件类型、精确文件名、扩展名或语言 ID | [file_types.py](scripts/file_types.py) |
| Blue / Yellow 的目录别名与业务文件规则 | [folder_types.py](scripts/folder_types.py)、[catalog.py](scripts/catalog.py)、[rules.py](scripts/rules.py) |
| Normal 的文件覆盖、目录造型与名称 | [normal_theme.py](scripts/normal_theme.py)、[normal_folders.py](scripts/normal_folders.py)、[assets/normal](assets/normal) |
| 共用 SVG、透明语言标志与目录轮廓 | [render.py](scripts/render.py)、[flat_icons.py](scripts/flat_icons.py)、[folder_design.py](scripts/folder_design.py) |
| Python 与 Agent 的命名和图形 | [python_backend.py](scripts/python_backend.py)、[agent_and_backend_art.py](scripts/agent_and_backend_art.py) |
| 深浅色编辑器配色 | [generate_focus_theme.py](scripts/generate_focus_theme.py)、[generate_light_theme.py](scripts/generate_light_theme.py) |
| 离线预览、README 图片、品牌图 | [preview.py](scripts/preview.py)、[previewIcon](previewIcon)、[assets/brand](assets/brand) |
| VSIX 内容与许可文件清单 | [package.py](scripts/package.py) |

## 增加一种匹配

以新增文件名为例，先在 `scripts/validation-cases.json` 记录预期图标。Blue 和 Yellow 共用 `files` 与 `folders`，Normal 使用 `normalFiles` 与 `normalFolders`。在对应主题添加规则，再重新构建。

- 给已有图标增加别名时，只需编辑匹配规则。同名规则分配到不同的图标会触发构建错误。测试时同时检查普通文件、复合后缀、精确文件名及直接父目录。
- Normal 以 Material 的文件关联为输入，再应用 Forge 的语言、工具、职责和目录规则。`assets/material-icon-theme/base-icon-theme.json` 是中间数据，部分 ID 在构建时才替换。更新上游时同步维护来源、许可证和最终使用的 SVG。
- 引入图稿前核对使用条件，更新 `assets/sources.json`、`THIRD-PARTY-NOTICES.txt` 和 `ICON-LICENSE-AUDIT.md`。对有浅色变体的文件，检查两种背景下的实际显示。文件夹还需检查展开状态。
- `icons/`、`themes/`、`assets/normal-light/`、`assets/normal-folders/`、`preview.html` 和 `associations.json` 是随源码提交的生成物。先改输入，再生成并检查差异。移除规则后，如果干净构建列出多余文件，先确认引用再删除。

## 构建与验收

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -v
python3 scripts/package.py
```

测试在临时目录构建并与仓库中的生成物比较，核查资源校验值、文件与目录匹配、轮廓比例、配色对比度及 VSIX 内容。测试还会添加无关草稿并重新打包，检查同一环境中两份安装包是否逐字节相同。

本地索引 `assets/python-local-names.json` 会影响公开映射。准备提交前将它移到仓库外，再执行上面三条命令。单独验证个人定制版可运行 `python3 scripts/validate.py` 和 `python3 scripts/check_proportions.py`。

## 统一格式

Ruff 仅用于开发。可使用现有虚拟环境，也可在项目根目录创建独立环境。

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
ruff format scripts tests
ruff check scripts tests
ruff format --check scripts tests
```

Windows PowerShell 使用 `.\.venv\Scripts\Activate.ps1` 激活环境。装有 npm 时也可以运行 `npm run format`、`npm run lint` 和 `npm test`。macOS 上若要修改字形导出工具，可用 `xcrun swift-format format --in-place scripts/export-lettering.swift` 统一格式。
