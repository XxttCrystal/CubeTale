# 方块传说公开上传报告

**2026-12-20** · [CubeTale](https://github.com/XxttCrystal/CubeTale) · 公开仓库 · 默认分支 `main` · [MIT](../LICENSE)

## 2026-12-20 · 入场选角与图标兼容

- 总仓锁定[超维救援 32198de](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/commit/32198de00ccbd35a0299541e2c8b80af74939b36)。Core、Magic、启动窗口组件和第三方依赖保持不变。超维救援沿用 0.1.0，请替换同名主包。
- [角色档案](PLAY.md#选一个起点)按职业栏顺序展示 15 张技能卡和 10 项被动。补齐中英文说明，缺图时使用元素或奥术图标，被动说明自动展开。空职业和管理员专属黑龙的规则不变。
- 开发仓在隔离桌面完成三轮选角烟测，每轮 45 项通过。末轮在测试构建中排除三张技能图和两张被动图，验证缺图显示。中文界面已实测，英文核对了语言键值。
- 公开仓使用 JDK 21 和本地依赖缓存重新构建，编译选角专项测试，核对本次源码、语言文件及对应正式类。全联动 12 个 JAR 和最低配置 7 个 JAR 通过校验。同步时未重复启动客户端。

## 2026-12-18 · 白魔技能与全局射弹倍率

- 本次配套提交为 [Core 88d349a](https://github.com/XxttCrystal/CubeTale-Core/commit/88d349af466e4cc3d8c79ce57ee8e2a01cea4eda)、[Magic d34edc9](https://github.com/XxttCrystal/CubeTale-Magic/commit/d34edc9f8f8ef31fbd7473bd37ec683a7df7e191)、[DimensionalRescue b08b744](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/commit/b08b74420cdc804ba3952d7ffcf1942788b0420b)。总仓已同步版本表、安装清单和子模块指针。
- Core 0.1.11 调整射弹伤害与暴伤默认值，兼容旧存档。Magic 0.1.2 更新专项测试的预期与属性还原值。超维救援 0.1.0 调整白魔技能和中英文说明，详见[白魔伤害与行迹](WHITE_MAGE.md)。
- 开发仓可见客户端验证白魔主流程 211 项、飞刀专项 131 项。满行迹满蓄灭龙矢连续穿过三个目标，每次命中伤害均为 126。旧档兼容使用模拟旧实体和射弹快照测试。
- 分仓后核对源码与测试文件一致，使用 JDK 21 和本地依赖缓存构建三个模块并编译专项测试。全联动 12 个 JAR、最低 7 个 JAR 均通过 verify.py。本次同步未重复运行客户端，未验证独立服务器。

## 2026-12-18 · 维度超越之地

- 总仓锁定[超维救援 760496b](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/commit/760496b0013ee7231eaac767437fdfc9216ee6b1)，Core 和 Magic 的提交保持原值。超维救援继续使用 0.1.0，依赖清单无变化。
- 新增[四相空岛](TRANSCENDENCE.md)、冰火各 16 种方块、昼夜星空与像素裂纹入场。火相、异相隐藏日月。废弃矿井、地牢和试炼大厅退出新预设的生成列表。
- 单人开发客户端用种子 4217 验证世界创建与重开、结构与地牢筛选、1035 列砂岩剖面、16280 列村庄地基、自然植被、昼夜天空和碎片入场。未验证专用服务器和光影包。
- 分仓后用 JDK 21 和本地依赖缓存编译专项测试并导出全联动 12 个 JAR、最低 7 个 JAR，两个目录均通过 verify.py。公开仓库提供源码和构建方法，保留原有第三方许可与下载方式。

## 2026-12-18 追加更新

- 总仓同步 Core `568afa0`、Magic `a5a8140` 和超维救援 `f255132`。四个仓库均新增受版本控制的 AGENTS.md，明确开工前同步远端、合并并解决冲突。协作者可使用[新版接入文件](CubeTale-Codex.md)。
- 超维救援原有首窗组件在首次启动时自动配置星空。[卸载和恢复指南](STARTUP.md)说明了保留自定义设置、备份与离线恢复。Mod 版本沿用原值。请同时替换主包和启动组件。
- JDK 21 构建与两套导出校验通过。全联动 12 个 JAR，最低 7 个 JAR。校验新增两个启动服务声明及实现类检查。
- NeoForge 21.1.264 开发客户端实测恢复按钮，核对恢复前的备份和其他配置。用本机 PCL 的 21.1.268 运行库在隔离实例验证首次启动选中星空，恢复后再启动选中默认窗口。配置检查覆盖第三方、禁用、已有备份、手动选择、服务端启动参数等。没有启动专用服务端。已知 Combat Roll 动画问题仍在。
- 仅推送源码、规则和文档。下文为首次公开上传记录。

## 上传内容

[总仓库](../README.md)用 Git 子模块锁定下表的三个提交，并提供[安装与联动](INSTALL.md)、[玩家入门](PLAY.md)、[构建指南](BUILD.md)、[版本数据](../mods.json)和[校验工具](../verify.py)。

| 子仓库 | 版本 | 首次公开提交 | 文件数 |
| --- | --- | --- | ---: |
| [CubeTale-Core](https://github.com/XxttCrystal/CubeTale-Core) | 0.1.10 | [`14c6d6d`](https://github.com/XxttCrystal/CubeTale-Core/commit/14c6d6d62f152bf0e2571821cb92caab2775987d) | 675 |
| [CubeTale-Magic](https://github.com/XxttCrystal/CubeTale-Magic) | 0.1.1 | [`eeb2beb`](https://github.com/XxttCrystal/CubeTale-Magic/commit/eeb2beb829947b2cac50dd7637d099abddf981af) | 276 |
| [CubeTale-DimensionalRescue](https://github.com/XxttCrystal/CubeTale-DimensionalRescue) | 0.1.0 | [`30df8dc`](https://github.com/XxttCrystal/CubeTale-DimensionalRescue/commit/30df8dc2ecfd4a9846be447a9bc3c2767aeed6d1) | 538 |

三个独立源码快照包含正式源码、资源、各自的开发与测试源集。Core 提供 Wrapper 和共享构建逻辑。三个项目的 `src` Git 树均与导出基线一致。首次公开版本包含白魔的牙刻、冥灯以及对应选角初始配置。超维救援保留原构建版本号，复现本批次请使用上表提交。

本次没有推送原工作区的 Git 历史、内部设计档、存档、构建缓存、运行日志和本地配置。提交使用 GitHub noreply 地址。第三方 Mod 由构建任务下载，未将依赖 JAR 收录到源码仓库。未创建二进制 Release。

## 许可与校验

- 原创项目采用 MIT，三个 Mod 的 NeoForge 元数据均为 MIT。主包和首窗包内含 `META-INF/LICENSE`。
- Magic 的生命绽放乐句保留 Frank Wen 的 FluidR3 GM 采样署名和 CC BY 3.0 说明。Gradle Wrapper 沿用其许可。
- 检查了本次上传的路径与常见凭据格式。八个第三方 JAR 的 SHA-256 与对应下载源一致，摘要保存在清单中。
- 原工程导出与首次拆分构建的主包在空目录项及 47 个文本资源的换行上有差异，排除这些差异后文件内容一致。校验工具对项目包检查元数据与内容，对第三方包核对完整文件摘要。

## 验证记录

| 检查 | 结果 |
| --- | --- |
| Java 21、Minecraft 1.21.1、NeoForge 21.1.264 | 使用本地依赖缓存完成拆分后的 Gradle 构建及两套导出 |
| GitHub 复核 | 四个仓库均为公开，默认分支为 main，GitHub 均识别为 MIT。递归克隆后子模块提交与上表一致 |
| 独立构建 | 从克隆副本关闭 Gradle 构建缓存，使用本地依赖缓存重新执行 23 项任务。两套导出通过 verify.py，另行执行 Core 单模块 assemble 成功 |
| 完整性与版本 | 12 个 JAR 的 ZIP CRC、项目版本、许可、启动服务及必需前置完成核对。最低目录 7 个 JAR 与全联动对应文件逐一一致 |
| 全联动客户端 | 开发环境首窗、加载过渡和菜单检查通过。另以 12 个正式 JAR 启动，日志确认 `cubetale_end_margin`，主菜单连续渲染 60 帧 |
| 最低配置客户端 | 独立实例加载 7 个正式 JAR，确认未加载 Jade、JEI、PlayerRevive、CreativeCore，主菜单连续渲染 60 帧 |

重新克隆编译后，12 个文件中 11 个 SHA-256 与首次拆分构建一致。核心库仅 `ColdEffects$1.class` 存在差异，`javap -v` 显示匿名类构造器的两处调试参数名不同，`javap -c` 指令一致。编译仍有既有 API 弃用警告。

两个正式包启动检查都使用独立开发启动器与临时检查器，检查器不在游玩清单内。未测试进入世界后的战斗、联机救援、专用服务器或第三方光影。离线构建没有覆盖全新机器首次下载全部开发依赖的过程。

## 日志中的已知问题

两套客户端均有 Combat Roll 三项属性翻译缺失，以及翻滚动作和动画格式解析错误。最低组合缺少可选 PlayerRevive 时还会出现 `GiveUpPacket` 类加载警告。启动检查通过，实际翻滚表现仍需在世界内验证。
