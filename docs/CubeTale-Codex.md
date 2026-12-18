# 方块传说 CubeTale ｜ Codex 协作接入

把这份文件发给 Codex，再告诉它一个本地路径即可。例如：

> 请按附件接入方块传说，同步到 D:\Games\CubeTale。

以后从 Codex 打开这个项目根目录，直接说「同步最新版本」「启动游戏」「给白魔换一张武器贴图」或「把刚才的资源上传给维护者」。首次接入只同步、构建、校验和安装协作规则，用户要求启动游戏时再开窗口。下载公开源码无需仓库写权限。上传时需要朋友自己的 GitHub 账号和授权。

---

## 给 Codex 的执行指令

收到文件即执行接入流程。用户只需提供本地位置，已给出时直接处理。不要要求他提供项目名、Git 地址、版本、Mod 清单、分支名、安装器路径或复制命令。若消息只写了路径，视为首次接入。没有路径时只问「希望将方块传说同步到本机哪个文件夹？」。遇到系统授权、账号登录或真实冲突时，只请求无法替代的操作，其他工作继续。

### 1. 选择工作区

- [总仓库](https://github.com/XxttCrystal/CubeTale) · [核心库](https://github.com/XxttCrystal/CubeTale-Core) · [魔法](https://github.com/XxttCrystal/CubeTale-Magic) · [超维救援](https://github.com/XxttCrystal/CubeTale-DimensionalRescue)
- 先解析用户指定的绝对路径。指定的是现有官方总仓库时原地复用。若明确给的是父目录或盘符，在其下使用 `CubeTale`。给的是空目录或尚不存在的具体项目路径时直接使用。已有无关文件的目录只在其下新建空的 `CubeTale` 子目录。若该子目录也被占用则选一个未使用的后缀目录，明确报告。不要把整个项目嵌入其他项目或覆盖同名目录。已存在的 Fork、其他远程、历史旧工程、符号链接或未完成工作先保留并核实。
- 当前 Codex 已在总目录就直接使用。否则，有项目打开能力时将总目录作为现有工作区打开或加入，继续执行；无此能力时用工作目录参数完成全部终端工作，给出可点开的绝对路径。后续在 Codex 的「打开文件夹」中选包含 Core、Magic、DimensionalRescue 的总目录即可。不要修改全局 Codex 设置或自动信任陌生目录。
- 只在本项目范围写入。不要搜索或更改朋友的日常 .minecraft、启动器、存档和全局 Git 配置。全联动与最低组合由项目自己导出，开发客户端使用独立实例。

### 2. 准备工具并运行

1. 检查 Git、Python 3.11+、JDK 21 的 java 和 javac。优先复用已安装工具，自动寻找本机 JDK 21，仅给当前进程设置 JAVA_HOME 和 PATH。缺少工具时，在允许范围内从官方来源或可信包管理器安装用户级版本，优先便携包，校验来源。Windows 可先查 winget 的 Git.Git、Python.Python.3.12 和 EclipseAdoptium.Temurin.21.JDK。无需全局 Gradle。首次同步无需 GitHub CLI。
2. 在独立临时目录保存本附件完整原文为 UTF-8 的 `CubeTale.md`，把下方唯一的 Python 代码块原样提取成同目录的 `cubetale.py`，不含围栏。不要把两个文件放入待克隆的空目录。保留中文和换行。先核对代码、目标目录和仓库来源。若附件本身可从磁盘读取，可用下列 PowerShell 片段提取，变量由 Codex 填写，朋友无需执行。用找到的 Python 3.11+ 替换示例中的 python。

```powershell
# $Attachment 是收到的 Markdown 绝对路径，$Root 是选定的工作区绝对路径。
$Stage = Join-Path ([IO.Path]::GetTempPath()) ("CubeTale-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $Stage -ErrorAction Stop | Out-Null
$Doc = [IO.File]::ReadAllText($Attachment)
$Block = [regex]::Match($Doc, '(?ms)^\x60{3}python\r?\n(.*?)^\x60{3}\s*$')
if (-not $Block.Success) { throw '附件不完整' }
[IO.File]::WriteAllText((Join-Path $Stage 'CubeTale.md'), $Doc)
[IO.File]::WriteAllText((Join-Path $Stage 'cubetale.py'), $Block.Groups[1].Value)
python (Join-Path $Stage 'cubetale.py') sync $Root
if ($LASTEXITCODE -ne 0) { throw '同步未完成，请检查上面的第一条错误' }
```

3. macOS 和 Linux 同样将两个文件写到唯一的临时目录，运行 `python3 /临时目录/cubetale.py sync "/目标目录"`。工具把协作助手与文档安装到总目录的 `.cubetale/`。四个仓库均随 Git 同步 AGENTS.md。升级前保留旧版助手及本地规则备份，发现额外约束时先阅读并解决冲突。禁止将本机私有约定提交到共享仓库。当前会话直接执行这里的要求。
4. 检查所有返回码、四个仓库 HEAD、子模块锁定提交、两套 JAR 清单、校验结果与本地规则文件。报告根目录和两个导出目录。首次构建需要网络下载依赖，失败时定位具体依赖后重试，不要禁用证书或哈希验证。工具中的 --offline-init 仅供有受信任缓存的本地验证，朋友默认不用。

### 3. 同步与启动

在总目录运行下列命令。Linux 或 macOS 按本机情况使用 python3。日常由 Codex 代为执行。

| 朋友的要求 | Codex 的操作 |
| --- | --- |
| 同步到最新 | `python .cubetale/cubetale.py sync .` |
| 查看版本、工作区或分支 | `python .cubetale/cubetale.py status .` |
| 构建当前修改，不切分支 | `python .cubetale/cubetale.py build .` |
| 打开游戏预览当前工作 | `python .cubetale/cubetale.py play .` |
| 开始做白魔新贴图 | `python .cubetale/cubetale.py start . DimensionalRescue white-mage-icon` |
| 检查该子项目暂存资源 | `python .cubetale/cubetale.py check . DimensionalRescue` |

- 「最新」指总仓库 main 当前锁定的三个提交及其 `mods.json` 配套依赖。更新取总仓库的快进提交和对应子模块，禁止分别追三个不兼容的开发头。不要自动升级第三方 Mod。逢接入、明确同步或新开发任务触发，文件本身不常驻运行。
- 交接基线为 Minecraft 1.21.1、NeoForge 21.1.264、Java 21。全联动目录 `Core/build/mods_all_needed/` 现有 **12 个 JAR**，含三款自研 Mod、Curios、Combat Roll、Cloth Config、Player Animator、PlayerRevive、CreativeCore、Jade、JEI 和独立首窗。最低目录 `Core/build/mods_minimum/` 有 **7 个 JAR**，即三个自研 Mod 和上述前四个第三方前置。以拉取后的 docs/INSTALL.md、mods.json、Gradle 配置和 verify.py 为准。导出任务会同步清理这两个构建目录，检查其中无私人物品后再运行。
- 启动会在 Core 下执行 Gradle Wrapper 的 `-PcubeTaleSuite :rescue:runClient`。可见游戏实例在 `Core/runs/rescue-client/`，自动加载三个源码模块、联动和首窗。不要再往此实例 mods 复制整包，避免重复加载。不要开第二个实例占用同一目录。使用能保留运行进程的终端任务，观察日志与窗口，确认到达主菜单后告知朋友，留给他操作；不代点选角、不擅自进入存档。游戏运行期间不要同步或清理。只看到 Gradle 启动不代表游戏成功。
- 检测到未提交、暂存、个人分支、子模块指针差异或本地领先时停止切换。列出涉及的仓库和文件。可以先 fetch 对比或在用户已授权区域的独立空目录验证新版本。禁止自动 stash、强制检出、reset --hard、clean -fd、重写提交或删除分支。恢复同步前，确保个人成果已提交且远端可恢复，确认切回基线的意图后在对应子仓库执行 `git switch --detach <总仓锁定提交>`，保留个人分支，再同步。若上次同步中断，先核对各子仓是否仍是旧基线且无本地工作，再补齐缺少的子模块。

<!-- RULES-BEGIN -->
## 方块传说协作约定

### 开工前先同步远端

1. 修改或清理任何文件前，先对总仓库及各相关子仓库执行 `git status -sb`，检查未跟踪文件、暂存区、当前分支、远端地址和未完成的 Git 操作。执行 `git fetch --prune --no-recurse-submodules origin`，对比本地与上游提交。使用 Fork 时核对并同步官方上游。
2. 工作区干净且可快进时，先在正确分支执行 `git pull --ff-only` 或合并刚取回的上游提交。总仓库先拉取 main，核验 `.gitmodules` 后按总仓锁定的提交同步子模块。不得为追子仓最新提交而擅改组合。独立工作分支须检查并合入对应上游的最新变更，不在分离的 HEAD 上开发。
3. 有分叉或冲突时先保护本地成果，逐项对照双方差异，在正确的工作分支合并，解决冲突并完成合并后才能继续开发。核对 `git diff --name-only --diff-filter=U` 为空，检查 `git diff --check` 和暂存差异，按影响范围验证结果。不得强制覆盖、自动丢弃或隐藏本地工作。远端不可达、分支归属不明或业务冲突无法判断时，报告阻塞并等待处理，禁止带冲突开工。

**开工先读**总目录的 `.cubetale/CubeTale.md`、`README.md` 和目标子项目 README。若从子项目进入，总目录在上一级。使用本机 Python 3.11+ 与 JDK 21，每次在总目录执行 `python .cubetale/cubetale.py status .`。工具的参数顺序为「动作、项目根目录、可选模块、可选主题」。每次用户要求同步、首次接入或开始新开发任务，先确认没有运行中的客户端、未完成工作或分支，再执行 `sync .`。纯只读任务或用户明确要求不更新时跳过。同步失败后，先按上文保护成果、合并和解决冲突。不要创建后台计划。无需向用户重复索取已知路径。

### 选择仓库与目录

总仓库只负责文档、兼容版本、清单和子模块指针。三份代码独立提交。查现有注册和同类实现，先找实际资源引用，再决定文件归属。新增资源与对应 Java 功能放同一项目。缺少决定性信息时才询问。

| 子项目 | 职责 | Java 根包 | 默认资源命名空间 |
| --- | --- | --- | --- |
| Core | 复用引擎、注册表、接口、施法管线、属性、伤害、通用 UI | `com.xxttcrystal.cube_tale_magic_lib` | `cube_tale_magic_lib` |
| Magic | 正式通用法术、射弹、领域、训练假人和魔法内容 | `com.xxttcrystal.cube_magic_content` | `cube_magic_content` |
| DimensionalRescue | 超维救援选角、角色专属功能与装备、行迹、怪物变体、菜单 | `com.xxttcrystal.cube_tale_dimensional_rescue` | `cube_tale_dimensional_rescue` |

- Java 放 `<模块>/src/main/java/<包名按斜杠拆分>/`。客户端类按项目惯例放 client，公共注册和服务端逻辑不能引用仅客户端可用的类型。运行时资源放 `<模块>/src/main/resources/assets/<命名空间>/`，数据放 `src/main/resources/data/<命名空间>/`。注册元数据在 `src/main/templates/`。启动窗口专用代码沿用 `DimensionalRescue/src/earlyWindow/`。
- Core 不能反向依赖 Magic 或超维救援。Magic 只能依赖 Core 及声明的第三方依赖。超维救援可依赖前两项。已有跨命名空间资源留在原位置，核对所有模块里的同路径文件，禁止复制覆盖。例外包括 Core 下已有的 `assets/cube_magic_content/`，以及 `minecraft`、`curios` 和 `neoforge` 的补充数据。
- 调试与烟测分别放现有 debug、debugTools、smokeTest 源集，不能写进正式包。资源任务默认只改资源。不要顺带更改玩法、版本、许可、构建脚本、CI、子模块指针。涉及属性时先查定义和结算，复用并请用户确认。涉及伤害时核对已有类型、树分支及逐项穿透规则后再实施。

### 允许同步的资源

- 常规资源只取本次成品及其直接配套文件。白名单包括同模块自有命名空间下的 textures 中的 PNG 和同名 .png.mcmeta，models、blockstates、lang、particles、player_animations 中的 JSON，sounds 中的 OGG 和根级 sounds.json。逐项核对资源 ID、引用和必要的中英语言文件。整体跨项目修改拆分提交。
- 原版覆盖、跨命名空间、着色器、数据包、脚本、Java、二进制网格和动作、删除、重命名、特殊目录单独审查。资源助手默认拦截。只有任务明确要求、确属必需并核实来源时，按专项任务单独提交，记录差异及影响。不要放宽过滤器来迁就单个文件。
- 源稿、.bbmodel、PSD、工程文件、参考图、预览、录屏和中间产物默认保留在总目录 `.cubetale/drafts/`。禁止上传凭据、个人路径、第三方素材原件、无分发权的资源、第三方 JAR、缓存、运行目录、存档、安装包、日志和个人设置。已有署名与第三方许可须保留。
- 贴图先查实际使用位置和同类原图。新画默认自适应分轮审图。纯改色保持逐像素透明度与轮廓，局部修改保持蒙版外 RGBA。分别查看 1×、最近邻放大和游戏实际显示。模型另查导出尺寸、逐面 UV、接缝、镜像、共用区域、握持与动画。现有 UV 不擅自重新排布。脚本校验、预览、实机分开汇报。
- 新任务先用 `start . Magic 主题` 等命令在正确子仓库创建个人分支，再写入。示例 `python .cubetale/cubetale.py start . Magic fireball-icon`。同一任务已有工作分支时继续使用。原有改动、未跟踪文件和暂存内容必须保留。
- 修改后用 `build .` 导出全联动与最低组合并校验，按任务做专项检查。需要实机时默认可见启动，用户要求跳过或隐藏时遵照本次指示。不要自动跑整套集成或专服测试。不要替用户关闭正在玩的游戏。
- 仅当朋友明确要求上传本次成果时才提交推送。按本文件「提交给维护者」操作。常规资源先精确暂存，执行 `check . 模块` 并人工核对；提交后再检查一遍。默认推个人 Fork 的新分支并发起草稿 PR，禁止直推 main、强推、擅自合并或改动他人的分支。不要上传个人规则及 .cubetale/ 中的文件。
<!-- RULES-END -->

## 提交给维护者

自动同步只负责拉取、构建和校验。收到明确的上传要求后，按下列流程代办。上传目标为对应子仓库的资源变更，默认以草稿 PR 交给维护者审核。文件和本地协作约定不授予 GitHub 权限。不要索要、显示或在文档、命令行和远程 URL 中保存令牌。

1. 检查本人 Git 身份和 GitHub 登录状态，优先使用可用的 GitHub 集成或已登录的 gh。必要时请朋友在官方授权页面登录自己的账号。可使用 GitHub 的 noreply 邮箱，避免泄露个人邮箱。没有网络或写权限时仍保留已验证的本地分支和差异，不得声称上传成功。
2. 在总目录确认目标模块和基线。下面示例仅供 Codex 参考，实际替换成目标模块、已核实的相对路径和分支名。个人任务只在对应子仓库创建 `codex/<主题>` 分支。若已在同一任务分支上，跳过新建。核对工作区原有差异，拒绝混入他人工作。

```sh
python .cubetale/cubetale.py status .
git -C Magic status --short --branch
git -C Magic diff --cached --stat
git -C Magic add -- src/main/resources/assets/cube_magic_content/textures/gui/spell/fireball.png
git -C Magic diff --cached --name-status
git -C Magic diff --cached --check
python .cubetale/cubetale.py check . Magic
python .cubetale/cubetale.py build .
```

3. 确认清单仅含本次资源，并检查所有引用、PNG 透明度、JSON、语言键、版权与文件内元数据。按需启动游戏实测。检查工具只核对常规路径、Git 状态及基本格式，不能代替图像审查、声音试听、授权核对或实机检查。它按每次任务单个提交设计，遇到复杂历史应完整复核每个提交，禁止盲目压缩他人提交。
4. 常规资源通过后，在子仓中用 `git -C Magic commit -m "art: 更新火球术图标"` 等准确说明提交。再执行 `check . Magic`，对照 `git -C Magic log --oneline origin/main..HEAD` 和 `git -C Magic diff --stat origin/main...HEAD`。发现无关历史、密钥、草稿、意外删除、上游变化或空差异时停止推送。代码或特殊资源任务按模块独立审查每个路径和差异，不能冒充常规资源检查通过。
5. 默认向朋友自己的公开 Fork 推送新分支，保持 origin 指向 XxttCrystal。用 `gh api user --jq .login` 确定身份，检查同名仓库的 parent 是否确为目标上游。没有 Fork 时，可在已授权的上传流程中从目标上游创建个人 Fork，例如在 Magic 中执行 `gh repo fork XxttCrystal/CubeTale-Magic --clone=false --remote=false`。验证 Fork 归属与目标，不要覆盖已有同名远程。以独立远程名 fork 添加正确的 HTTPS 地址。若朋友有直接协作权限且明确要求使用上游分支，可改推上游的新工作分支。
6. 推送前核实当前分支、目标 URL 和远程分支是否冲突。示例中的占位符由 Codex 根据实际账号和主题填入，PR 说明写入本地临时文件，列出修改、预览、验证与版本影响。公开 PR 的图片同样需要有权发布并去除个人信息。

```sh
git -C Magic push -u fork HEAD:refs/heads/codex/fireball-icon
git -C Magic ls-remote fork refs/heads/codex/fireball-icon
gh pr create --repo XxttCrystal/CubeTale-Magic --base main --head "账号:codex/fireball-icon" --draft --title "art: 更新火球术图标" --body-file "PR说明文件的绝对路径"
```

7. 比对推送后的提交哈希，打开 PR 核实源分支、目标、变更文件和地址。向朋友给出仓库、分支、提交、PR 链接和实测范围。只推成功但没有 PR 时准确说明。已经存在同一 PR 时复核并更新原分支，不重复创建。仅上传素材时不替维护者改总仓指针或版本。维护者合并子仓并更新总仓配套指针后，其他人下一次 sync 才会得到这批资源。

## 内置协作助手

以下为 Python 3.11+ 标准库脚本，供 Codex 按上面的流程提取。上传由 Codex 按明确指令执行，脚本自身没有 commit、push、创建 Fork 或 PR 的操作。文件末尾应有「交接文件结束」标记。

```python
# CubeTale helper v2 | Python 3.11+
import argparse, hashlib, json, os, re, subprocess as sp, sys
from pathlib import Path

def require(ok, msg):
    if not ok:
        raise SystemExit(msg)

require(sys.version_info >= (3, 11), "Python >= 3.11")
base = "https://github.com/XxttCrystal/CubeTale"
ids = dict(Core="cube_tale_magic_lib", Magic="cube_magic_content",
           DimensionalRescue="cube_tale_dimensional_rescue")
parser = argparse.ArgumentParser()
parser.add_argument("action", choices=["sync", "build", "play", "start", "check", "status"])
parser.add_argument("workspace", type=Path)
parser.add_argument("module", choices=list(ids), nargs="?")
parser.add_argument("topic", nargs="?")
parser.add_argument("--offline-init", type=Path, help="Local test only: trusted Gradle init file")
args = parser.parse_args()
root = args.workspace.expanduser().resolve()
require(root != Path(root.anchor), "请选择项目目录，不要指定磁盘根目录")
local = root / ".cubetale"
core = root / "Core"

def git(p, *a):
    return sp.check_output(["git", "-C", str(p), *a]).decode("utf8").rstrip("\r\n")

def run(p, *cmd):
    sp.run(list(map(str, cmd)), cwd=p, check=True)

def origin(p, url):
    require((p/".git").exists() and Path(git(p,"rev-parse","--show-toplevel")).resolve() == p,
            f"目录不是预期的独立仓库 {p}")
    actual = git(p, "remote", "get-url", "origin").removesuffix(".git")
    require(actual == url, f"origin 与官方 HTTPS 地址不一致，保留现状 {p}")

def clean(p):
    require(not git(p, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"),
            f"存在改动或子模块指针不同，已保留现场 {p}")
    for name in ["MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-apply", "rebase-merge"]:
        require(not (p/git(p, "rev-parse", "--git-path", name)).exists(), f"未完成的 Git 操作 {p}")

def pin(name):
    return git(root, "rev-parse", "HEAD:" + name)

def modules():
    require({k for k in git(root, "config", "-f", ".gitmodules", "--name-only",
            "--get-regexp", r"^submodule\..*\.path$").splitlines()} ==
            {"submodule."+n+".path" for n in ids}, "子模块列表变化，先复核")
    for n in ids:
        p = root/n
        require(p.resolve()==p, f"子模块路径被重定向 {n}")
        for key, val in [("path", n), ("url", base+"-"+n+".git")]:
            require(git(root, "config", "-f", ".gitmodules", "--get-all",
                        "submodule."+n+"."+key)==val, f"子模块配置有变化 {n}")
        if (p/".git").exists():
            origin(p, base+"-"+n)
        else:
            require(not p.exists() or (p.is_dir() and not any(p.iterdir())), f"非空目录 {p}")

def protect(p, path):
    # Only back up untracked rules or previous local helper files. Tracked rules follow Git.
    require(path.resolve() == path and path.is_file(), f"拒绝链接或目录 {path}")
    data=path.read_bytes()
    digest=hashlib.sha256(data).hexdigest()
    folder=p/git(p,"rev-parse","--git-path","cubetale-backup")
    folder.mkdir(parents=True, exist_ok=True)
    saved=folder/(path.name+"."+digest)
    if not saved.exists():
        with saved.open("xb") as f:
            f.write(data)
    require(saved.read_bytes()==data, "本地备份校验失败")
    print("本地备份",saved)

def preflight(p):
    af=p/"AGENTS.md"
    if not git(p,"ls-files","--","AGENTS.md") and af.exists():
        protect(p,af)
    run(p,"git","fetch","--prune","--no-recurse-submodules","origin","main")

def install_rules():
    src = Path(__file__).resolve()
    doc = src.with_name("CubeTale.md")
    require(local.resolve()==local, "本地工具目录为链接")
    local.mkdir(exist_ok=True)
    for f in [src,doc]:
        dest=local/f.name
        require(dest.resolve()==dest, "工具文件为链接")
        if f!=dest:
            if dest.exists() and dest.read_bytes()!=f.read_bytes():
                protect(root,dest)
                require("CubeTale helper v1" in dest.read_text(encoding="utf-8-sig"), f"保留现有自定义助手 {dest}，请核对两个版本")
                dest.write_bytes(f.read_bytes())
            elif not dest.exists():
                with dest.open("xb") as out:
                    out.write(f.read_bytes())
    for p in [root]+[root/n for n in ids]:
        af=p/"AGENTS.md"
        require(af.resolve()==af, "AGENTS.md 为链接")
        ex=p/git(p, "rev-parse", "--git-path", "info/exclude")
        ex.parent.mkdir(parents=True,exist_ok=True)
        previous=ex.read_text(encoding="utf8") if ex.exists() else ""
        for entry in ["/.cubetale/"]:
            if entry not in previous.splitlines():
                with ex.open("a",encoding="utf8") as f:
                    f.write("\n"+entry+"\n")
        require(af.is_file() and git(p,"ls-files","--","AGENTS.md"), f"缺少仓库协作规则 {af}")

def sync():
    if not (root/".git").exists():
        require(not root.exists() or (root.is_dir() and not any(root.iterdir())), "目标非空，禁止覆盖")
        root.parent.mkdir(parents=True, exist_ok=True)
        run(root.parent, "git","clone","--branch","main","--no-recurse-submodules",base+".git",root)
    origin(root,base)
    modules()
    preflight(root)
    for n in ids:
        if (root/n/".git").exists():
            origin(root/n,base+"-"+n)
            preflight(root/n)
    require(git(root,"branch","--show-current")=="main", "总仓库不在 main，保留现场")
    clean(root)
    for n in ids:
        p=root/n
        if (p/".git").exists():
            clean(p)
            require(not git(p,"branch","--show-current") and git(p,"rev-parse","HEAD")==pin(n),
                    f"{n} 正在分支上或偏离基线，停止自动同步")
    git(root,"merge-base","--is-ancestor","HEAD","FETCH_HEAD")
    run(root,"git","-c","submodule.recurse=false","merge","--ff-only","FETCH_HEAD")
    modules()
    run(root,"git","submodule","sync","--",*ids)
    run(root,"git","submodule","update","--init","--checkout","--",*ids)
    for n in ids:
        p=root/n
        origin(p,base+"-"+n)
        require(git(p,"rev-parse","HEAD")==pin(n),n)
    install_rules()
    clean(root)

def gradle(*tasks):
    java = Path(os.environ["JAVA_HOME"])/"bin"/("javac.exe" if os.name=="nt" else "javac") if os.getenv("JAVA_HOME") else "javac"
    require(re.search(rb"javac 21(?:\.|\s|$)",sp.check_output([str(java),"-version"],stderr=sp.STDOUT)),
            "请切换 JAVA_HOME 到 JDK 21")
    cmd=[core/("gradlew.bat" if os.name=="nt" else "gradlew"),"-PcubeTaleSuite","--console=plain"]
    if args.offline_init:
        cmd += ["--offline","-I",args.offline_init.resolve(strict=True)]
    run(core,*cmd,*tasks)

def audit(p,n):
    require(git(p,"branch","--show-current").startswith("codex/"), "必须使用个人工作分支")
    start=pin(n)
    git(p,"merge-base","--is-ancestor",start,"HEAD")
    git(p,"diff","--quiet","--")
    require(not git(p,"ls-files","--others","--exclude-standard"), "有未跟踪文件，先逐项核对")
    require(not git(p,"rev-list","--merges",start+"..HEAD"),"存在合并历史，停止自动上传")
    require(int(git(p,"rev-list","--count",start+"..HEAD"))<=1,"多次提交需逐次复核")
    if git(p,"rev-parse","HEAD")!=start:
        git(p,"diff","--cached","--quiet","HEAD")
    raw=git(p,"diff","--cached","--no-renames","--name-status","-z",start,"--").split("\0")[:-1]
    require(raw and len(raw)%2==0, "无待检查变更")
    git(p,"diff","--cached","--check",start,"--")
    git(p,"fetch","--no-recurse-submodules","origin","main")
    require(git(p,"rev-parse","FETCH_HEAD")==start, "子仓 main 已偏离总仓指针，先复核上游变动")
    kinds={"textures":(".png",".png.mcmeta"),"models":(".json",),"blockstates":(".json",),
           "lang":(".json",),"particles":(".json",),"sounds":(".ogg",),"player_animations":(".json",)}
    for status, f in zip(raw[::2],raw[1::2]):
        prefix="src/main/resources/assets/"+ids[n]+"/"
        require(status in ("A","M") and f.startswith(prefix), "拒绝路径或删除 "+f)
        sub=f[len(prefix):]
        require(re.fullmatch("[a-z0-9_./-]+",sub) and not any(k.startswith(".") for k in sub.split("/")),f)
        require(sub=="sounds.json" or ("/" in sub and sub.endswith(kinds.get(sub.split("/")[0],()))),
                "此路径不在常规资源清单 "+f)
        require(git(p,"ls-files","-s","--",f).startswith("100644 "), "拒绝链接或可执行文件")
        data=sp.check_output(["git","-C",str(p),"show",":"+f])
        require(bool(data), "空文件 "+f)
        if f.endswith((".json",".mcmeta")):
            json.loads(data.decode("utf8"))
        elif f.endswith(".png"):
            require(data.startswith(b"\x89PNG\r\n\x1a\n"),f)
        else:
            require(data.startswith(b"OggS"),f)
        print(status,f,len(data))
    print("资源范围检查通过，仍需实际审图、权利核对与构建。未提交或推送。")

if args.action in ("sync", "start"):
    sync()
origin(root,base)
modules()
for n in ids:
    origin(root/n,base+"-"+n)
    print(n,git(root/n,"rev-parse","--short","HEAD"),git(root/n,"branch","--show-current") or "detached")
if args.action in ("sync","build","play"):
    gradle("exportPlayableMods","exportMinimumMods")
    run(root,sys.executable,"verify.py")
    print("工作区", root, "\n全联动",core/"build/mods_all_needed","\n最低",core/"build/mods_minimum")
    if args.action=="play":
        gradle(":rescue:runClient")
elif args.action=="status":
    for p in [root]+[root/n for n in ids]:
        print(p,git(p,"status","--short","--branch"))
elif args.action in ("start","check"):
    n=args.module
    require(n in ids,"请指定模块")
    p=root/n
    if args.action=="start":
        require(re.fullmatch(r"[a-z0-9][a-z0-9_-]*",args.topic or ""),"主题须用小写英文、数字、横线或下划线")
        clean(p)
        require(not git(p,"branch","--show-current") and git(p,"rev-parse","HEAD")==pin(n),"请先保护现有工作分支")
        run(p,"git","switch","-c","codex/"+args.topic)
    else:
        audit(p,n)
```

<!-- 交接文件结束 -->
