# 跨会话快速恢复

新聊天不用重输英雄名单。直接提供 GitHub 仓库地址，或在「游戏」项目中引用本页。读取权限不可用时，使用最新本地资料，而不是猜测。

## 恢复指令（可复制）

读取 https://github.com/kunlong-luo/watcher-of-realms 的最新 main 分支。遵循 AGENTS.md，先读取 docs/00-overview.md、data/account.json 和 data/heroes.json，再按本次问题读取相关专项数据；对用户最新确认的变更执行增量更新、生成、校验并提交 GitHub。不要要求重新提供档案已有信息；不要恢复消耗资源余额模块；区分真实进度、历史记录和推荐方案。

## 按任务选择文件

| 问题 | 最少读取 |
| --- | --- |
| 账号现状 | [总览](00-overview.md)、[账号数据](../data/account.json) |
| 某英雄 | [索引](22-hero-index.md)、[主名录](../data/heroes.json)、[专项数据](../data/hero-profiles.json) |
| 神器/装备 | [神器库存](04-artifacts.md)、[装备筛选](07-equipment.md)、[装备模板](14-gear-builds.md) |
| 卡关或阵容 | [候选方案](../data/lineup-plans.json)、[实战日志](10-battle-log.md)、[培养任务](../data/training-plan.json) |
| 抽卡 | [机制缺口](../data/mechanism-gaps.json)、[外部候选](../data/recruitment-targets.json)、[召唤策略](21-summon-awakening-policy.md) |
| 更新 | [维护规范](../AGENTS.md)、[更新流程](12-update-workflow.md)、[验收](24-maintenance-and-acceptance.md) |

快速查询（本地克隆后）：`python scripts/search_heroes.py "Wukong"`、`python scripts/search_heroes.py "法师"`。

原始长会话未完整恢复；该仓库只保存目前已恢复的资料。不能以版本号或文件数量推断旧会话已全部归档。未来新信息只需要提供变化字段。

命名与技能：出现英文英雄名时同时提供主名录中文名；外部候选的未确认中文译名须标注待核。旧概略技能状态已经按用户确认迁移为满级。最新副本进度以 account.json 为准，不沿用已被覆盖的历史数值。

账号当前已记录公会BOSS、竞技场通常段位和九项阵营试炼明细；先读取 account.json，不再重复询问已确认进度。天空女王·爱莉希雅（Elysia）中文名已确认。

现有76名英雄的星级、等级、觉醒、技能状态均已确认；12条专属记录已取消历史标记。卡莉斯特（Calista）为已核正名称。其余待核仅限实际晋升、装备与神器库存、实战表现及公开图鉴映射等，不重复询问基础培养数据。

2026-12-14 名称复核：原16条候选英文映射已按公开图鉴交叉匹配，全部76条采用高置信映射。特薇拉对应Twyla（非Veyrathia），范海辛对应Dr. Van Helsing；中文统一特薇拉、罗莎莉娅、弋德莉尔、瓦蕾亚、塞雷菲娜。以后维护者主动核查中英文名称，不要求用户重复确认公开资料；高置信映射不是登录游戏确认。
