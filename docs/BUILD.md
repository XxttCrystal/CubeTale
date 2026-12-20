# 源码构建与更新

[项目首页](../README.md) · [安装组合](INSTALL.md) · [版本清单](../mods.json)

三个 Git 子模块并列放在总仓库下。Core 持有 Gradle 9.2.1 Wrapper 和版本属性。传入 `-PcubeTaleSuite` 后，Gradle 将 Magic 映射为 `:content`，将 DimensionalRescue 映射为 `:rescue`。

## 第一次构建

使用 JDK 21、Git 和可访问 Gradle、NeoForge、Curios、Modrinth、JEI 依赖源的网络。以下命令从空目录开始。

```sh
git clone --recurse-submodules https://github.com/XxttCrystal/CubeTale.git
cd CubeTale/Core
./gradlew -PcubeTaleSuite assemble exportPlayableMods exportMinimumMods
```

Windows PowerShell 使用 `.\gradlew.bat` 替代 `./gradlew`。如果已克隆总仓库但缺少子目录，在总仓库根目录运行 `git submodule update --init --recursive`。

| 在 Core 目录运行的任务 | 输出或用途 |
| --- | --- |
| `./gradlew :assemble` | 单独构建核心库 |
| `./gradlew -PcubeTaleSuite assemble` | 三个模块各自的 `build/libs/` |
| `./gradlew -PcubeTaleSuite exportPlayableMods` | 全联动目录 `Core/build/mods_all_needed/` |
| `./gradlew -PcubeTaleSuite exportMinimumMods` | 先导出全联动，再筛出 `Core/build/mods_minimum/` |
| `./gradlew -PcubeTaleSuite :content:runClient` | 魔法内容开发客户端 |
| `./gradlew -PcubeTaleSuite :rescue:checkStartupWindow` | 独立检查首次选择、保留配置和备份冲突 |
| `./gradlew -PcubeTaleSuite :rescue:runEndMenuSmokeClient -PstartupRestoreOnly=true` | 隔离客户端验证首窗与恢复按钮 |
| `./gradlew -PcubeTaleSuite :rescue:runWhiteSmokeClient -PdossierReview=true` | 在创建世界前检查选角、滚动、技能顺序、说明与图标，不提交角色选择 |
| `./gradlew -PcubeTaleSuite :rescue:runSkySmokeClient` | 检查四相地形、结构、入场动画和存档重开 |
| `./gradlew -PcubeTaleSuite :rescue:runClient` | 三个项目一起运行的开发客户端 |

导出目录由 Gradle 同步，个人附加 Mod 请保存在游戏实例中。使用 Python 3.11 或更高版本可在总仓库根目录执行 `python verify.py` 校验两套包。校验读取 JAR 内部元数据、版权文件和第三方文件 SHA-256。超维救援沿用相同文件名时，还会核对中英文选角标题和被动说明，帮助识别旧包。

## 更新与贡献

工作区干净时，在总仓库执行以下命令更新到新的配套组合。

```sh
git pull --ff-only
git submodule sync --recursive
git submodule update --init --recursive
git submodule status
```

修改子项目时，先在该子模块内创建开发分支。子仓库合并后，将总仓库的子模块指针指向已验证的提交，并一起更新 README、安装表和 mods.json。清单记录此快照，子仓库更新不会自动改写总仓库。

调试法术、测试控制器和正式资源分开编译。提交前请确认没有把运行目录、存档、第三方 JAR、本机路径或凭据带入源码。
