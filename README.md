# 方块传说 · CubeTale

**Minecraft 1.21.1**　/　**NeoForge 21.1.264**　/　**Java 21**　/　[MIT](LICENSE)

从魔镜装入第一道法术，到切换武器、点亮行迹、救起倒地的队友。CubeTale 把底层能力、通用魔法和角色玩法分在三个项目中。本仓库固定一组可以一起构建的源码，提供安装清单和玩家指南。

[安装与联动](docs/INSTALL.md) · [星空首窗与恢复](docs/STARTUP.md) · [玩家入门](docs/PLAY.md) · [源码构建](docs/BUILD.md) · [上传报告](docs/UPLOAD.md) · [机器可读清单](mods.json)

## 入场选角

白魔、冰系角色和无忆战士现在都能在确认前查看被动与五个职业技能。缺少专属图标时仍可阅读说明。查看[选角指南](docs/PLAY.md#选一个起点)或[安装清单](docs/INSTALL.md)。从上一个白魔版本更新时，只需替换同名的超维救援 0.1.0 主包。

## 白魔与射弹伤害更新

普通射弹按发射时的倍率结算，默认倍率为 1，暴击伤害倍率默认 1.5。白魔的初始常数为 1.10，点满小行迹为 2.10。查看[技能倍率、行迹与旧存档说明](docs/WHITE_MAGE.md)。

## 维度超越之地

新建世界默认进入[维度超越之地](docs/TRANSCENDENCE.md)。从重生之地启程，北探冰相、南赴火相、东入主相、西抵异相。两套安装组合都包含四相生态和像素碎屏入场。老存档保留已有区块，更新前请备份。

## 项目导航

| 仓库 | 当前版本 | 在这里找到 | 配套提交 |
| --- | --- | --- | --- |
| [Core · 核心库](https://github.com/XxttCrystal/CubeTale-Core) | 0.1.11 | 施法管线、属性与伤害 API、通用界面 | [`88d349a`](https://github.com/XxttCrystal/CubeTale-Core/tree/88d349af466e4cc3d8c79ce57ee8e2a01cea4eda) |
| [Magic · 方块传说魔法](https://github.com/XxttCrystal/CubeTale-Magic) | 0.1.2 | 正式法术、领域、射弹、训练假人 | [`d34edc9`](https://github.com/XxttCrystal/CubeTale-Magic/tree/d34edc9f8f8ef31fbd7473bd37ec683a7df7e191) |
| [Dimensional Rescue · 超维救援](https://github.com/XxttCrystal/CubeTale-DimensionalRescue) | 0.1.0 | 四相空岛、职业、行迹、武器与救援 | [`32198de`](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/tree/32198de00ccbd35a0299541e2c8b80af74939b36) |

## 选择安装组合

| 客户端组合 | 包含内容 | 构建后的目录 |
| --- | --- | --- |
| **全联动 · 12 个 JAR** | 最低组合 + PlayerRevive、CreativeCore、Jade、JEI、末境启动窗口 | `Core/build/mods_all_needed/` |
| **最低 · 7 个 JAR** | 三个 CubeTale Mod + Curios、Combat Roll、Cloth Config、Player Animator | `Core/build/mods_minimum/` |

想体验倒地救援或用 JEI 查法术学习条件，请选择全联动。末境窗口是独立的客户端组件。两个目录选一个，详情见[逐项版本表](docs/INSTALL.md)。

## 获取配套源码与游玩包

安装 Git 和 JDK 21 后，在 PowerShell 中执行以下命令。首次构建需要联网获取依赖。

```powershell
git clone --recurse-submodules https://github.com/XxttCrystal/CubeTale.git
cd CubeTale/Core
.\gradlew.bat -PcubeTaleSuite exportPlayableMods exportMinimumMods
```

Linux 和 macOS 使用 `./gradlew`。GitHub 的源码 ZIP 不含子模块内容。仓库只保存项目源码和构建所需文件，第三方 Mod 由 Gradle 从各自的发布源取得。

## 参与开发

开工前按[仓库守则](AGENTS.md)同步远端并解决冲突。将[协作接入文件](docs/CubeTale-Codex.md)交给 Codex 并指定一个本地目录，即可同步总仓及三个子项目，构建并校验两套组合。

机制和 API 问题请提交到 Core，法术问题提交到 Magic，职业和选角问题提交到超维救援。跨项目问题可在[总仓库](https://github.com/XxttCrystal/CubeTale/issues)反馈，请附版本、安装组合、复现步骤和去除个人信息后的日志片段。

项目原创内容采用 [MIT](LICENSE)。第三方依赖保留原许可，另见 [Gradle 声明](https://github.com/XxttCrystal/CubeTale-Core/blob/main/THIRD_PARTY.md)和[生命绽放采样署名](https://github.com/XxttCrystal/CubeTale-Magic/blob/main/src/main/resources/assets/cube_magic_content/sounds/spell/credits.txt)。
