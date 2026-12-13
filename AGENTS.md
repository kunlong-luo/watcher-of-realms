# 账号档案维护规则

1. 开始任务先读取 README、data/heroes.json 及相关 docs。
2. 新的用户明确确认覆盖旧记录；不要推测未知字段。星级、英雄等级、觉醒、技能独立维护。
3. `—` 为未知，`*` 为历史记录，`基本满` 不计为明确满技能。
4. 修改英雄数据时同步 CSV/JSON、英雄文档与统计，并追加 CHANGELOG。
5. 双阵营分开计数；疑似重复译名保留至用户确认。
6. 推荐阵容与真实通关阵容分开。未经实测不得声称通关。
7. 不新增消耗资源余额模块；公开仓库不记录密码、令牌、账号标识等私人资料。
8. 不需要反复询问档案中已确认的信息。
9. 原始 Word 仅用于追溯；后续以最新结构化数据及更新日志为准。
10. 更新后运行 python scripts/validate.py，核对变更并提交 GitHub。

11. 依据 docs/11-sources.md 区分用户确认、历史与公开图鉴；禁止把公开英雄图鉴当作账号持有证据。
12. 领主席位不等于可部署英雄；地形限制、实测通关与候选分开记录。新尝试写入 docs/10-battle-log.md。
13. 依据 docs/12-update-workflow.md 进行增量更新；同步 data/account.json 与账号进度。

14. data/hero-profiles.json 只补充公开英雄资料与建议，不能覆盖 data/heroes.json 的个人拥有及练度。保持逐条对应；英文映射冲突先标注，禁止猜测合并。
15. 装备模板不等于英雄真实倍率或唯一最优解；明确区分个体来源和通用建议。新增或删除英雄时同步专项档案与专项统计。

16. V1.6 起以 data/lineup-plans.json 管理副本候选及验收条件，以 data/training-plan.json 管理待执行建议；所有英雄名称必须引用主名录。领主名单必须是档案中的领主候选，实际阵营和部署规则仍需核对。
17. 候选池不可当成固定上阵阵容或已通关记录；按地图、费用、队伍上限、形态和伤害类型过滤。只在用户反馈实测结果后更新实际进度。

18. 外部英雄关注目标只写入 data/recruitment-targets.json；未记录拥有不等于确认没有，可能已拥有的译名冲突单独标记。用户确认拥有后才修改主名录及实际阵容。
19. 召唤优先级为条件式建议，禁止编造实时卡池、保底进度、材料余额或觉醒收益；游戏内规则优先，先用现有英雄解决机制缺口。

20. V2.0 起以 docs/00-overview.md 与 docs/22-hero-index.md 为快速入口。账号进度以 account.json 为准，英雄培养以 heroes.json 为准，攻略与外部候选继续独立。
21. 生成文件不得手动修改；编辑源 JSON 后运行 python scripts/rebuild.py、python scripts/rebuild.py --check、python scripts/validate.py。未生成的专项文章需同步；无法执行时披露限制。
22. 新会话参考 docs/23-session-handoff.md；维护验收与已知缺口见 docs/24-maintenance-and-acceptance.md。不要为凑版本新增重复内容或猜测数据。
