<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/header-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/header-light.png">
    <img src="assets/brand/header-light.png" alt="Forge Icons · VS Code 文件图标与配色主题" width="100%">
  </picture>
</p>

# Forge Icons for VS Code

Forge Icons 是一套 **VS Code 文件与文件夹图标主题**。在资源管理器里，你可以按图标区分不同语言的源码、项目配置、测试文件和常用目录。只切换图标，就能保留你习惯的编辑器配色。

[![Version](https://img.shields.io/badge/version-1.12.0-6546D9.svg)](package.json)
[![VS Code](https://img.shields.io/badge/VS%20Code-%5E1.80.0-007ACC.svg)](https://code.visualstudio.com/)
[![License](https://img.shields.io/badge/license-see%20notices-565366.svg)](THIRD-PARTY-NOTICES.txt)

[安装与启用](#安装与启用) · [选择图标主题](#选择图标主题) · [编辑器配色](#编辑器配色) · [素材与许可](#素材与许可) · [反馈问题](https://github.com/weigu2700-cell/FrontEnd-icon/issues)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="previewIcon/forge-overview-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="previewIcon/forge-overview-light.png">
  <img src="previewIcon/forge-overview-light.png" alt="Forge Icons · Normal 的 28 个示例，涵盖 Rust、Go、Python、Java、TypeScript、C++、Dart、应用代码、工具配置和项目目录" width="100%">
</picture>

**Normal 主题预览** · 同样是 `.ts` 文件，`auth.service.ts`、`cart.store.ts` 和 `auth.spec.ts` 分别显示闪电、状态环和试管。Rust 源码与 `Cargo.toml`、`Cargo.lock` 共用齿轮 R 标志。

## 安装与启用

要使用本页展示的图标，请从当前源码构建 VSIX。[GitHub Releases](https://github.com/weigu2700-cell/FrontEnd-icon/releases) 也提供历史版本，下载前请核对版本号。

### 构建安装包

需要 Git 和 Python 3.9 或更高版本。构建使用 Python 标准库，无需安装 npm 依赖。

```sh
git clone https://github.com/weigu2700-cell/FrontEnd-icon.git
cd FrontEnd-icon
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/check_proportions.py
python3 scripts/package.py
```

最后一条命令会打印安装包的完整路径。默认输出到仓库的上一级目录。

### 在 VS Code 中启用

1. 按 `⌘⇧P`（macOS）或 `Ctrl+Shift+P`（Windows / Linux）打开命令面板。
2. 运行 **扩展：从 VSIX 安装…**，选择刚生成的 `.vsix` 文件。
3. 再次打开命令面板，运行 **首选项：文件图标主题**，选择 **Forge Icons · Normal**。

<details>
<summary>使用命令行安装</summary>

如果已经配置 `code` 命令，也可以在仓库根目录直接安装。

```sh
code --install-extension ../forge-frontend-erp-icons-1.12.0.vsix
```

仓库名和安装包名沿用早期命名。安装后在文件图标主题列表中搜索 `Forge Icons` 即可。

</details>

## 选择图标主题

三套主题都能识别 Rust、Go、Python、Java、Kotlin、C / C++、JavaScript、TypeScript、Dart 和 ArkTS 等语言。选择时，主要看你希望文件树显示哪些细节。

| 主题 | 适用场景 | `workbench.iconTheme` |
| --- | --- | --- |
| **Normal** | 日常开发和多语言仓库。区分常用工具、配置文件和代码职责，普通文件夹为蓝色。 | `forge-icons-normal` |
| **Blue Folders** | 细分 Python 后端文件和中英文业务目录，普通文件夹为蓝色。 | `forge-icons-blue` |
| **Yellow Folders** | 与 Blue Folders 共用匹配规则，普通文件夹为黄色。 | `forge-icons-yellow` |

**同一个项目，切换主题后有什么变化？** 在 Normal 中，`user_service.py` 显示 Python 双蛇，`user.service.ts` 显示服务图标。切到 Blue 或 Yellow 后，`user_service.py` 也会显示专门的服务图标，`采购`、`库存`、`BOM` 等目录也各有标识。

<details>
<summary>查看文件夹与配置文件的深浅色对照</summary>

Normal 为 296 个目录名称提供 42 种图形，覆盖源码、资源、测试、依赖、数据库迁移等用途。文件夹展开和收起时保留同一标识。

![Normal 文件夹展开和收起时的深浅色示例](previewIcon/forge-folders-1.12.0.png)

![JSON、YAML、TOML、环境变量和 Python 配置文件示例](previewIcon/forge-config-1.11.0.png)

</details>

也可以在 VS Code 的 `settings.json` 中设置图标主题。只需把下面的字段加入现有配置。

```json
{
  "workbench.iconTheme": "forge-icons-normal"
}
```

## 编辑器配色

安装包还提供三套可选配色。在 **首选项：颜色主题** 中切换，当前图标主题会保留。

| 颜色主题 | 外观 |
| --- | --- |
| [Forge One Dark Refined](previewIcon/backend-refined-1.7.1.png) | 深色蓝灰背景，基于 One Dark Pro 调整语法高亮与对比度 |
| [Forge Daylight](previewIcon/forge-daylight-1.8.8.svg) | 浅色背景，使用不同色相区分关键字、函数与字符串 |
| [Forge Daylight · Claude](previewIcon/forge-daylight-claude-1.8.8.svg) | 暖白背景，搭配深色正文和陶土橙强调色 |

## 图标匹配与自定义

扩展通过静态主题文件提供图标和配色。VS Code 根据文件名、扩展名、语言 ID 和直接父目录等信息匹配图标。扩展不会在后台扫描项目，也不读取源码来判断文件用途。

<details>
<summary>为什么有些文件显示通用图标？</summary>

先检查当前选择的图标主题。三个主题使用不同的名称表。例如，Normal 会将 `hooks/useCart.ts` 识别为 Hook，而 `hooks/useCart.spec.ts` 优先显示测试图标。

[VS Code 文件图标匹配规则](https://code.visualstudio.com/api/extension-guides/file-icon-theme)不支持任意文件名通配符。Blue 和 Yellow 通过预先生成的名称与父目录规则覆盖 `user_service.py`、`services/custom_name.py` 等命名。自定义前缀可能只匹配到普通 Python 图标。

如果刚安装过更新，运行 **开发人员：重新加载窗口**，再检查文件图标主题。

</details>

<details>
<summary>扩展 Python 文件名匹配，或修改主题规则</summary>

在仓库根目录运行以下命令，将路径替换为自己的项目目录。

```sh
python3 scripts/sync_python_names.py /path/to/your/backend
```

脚本只枚举文件名。索引 `assets/python-local-names.json` 由 Git 忽略，但构建时仍会写入主题映射。从 [构建安装包](#构建安装包) 中的 `python3 scripts/build.py` 开始重新构建，然后安装新的 VSIX。**分享安装包或提交改动前，请检查本地索引和生成的映射，避免暴露内部项目文件名。**

| 要调整的内容 | 源文件 |
| --- | --- |
| 通用文件类型与目录别名 | [file_types.py](scripts/file_types.py) · [folder_types.py](scripts/folder_types.py) |
| 业务文件名与复合扩展名 | [catalog.py](scripts/catalog.py) · [rules.py](scripts/rules.py) |
| Normal 的语言与配置覆盖 | [normal_theme.py](scripts/normal_theme.py) |
| 语言和工具图形 | [flat_icons.py](scripts/flat_icons.py) |
| Normal 文件夹 | [normal_folders.py](scripts/normal_folders.py) |
| Python 文件职责 | [python_backend.py](scripts/python_backend.py) |

在本地浏览器打开 [preview.html](preview.html) 可以搜索图标并切换深浅背景。GitHub 的文件页只显示 HTML 源码。

</details>

## 项目维护

修改图标或规则后，在仓库根目录执行以下命令。测试会在临时目录中从零构建，检查生成结果、素材校验值、文件匹配和打包完整性。

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -v
```

[维护指南](CONTRIBUTING.md) 介绍源码与生成文件的边界、如何增加图标，以及如何使用 Ruff 统一格式。

## 素材与许可

Forge Icons 是独立的第三方项目。项目中的语言与工具标志用于标识文件类型。商用、打包或再分发前，请查看[第三方声明](THIRD-PARTY-NOTICES.txt)、[素材审查记录](ICON-LICENSE-AUDIT.md)和[免责声明](#免责声明)。

| 内容 | 来源与许可 |
| --- | --- |
| 项目原创代码与原创资源 | [MIT](LICENSE)，限项目有权许可的部分 |
| Normal 的部分文件映射和图标 | [Material Icon Theme](assets/material-icon-theme/SOURCE.json) · [许可](assets/material-icon-theme/LICENSE.txt) |
| 图形与字体 | [Material Design Icons](LICENSE-APACHE-2.0.txt) · [Devicon](LICENSE-devicon.txt) · [Barlow](LICENSE-OFL-Barlow.txt) |
| 深色配色基线 | [One Dark Pro](LICENSE-OneDark-Pro.txt) |
| Rust、Python、Kotlin 等品牌素材 | [来源与校验值](assets/sources.json) · [署名和使用条件](THIRD-PARTY-NOTICES.txt) |

## 免责声明

<details>
<summary>展开完整声明，查看权利边界、使用风险与反馈方式</summary>

以下说明用于阐明项目定位、风险和许可边界，**不是法律意见，不是第三方授权书，也不保证在所有司法辖区均产生相同法律效果**。任何免责均以适用法律允许的范围为限；不能通过本声明排除法律不允许排除的义务或责任。

### 1. 项目身份与非关联

Forge Icons 是独立第三方社区项目。除另有明确、可核实的书面声明外，与 Microsoft、Python Software Foundation、Google、Oracle、JetBrains、Kotlin Foundation、Rust Foundation、Huawei、各前端框架、工具及品牌权利人不存在官方隶属、赞助、合作、认证或认可关系。技术名称、Logo 和相关视觉元素仅用于描述文件类型、兼容场景或记录参考来源，不代表官方产品或官方推荐。

### 2. 版权、商标与素材授权

代码许可、字体许可、图形版权和商标使用政策是不同的权利体系。项目不主张取得第三方名称、Logo、字体或品牌资产的所有权；项目自身许可证也不授予任何第三方商标、专利、品牌或其他知识产权的使用权。

**公开可访问、提供下载、注明来源、个人使用、非营利、重新绘制、改变配色、缩放或适配图标尺寸，均不当然等于已经获得复制、修改、商用或再分发授权。免责声明不能补足缺失的授权。** 已记录来源或已附开源许可证，也不应被理解为维护者已对所有素材、所有国家或所有使用场景完成权利审查。

部分既有品牌适配素材仍有待核实的使用条件，详见 [ICON-LICENSE-AUDIT.md](ICON-LICENSE-AUDIT.md)。仓库公开不构成对这些待确认事项的消除或对所有素材合法性的保证。计划商用、嵌入其他产品、重新打包、发布插件市场、制作宣传品或再分发时，应逐项确认适用条件，必要时取得权利人授权或替换素材。

### 3. 按现状提供，不作担保

在适用法律允许的最大范围内，项目按现状与现有可用性提供，不作任何明示、默示或法定担保，包括但不限于适销性、特定用途适用性、权属、不侵权、准确性、完整性、兼容性、安全性、可靠性、持续可用性、无错误或不中断。维护者不保证始终适配新版本 IDE、语言服务、框架、操作系统或显示环境，也不承诺固定更新、响应或支持时限。

### 4. 使用、配置与业务判断风险

使用者应自行判断是否适合其设备、项目和用途，在安装、合并设置、运行开发脚本、更新或回退前保存必要备份。文件和目录图标依据名称规则匹配，可能存在误匹配、漏匹配、优先级差异或过时配置；图标、颜色和预览均不能替代源码审查、真实文件类型验证、安全检查或业务判断。预览只是示意，实际显示可能受缩放、字体、语言服务和其他设置影响。

### 5. 显示舒适度与无障碍边界

配色、字号、亮度、对比度与长时间使用感受具有个体及环境差异。项目不是医疗产品，不提供改善视力、预防疲劳或其他健康结果的承诺；数值对比度检查也不等于整套界面已获得无障碍认证。使用者应根据个人需要调整外观，并可随时恢复原主题。

### 6. 责任限制

在适用法律允许的最大范围内，作者、维护者及贡献者不对因使用、无法使用、安装、更新、配置、修改、分发或依赖本项目而产生的索赔、直接或间接损失、附带、特殊、后果性或惩罚性损害承担责任，包括但不限于数据或配置丢失、业务中断、利润或机会损失、替代成本、兼容性问题及第三方权利争议，无论基于合同、侵权或其他责任理论，亦无论是否已获知此类损害的可能性。**本条不排除适用法律不允许排除或限制的责任**；具体边界以适用法律和有效许可条款为准。

### 7. 外部链接与第三方变化

外部网站、下载入口、政策、许可证和商标规则由相应第三方控制，可能变化、失效或存在不同版本。提供链接不代表对其内容、持续可用性或全部使用条件作出保证。项目说明不覆盖用户设备中的其他扩展、语言服务、网站或软件。

### 8. 许可优先与权利反馈

本声明不改变项目和第三方资源原有的许可证，不撤回已有许可证有效授予的权利，也不替代许可证要求的署名、版权、NOTICE 或其他义务。若本声明与具有约束力的适用许可证或强制性法律规则不一致，依相应有效条款和法律规则处理，而不是理解为本声明可凌驾于其上。

如果您认为某项素材涉及您的合法权益，请通过 [GitHub Issues](https://github.com/weigu2700-cell/FrontEnd-icon/issues)提供具体文件路径、权利依据及问题说明。请不要在公开 Issue 中披露密钥或其他敏感信息。维护者将在核实后根据实际情况更正说明、补充许可、替换或移除相关内容；受理反馈本身不构成对争议事实或法律责任的预先承认。

</details>
