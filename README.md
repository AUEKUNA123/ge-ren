# ge-ren · Ge Ren Toolbox

一个结构完整、能直接加载运行的 Blender 插件骨架。同时兼容 **Blender 4.2+ 的 Extension 格式** 和 **3.6–4.1 的传统 add-on 安装方式**，后续加功能只需要往固定位置填代码。

## 目录结构

```
ge-ren/
├── README.md
├── LICENSE
├── .gitignore
└── ge_ren_toolbox/              # 插件包本体（Python 包名必须是合法标识符）
    ├── blender_manifest.toml    # Blender 4.2+ Extension 清单
    ├── __init__.py              # 入口：bl_info + 注册/反注册
    ├── properties.py            # Scene / Object 自定义属性
    ├── preferences.py           # Add-on 偏好设置
    ├── operators.py             # Operator 实现
    ├── ui.py                    # 3D 视图侧栏面板
    └── utils.py                 # 纯函数工具（可脱离 Blender 单测）
```

包放在子目录 `ge_ren_toolbox/` 而不是仓库根目录，是因为 Python 包名不能带连字符——仓库叫 `ge-ren`，直接放进 `scripts/addons/` 会导入失败。

## 安装

**Blender 4.2+（Extension 方式，推荐）**

1. 进入 `ge_ren_toolbox` 目录，把整个文件夹压成 zip（zip 根目录里要直接是 `blender_manifest.toml` 和 `__init__.py`）。
2. Blender → `Edit > Preferences > Get Extensions > Install from Disk`，选那个 zip。
3. 启用后在 3D 视图按 `N`，侧栏会出现 **Ge Ren** 标签页。

**Blender 3.6–4.1（传统方式）**

1. 把 `ge_ren_toolbox` 整个文件夹复制到 `%APPDATA%\Blender Foundation\Blender\<版本>\scripts\addons\`（macOS 为 `~/Library/Application Support/Blender/<版本>/scripts/addons/`）。
2. `Edit > Preferences > Add-ons` 搜索 “Ge Ren”，勾选启用。

## 当前功能（骨架自带的示例）

| 功能 | 位置 | 说明 |
| --- | --- | --- |
| Apply Offset | 侧栏 Ge Ren 面板 | 按面板里的偏移量移动所有选中物体，一次 `UNDO` 可撤销 |
| Suffix Rename | 侧栏 Ge Ren 面板 | 给选中物体批量加后缀，名字会先做安全清洗 |
| Scene 属性 `scene.grt` | 代码 | `target_object` / `offset` / `iterations` |
| Object 属性 `object.grt` | 代码 | `tag` 字符串标记 |
| 偏好设置 | `Edit > Preferences > Add-ons > Ge Ren Toolbox` | 高级选项开关、快捷偏移步长 |

## 往下长的时候往哪儿写

- **新的数据处理逻辑** → `utils.py`，保持不 import `bpy`，方便直接跑 pytest。
- **新的按钮/操作** → `operators.py` 加一个 `bpy.types.Operator`，再写进 `CLASSES` 元组，注册逻辑会自动带上。
- **新的可保存参数** → `properties.py`，挂在 `Scene`、`Object` 或新建的 `PropertyGroup` 上。
- **新的面板** → `ui.py`，用 `bl_parent_id` 挂到主面板下做折叠子面板。
- **注册顺序** 在 `__init__.py` 的 `_modules` 里控制：属性先于 UI，反注册时反向执行。

## 开发循环

```bash
# 语法自检（不需要 Blender）
python -m compileall ge_ren_toolbox

# 在 Blender 的 Scripting 工作区里热重载
# Text Editor > Templates > Python > Addon Reload，或命令行：
blender --background --python-expr "import bpy; bpy.ops.preferences.addon_reload(module='ge_ren_toolbox')"
```

## 版本

`0.1.0`，见 `ge_ren_toolbox/blender_manifest.toml` 与 `__init__.py` 的 `bl_info`，改版本时两处都要改。

## 许可

GPL-3.0-or-later。Blender 官方要求插件与 GPL 兼容，发布到 extensions.blender.org 也接受这个协议。
