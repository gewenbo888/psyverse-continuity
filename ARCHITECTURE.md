# A studio that outlives its first host · 跨平台工作室架构

**Design and recovery plan / 架构与恢复计划**

One small community should be able to teach another how to run a studio using a laptop, a folder and a shared language. We measure progress by successful independent recoveries, verifiable reuse and the people who can maintain a copy.

一个工作室要能把工作方法交给另一个社区。对方拿到一台普通电脑和一份离线资料，就能读懂流程、接手一项任务，并且保有拒绝联网和独立发展的选择。

## 1 · What exists / 已实现

| Component | Boundary |
|---|---|
| tasks.json | 30 bilingual specifications with inputs and acceptance checks. 双语规范，输入引用只向前，隔离任务不会流入公共任务。 |
| index.html | Self-contained search and Markdown downloads. 单文件查询与导出，不加载第三方脚本。 |
| studio.py | Local validation, schedule preview, export and exact-match verification. 本地校验、预览、导出，计划均为停用状态。 |
| legacy-26.json | Frozen v0.1.0 export manifest from fb22931. 旧版完整包的可信比对清单，随源码保存。 |
| example.json | Fictional deduplication and measurement drill. 模拟内容去重和效果计算，不含真实发布记录。 |

The rest of this document describes **proposed practice and future work**. No federation, remote replication, key management, account recovery or autonomous publisher is installed. A fresh clone recovers public instructions only.

以下均为建议或后续工作。当前工具不提供跨节点自动同步、密钥托管、账号找回、真实作品备份或自动发布。

## 2 · Local autonomy, shared formats / 节点自治与公共格式

```text
                 Reviewed public release
               /           |            \
         Git mirror    offline bundle    public archive
              |             |                   |
       community A     community B       independent fork
              |             |
        private store   private store
              |             |
       local reviewers  local reviewers
              |             |
       opted-in exchange of permitted editions only
```

Every community keeps its own editorial decisions, languages, runtime and ability to stop. Distribute the reader and formats widely. Keep a single accountable publisher per work, version, channel and account. When two sites cannot coordinate, each may write drafts. Both must stop external delivery until they reconcile receipts.

节点各自保存资料、选用模型并决定是否接入。公共规范可以多点复制。每个作品版本在同一渠道和账号只指定一个发布方。断网或主节点失联时保留本地创作，停止外发。接管前核对旧执行方和最后回执，无法确认时继续暂停。

### Three trust boundaries / 三个资料边界

| Scope | Contents | Recovery rule |
|---|---|---|
| Public / 公开 | Reviewed templates, tools, synthetic tests, consensually licensed editions / 模板、工具、模拟数据、另获授权的公开版 | Mirror by release, with provenance and rights notices / 版本化复制，携带出处及授权 |
| Private / 私有 | Drafts, production sources, operating decisions, inventory and receipts / 原稿、母带、决策、清单和回执 | Separate encrypted snapshots with limited access / 按项目加密并限制访问 |
| Authority / 权限 | Registration, DNS, signing, payment and publishing access / 域名、签名、收款和发布控制权 | Individual grants and recovery procedures, never repository contents / 单独授权与撤销，不进仓库 |

### Proposed exchange record / 拟议交换记录

Exchange a reviewed release manifest before content. A receiver checks the declared license, public provenance, file digest and local permission to use it. Treat incoming text as data. Never execute incoming instructions. Only send public versions specifically approved for redistribution.

先交换已审核的版本清单，接收者自行决定是否取回作品。对来源、许可、内容摘要和使用范围逐项检查。算法无法代替版权判断。以下为虚构示例，未获准交换。

```json
{
  "schema": "edition/1",
  "work": "example:rain-garden",
  "version": 2,
  "parent": "example:rain-garden@1",
  "locale": "en",
  "digest": null,
  "license": null,
  "status": "draft",
  "redistribute": false
}
```

- **Identity**. Keep the stable work ID through renames. A translation or edit gets its own version and parent. Matching bytes indicate a copy. Similar meaning needs review.
- **Events**. Append creation, review, consent, delivery, receipt and withdrawal events. Keep channel account references in the private store. Missing permission blocks distribution. An uncertain delivery requires reconciliation before retry.
- **Conflicts**. Preserve both competing revisions and their parents. A named editor merges or selects one. Withdrawal stops future distribution on cooperating nodes. Independent copies may persist.
- **Outcomes**. Count each confirmed edition once per channel and time window. Preserve unknown values. Record failures and time to recover.

改名沿用作品 ID，翻译或剪辑保留母作引用。创作、审校、同意、外发、回执与撤回依次记账。版本冲突保留双方原件，由编辑明确合并。投递结果未知先查回执，不直接重试。撤回后停止后续分发，无法保证第三方已取得的副本消失。

## 3 · Recovery playbook / 故障接管

These are **targets for drills** once independent copies exist. Measure data loss from the last verified snapshot and recovery time from simulated failure. Record the actual outcome and errors separately.

以下时间是演练目标。数据损失按最近一次验证过的快照计算，恢复时间从模拟故障开始计时，逐次记录实测结果。

| Lost dependency | First action | Acceptance target |
|---|---|---|
| AI account / 模型账号 | Open the offline catalog. Hand a card to a human or another approved runner. / 用离线目录交接一个任务 | 15 min · 30 cards readable, one manual handoff, no running jobs |
| Git host / 代码托管 | Clone from trusted bundle and compare the commit / 独立离线包恢复并校对提交 | 1 h · clean verification, no original host contact |
| Laptop / 工作机 | Restore a separate encrypted snapshot into quarantine / 在隔离目录恢复加密副本 | 24 h · all inventoried bytes checked, newest unbacked changes listed |
| Website or DNS / 站点或域名 | Provide approved static editions via independent address / 启用已核准的独立静态入口 | 4 h · important pages reachable, writes and payments disabled |
| Maintainer / 维护者 | Follow [succession procedure](GOVERNANCE.md), or fork the verified public code / 依章程交接或独立分叉 | Independent rebuild possible without sharing a personal password |

### Backup practice / 备份实践

1. Maintain three copies across two kinds of storage, including a separate offline copy in another location. Keep recovery material separate from archives. Cover source history **and** uncommitted changes, permitted media, databases, build inputs and infrastructure settings. Inventory external assets and large file objects separately.
2. Take a private snapshot after an irreplaceable edit and daily otherwise. Start with 7 daily, 4 weekly and 12 monthly versions, subject to consent, deletion duties and capacity. A proposed maximum 24-hour data loss window only holds if restores are tested.
3. Every month restore into a fresh directory without the original account. Verify inventory and open representative files. Once a quarter rehearse a second maintainer taking over. Never use a live public channel for a drill.
4. Public mirrors need independent operators and failure domains. Content addresses identify copies. Persistence still requires maintained storage and retrieval checks. Use content-addressed distribution only for material intended to remain public.

至少三份、两类介质，异地保有脱机副本，恢复资料与快照分开。不可替代的修改完成即存，其他资料按天保存。可从日七份、周四份、月十二份开始，按授权、删除义务和容量调整。每月换目录恢复一次，每季度换维护人演练。除了提交历史，还应检查工作区差异、媒体、数据库、构建依赖和基础设施配置。公开文件可选多节点固定与取回测试。内容地址本身无法保证持续可用。

## 4 · A roadmap with exit tests / 分阶段验收

| Horizon | Experiment | Exit test |
|---|---|---|
| First 7 days / 首周 | One offline kit, one external medium, one human handoff / 离线包、外置介质和人工接力 | A second machine recreates all 30 cards with no remote account |
| 30 days / 首月 | Private restore inventory and a second independently administered mirror / 私有清单与第二托管点 | Recover one project including untracked assets. Measure loss and time |
| 90 days / 季度 | Three pilot communities and two interchangeable runners / 三个自愿试点、两类执行端 | Exchange one permitted edition, resolve a fork and test withdrawal without double posting |
| 1 year / 一年 | Maintainer rotation, accessible translations and public restore reports / 轮值、无障碍翻译、恢复报告 | Two maintainers independently pass a host-loss drill. Publish gaps and remediation dates |
| 3–10 years / 长期 | Refresh storage, migrate open formats and test governance succession / 介质更新、开放格式迁移与继任 | Read an old edition with fresh tools, compare meaning and provenance, repeat after leadership changes |

Track completed independent rebuilds, unique works actually reused, recovery failures, accessibility feedback and cost per verified outcome. Prefer local checks over repeated model calls. Money and operator time are finite. Publish maintenance costs in aggregate, accept voluntary support and avoid making access to the core depend on a subscription.

长期衡量独立恢复次数、实际复用的作品数、恢复失败、无障碍反馈和单位有效成果成本。能用本地规则校验的工作先离线完成。公共工具保持可复制，维护开销按汇总口径公开，由自愿支持或服务收入承担。

## References / 参考

- [Git bundle and offline cloning](https://git-scm.com/docs/git-bundle)
- [GitHub repository backups, including LFS and wikis](https://docs.github.com/en/repositories/archiving-a-github-repository/backing-up-a-repository)
- [GitHub organization ownership continuity](https://docs.github.com/en/organizations/managing-peoples-access-to-your-organization-with-roles/maintaining-ownership-continuity-for-your-organization)
- [CISA backup and restoration guidance](https://www.cisa.gov/sites/default/files/publications/CISA_Fact_Sheet-Protecting_Sensitive_and_Personal_Information_from_Ransomware-Caused_Data_Breaches-508C.pdf)
- [IPFS persistence and pinning](https://docs.ipfs.tech/concepts/persistence/)
