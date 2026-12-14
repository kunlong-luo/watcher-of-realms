# 日常增量更新流程

无需重复提供全量英雄。提交变动字段即可，未提及的字段不改变。

示例（格式演示，并非实际变动）：

| 英雄 | 变更字段 | 旧值 | 新值 | 日期/依据 |
| --- | --- | --- | --- | --- |
| 某英雄 | 星级 | 5 | 6 | 用户本次明确确认 |
| 某英雄 | 技能 | 未满 | 满级 | 用户本次明确确认 |

## 更新检查

1. 读取 data/heroes.json 和相关玩法文档，核对别名。
2. 只更新用户明确变动的字段；保留原历史备注。
3. 同步 CSV、summary.json、英雄名录、职业阵营及覆盖审计。
4. 进度变化更新账号快照；推荐阵容更新 lineup-plans.json 的 recommended 字段及手册；实战结果单独写入实战日志。
5. 运行 python scripts/validate.py，再追加 CHANGELOG 并提交。
6. 验证远程 main；报告变更、未确认项及提交链接。

疑似同名：火箭枪/火尖枪、马尔丽/旧译名，须核实再合并。新增英雄不要直接套用其他英雄的觉醒或装备。禁止新增消耗资源余额模块。

## V2.0 自动生成

编辑主 JSON 后运行 `python scripts/rebuild.py`、`python scripts/rebuild.py --check`、`python scripts/validate.py`。手工同步未生成的专项文章和历史记录。详见 [维护验收](24-maintenance-and-acceptance.md)。新会话直接使用 [恢复指引](23-session-handoff.md)。
