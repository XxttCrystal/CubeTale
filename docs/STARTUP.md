# 星空启动窗口

Minecraft 1.21.1 客户端请将这两个文件同时放入实际游戏实例的 `mods/`。PCL 开启版本隔离时，选择该版本目录。关闭游戏后替换旧文件，即使文件名相同也要更新。

- `cube_tale_dimensional_rescue-0.1.0.jar` 提供超维救援、主菜单和恢复按钮。
- `cube_tale_dimensional_rescue-0.1.0-early-window.jar` 提供在主菜单之前显示的星空。全联动组合已包含此包，最低组合未包含。不要放到服务端。

## 第一次启动

NeoForge 的 FML 先生成或整理 `config/fml.toml`。首窗组件在 FML 选择窗口之前运行。只有当 `earlyWindowControl = true` 且 `earlyWindowProvider = "fmlearlywindow"` 时，组件才将提供器切换为 `cubetale_end_margin`，当次启动即可见。其他配置沿用当前值。FML 在运行中仍会正常保存窗口尺寸。

| 实例原有状态 | 处理方式 |
| --- | --- |
| 全新或使用默认首窗 | 先复制并校验 `config/cubetale-backups/fml.toml.original.bak`，再切换 |
| 首窗已关闭、已选其他提供器或已经是星空 | 保留原选择，不创建多余的原始备份 |
| 已有 `config/cubetale-startup.toml` | 跳过初始化，更新组件或手动改回默认也不会重新接管 |
| 原始备份已存在但标记丢失，或无法安全备份 | 保留现有首窗和旧备份，在日志中提示 |

第一次检查会记录当时的选项和是否自动切换。判断依据是标记文件是否存在。FML 无法区分手动指定的默认值与新生成的默认值。如首次安装前就希望继续使用默认首窗，可提前在 `config/` 下创建 `cubetale-startup.toml`，写入 `initialized = true`。

## 恢复与卸载

1. 打开模组列表，选择「方块传说：超维救援」，点击「配置」→「恢复 NeoForge 默认启动窗口」。按钮仅在选中星空时可用。重启后生效，也可关闭游戏后移除首窗 JAR。
2. 已卸载或无法进游戏时，关闭游戏，在超维救援源码目录运行下面的 PowerShell 脚本。替换示例路径，指向包含 `config` 的实例目录。可先增加 `-WhatIf` 预览。

```powershell
.\tools\Restore-CubeTaleWindow.ps1 -GameDir 'D:\Games\CubeTale'
```

[下载恢复脚本](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/blob/main/tools/Restore-CubeTaleWindow.ps1)。按钮和脚本都会在 `config/cubetale-backups/` 中另存 `fml.toml.before-restore*.bak`，保留初始备份。两者只恢复提供器，不用旧配置覆盖当前设置。

也可关闭游戏后仅把 `earlyWindowProvider` 改回 `"fmlearlywindow"`，保留标记文件。以后想重新打开星空，确认首窗包仍在，手动设置 `earlyWindowControl = true` 和 `earlyWindowProvider = "cubetale_end_margin"`。若需找回其他选项，请先备份当前文件，再对照原始备份逐项恢复。
