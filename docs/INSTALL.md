# 安装与联动

[项目首页](../README.md) · [构建命令](BUILD.md) · [玩家指南](PLAY.md) · [版本数据](../mods.json)

本表对应 **2026-12-20** 项目快照。运行环境为 Minecraft Java 版 1.21.1、NeoForge 21.1.264、Java 21。

**从 12 月 18 日白魔版升级**时，保留 Core 0.1.11、Magic 0.1.2 和原有启动窗口组件，重新构建并替换同名的 `cube_tale_dimensional_rescue-0.1.0.jar` 即可。打开选角界面后，冰系角色和无忆战士应各有五张职业技能卡。

从更早版本升级时，按下表配齐三个 Mod。请先备份世界，参阅[白魔倍率和旧存档说明](WHITE_MAGE.md)。

## 全联动客户端清单

全联动安装下表全部 12 个文件，包括 3 个自研 Mod、8 个第三方 Mod 和 1 个启动组件。最低组合只取打勾的 7 项。文件名以 Gradle 导出结果为准，上游下载的文件名可能不同。

| 项目或来源 | JAR 文件名 | 用途 | 最低组合 |
| --- | --- | --- | :---: |
| [Core](https://github.com/XxttCrystal/CubeTale-Core) | `cube_tale_magic_lib-0.1.11.jar` | 法术、伤害、属性、形态与通用界面 | ✓ |
| [Magic](https://github.com/XxttCrystal/CubeTale-Magic) | `cube_magic_content-0.1.2.jar` | 法术、装备与训练假人 | ✓ |
| [超维救援](https://github.com/XxttCrystal/CubeTale-DimensionalRescue) | `cube_tale_dimensional_rescue-0.1.0.jar` | 选角档案、职业技能、行迹与怪物变体 | ✓ |
| [Curios](https://maven.theillusivec4.top/top/theillusivec4/curios/curios-neoforge/9.5.1+1.21.1/curios-neoforge-9.5.1+1.21.1.jar) | `curios-9.5.1+1.21.1.jar` | 核心库的饰品栏前置 | ✓ |
| [Combat Roll](https://modrinth.com/mod/wGKYL7st/version/FT7t1n1a) | `combat_roll-2.0.6+1.21.1.jar` | 翻滚与闪避，超维救援锁定此版本 | ✓ |
| [Cloth Config](https://modrinth.com/mod/9s6osm5g/version/izKINKFg) | `cloth_config-15.0.140.jar` | 超维救援要求的配置前置 | ✓ |
| [Player Animator](https://modrinth.com/mod/gedNE4y2/version/HJZB6bmA) | `playeranimator-2.0.4+1.21.1.jar` | Combat Roll 的动画前置 | ✓ |
| [PlayerRevive](https://modrinth.com/mod/playerrevive/version/WkALsK2l) | `playerrevive-2.1.3.jar` | 倒地、放弃与队友救援 | — |
| [CreativeCore](https://modrinth.com/mod/creativecore/version/7vkRUaIC) | `creativecore-2.13.58.jar` | PlayerRevive 的必需前置 | — |
| [Jade](https://modrinth.com/mod/jade) | `jade-15.10.6+neoforge.jar` | 准星指向的实体生命信息 | — |
| [JEI](https://maven.blamejared.com/mezz/jei/jei-1.21.1-neoforge/19.64.0.455/jei-1.21.1-neoforge-19.64.0.455.jar) | `jei-19.64.0.455.jar` | 法术书、晶核与学习条件查询 | — |
| [末境启动窗口](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/tree/main/src/earlyWindow) | `cube_tale_dimensional_rescue-0.1.0-early-window.jar` | 客户端冷启动画面，随超维救援构建 | — |

JEI 自带 MezzConfig，无需另装。PlayerRevive 依赖 CreativeCore，联机救援需要客户端和服务端都安装这一对。单人模式是否启用倒地由 PlayerRevive 配置决定。最低组合保留角色和翻滚，缺少倒地救援、JEI 查询和 Jade 提示。

## 安装与更新

1. 在独立游戏实例中安装上述 NeoForge，确认启动器使用 Java 21。更新前备份已有存档。
2. 按[构建指南](BUILD.md)导出，关闭游戏，移出同 ID 的旧版 JAR，然后将所选目录里的 JAR 复制到实例的 `mods/`。不要复制 `-sources.jar`。
3. 全联动组合随附星空首窗。保持默认设置即可在第一次启动看到。已关闭首窗或使用其他提供器时会保留原选择。切回最低组合或卸载前，请按[备份和恢复指南](STARTUP.md)恢复默认窗口。
4. 主菜单打开后，在模组列表核对三项 CubeTale 版本。遇到缺少依赖时，先确认加载器、项目版本和上表四个必需前置。

## 服务端和排错

- 保持双方三个主 Mod 与前置版本一致。独立首窗组件只放在客户端。上表是客户端清单，本次未验证专用服务端。
- 看到 Combat Roll 的属性翻译或动画解析报错时，可对照[本次记录](UPLOAD.md)。如发生崩溃，请保存第一段异常及其原因链。
- 只使用 Core 时需 Curios。Magic 还需要 Core。超维救援依赖前两项及 Combat Roll、Cloth Config，Combat Roll 另需 Player Animator。
