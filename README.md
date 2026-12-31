# 潮汐守望者 · 个人账号档案

71级｜iOS 国际服｜基准 V2.0（英雄更新 2027-01-01；等级更新 2026-12-25；部分副本已更新；其余基线 2026-12-13）

本仓库用于跨会话维护个人游戏资料。当前基准含84条英雄记录（51传说、33史诗）、48名确认六星、33名确认五星、48名60级、33条50级、1名1级、1名40级（四星弗拉多夫）、41名满技能、40名未满技能、3名技能未知、16条当前专属记录（新增4条强化等级未知）。派洛斯一星1级，迈卡已出售。

## 快速入口

**[★ 我的账号手册：账号与攻略速查](ACCOUNT.md)** — 日常查看账号、培养、阵容、装备、抽卡和全部英雄速查。

**[账号总览](docs/00-overview.md) · [英雄中英文检索](docs/22-hero-index.md) · [新会话恢复](docs/23-session-handoff.md) · [维护与验收](docs/24-maintenance-and-acceptance.md)**

V2.0 为现有数据整合版，旧会话、个体机制及实战数据仍有缺口。日常优先读取总览和相关 JSON，不必重新提供全量英雄。

## 资料索引

| 文件 | 用途 |
| --- | --- |
| [账号与副本](docs/01-account.md) | 账号进度与历史快照 |
| [英雄名录](docs/02-heroes.md) | 星级、等级、觉醒、技能、专属 |
| [职业与阵营](docs/03-roles-factions.md) | 职业、阵营、领主 |
| [神器库存](docs/04-artifacts.md) | 专属与历史库存 |
| [阵容](docs/05-lineups.md) | 11套首测编队、10个阵营候选 |
| [培养计划](docs/06-development.md) | 资源投入优先级 |
| [装备管理](docs/07-equipment.md) | 筛选与装备记录 |
| [实际装备面板](docs/25-equipment-panels.md) | 17名英雄的战力、属性与强化快照 |
| [待核验](docs/08-verification.md) | 数据缺口与限制 |
| [覆盖审计](docs/09-coverage.md) | 数据覆盖情况 |
| [实战复盘](docs/10-battle-log.md) | 区分候选与实际测试 |
| [来源与证据](docs/11-sources.md) | 机制核对、证据分级 |
| [增量维护](docs/12-update-workflow.md) | 只记录变化字段 |
| [英雄专项档案](docs/13-hero-profiles.md) | 英文名、机制、培养和神器 |
| [装备配置](docs/14-gear-builds.md) | 装备与属性模板 |
| [专项待核验](docs/15-profile-backlog.md) | 机制核验与资料来源 |
| [副本专项攻略](docs/16-raid-progression.md) | 神器、普通装备、地下城 |
| [其他玩法专项](docs/17-guild-faction-arena.md) | 公会、阵营试炼、竞技场 |
| [培养推进任务](docs/18-training-roadmap.md) | 6项按条件执行任务 |
| [阵容 JSON](data/lineup-plans.json) / [任务 JSON](data/training-plan.json) | 结构化推荐、候选及验收 |
| [机制短板](docs/19-roster-gaps.md) | 8项账号能力缺口与现有替代 |
| [抽卡目标](docs/20-recruitment-targets.md) | 13名条件式关注候选 |
| [召唤与觉醒决策](docs/21-summon-awakening-policy.md) | 材料投入及保底核验原则 |
| [机制 JSON](data/mechanism-gaps.json) / [目标 JSON](data/recruitment-targets.json) | 独立候选数据 |
| [英雄专项 JSON](data/hero-profiles.json) | 77条对应档案 |
| [特色机制与账号排名](data/hero-features.json) | 特殊技能、专属、觉醒及评分依据 |
| [阵营评分](data/faction-scores.json) | 核心、储备、职业与领主评分 |
| [专项统计](data/profile-summary.json) | 核验覆盖 |
| [账号 JSON](data/account.json) | 账号及副本结构化快照 |
| [英雄 CSV](data/heroes.csv) / [JSON](data/heroes.json) | 可编程数据 |
| [自动统计](data/summary.json) | 汇总 |
| [维护指令](AGENTS.md) / [更新日志](CHANGELOG.md) | 持续维护 |
| [校验脚本](scripts/validate.py) | 自动核对数据 |

## 使用

新会话直接读取本仓库，按最新用户确认更新数据；不要重复询问已确认字段。当前仓库公开，请勿记录登录信息、密码、账号标识、令牌或其他私人资料。84名英雄中83名星级、等级已确认，伊欧沃待确认；81名技能已确认，玛格达、尤诺米娅、伊欧沃技能待确认；原76名觉醒已确认，厄铎安、玛格达、尤诺米娅及四名绿野仙踪英雄及伊欧沃觉醒待确认；已记录的专属强化无旧值标记。旧会话未完整恢复，真正未知的装备、机制和库存继续保留。

更新源 JSON 后运行 `python scripts/rebuild.py` 自动生成8份派生视图，再运行 `python scripts/rebuild.py --check` 和 `python scripts/validate.py`。本地搜索：`python scripts/search_heroes.py Wukong`（也可输入中文、职业或阵营）。原始 Word 快照暂保留于本地资料包，仓库内以结构化数据为准。

名称维护：当前77条英雄记录采用公开资料高置信英文映射；后续主动核对中英文名称，不要求用户确认公开图鉴。

[账号实战提升攻略](docs/26-advancement-strategy.md)：当前突破路线、四个重点关卡、配装目标及执行顺序。

[装备副本Ⅲ第22关专项](docs/27-gear-raid-3-stage-22.md)：费用预算、波次、领主覆盖、配装与失败诊断。

[装备副本Ⅰ第22关专项](docs/28-gear-raid-1-stage-22.md)：禁疗、聚怪易伤、跨波次对空、配装及费用预算。

[装备副本Ⅱ第22关专项](docs/29-gear-raid-2-stage-22.md)：沙暴、物理减伤、两种开局、撤退与配装。

[神器材料副本第23关专项](docs/30-artifact-material-raid-stage-23.md)：破盾、地面对空、爆炸与毒素、保护循环及配装。

[装备地下城Ⅰ第7关专项](docs/31-gear-dungeon-1-stage-7.md)：独立词条、攻击吸血、26组刷新、魔法阵容与配装。

[装备地下城Ⅱ第7关专项](docs/32-gear-dungeon-2-stage-7.md)：双属性分身、死亡爆炸、站场保护及费用预算。

[装备地下城Ⅲ第7关专项](docs/33-gear-dungeon-3-stage-7.md)：护盾、净化、免伤驱散及五波应对。
