# 项目治理 / Project governance

[中文](#中文) · [English](#english)

## 中文

本章程约定公开仓库的协作方式。目标是让任何人都能理解、验证、迁移和独立维护公共成果。文中的复核与继任安排是治理目标，实际权限以可核验记录为准。

### 权利与退出

- 贡献者保留自己作品的著作权。提交原创代码或项目文档时，贡献者同意按仓库的 MIT 许可证授权，并确认有权这样做。保留版权与许可声明。
- 数据、媒体、商标和第三方材料须分别注明来源、许可和允许用途。权利未明确前，先排除相关材料。参与项目不代表同意公开个人资料、私下沟通或未发表作品。
- 任何人可以停止参与。退出时移交未完事项，撤销个人权限。收到移除请求后，维护者应停止不再获准的后续使用，清理可控副本，并说明历史版本和他人副本的限制。已经合法授予的 MIT 权利继续有效。

### 决策与发布

1. 在公开提案中写清问题、受益者、风险、替代方案和回退方法。日常修正可在变更记录中直接说明。涉及接口不兼容、治理、许可或维护权限的变更，至少开放七天讨论。
2. 维护者记录理由、异议、复核意见和最终决定。利益相关者披露冲突并回避有关审批。重大变更以两名独立且无利益冲突的复核人同意为目标。复核不足或争议未决时保留草案。
3. 未经人工复核，不发布。发布前核对权利、敏感信息、重复投放、测试证据和恢复步骤。公开版本说明列出变更、兼容性和迁移路径。破坏兼容性的变更升主版本，兼容新增升次版本，兼容修正升补丁版本。紧急风险可先暂停分发或回退到已审版本，并记录原因。

### 自治与互联

社区可依许可证独立分叉，自定名称、维护者、规则与发布节奏。互联须双方自愿，事先约定交换范围、格式版本、授权、来源标记、去重和断开方式。默认不转发内容或委托发布。遇到冒名、骚扰、垃圾投放或未经许可的转载时，先暂停受影响的交换，保留最少必要证据，允许提出异议和独立复核。

### 继任与分歧

目标是让至少两名独立维护者能分别验证恢复流程。交接时公开职责与版本依据，分开管理凭据，先在隔离环境中验证恢复，随后按最小权限完成交接并撤销旧权限。

维护者失联时，先记录两次相隔至少七天的联络尝试。首次尝试满三十天仍无回应，可公开提出继任人选并依重大变更程序复核。只有具备合法管理权限的人才能移交原仓库。若始终无法交接或意见无法调和，社区可从最后可验证版本建立独立分支，保留来源与许可，说明差异及迁移选择，避免冒称原项目或代替用户迁移。

## English

This charter guides work in the public repository. Its purpose is to keep shared work understandable, verifiable, portable and maintainable by others. Review and succession arrangements are goals. Verify current authority against documented grants.

### Rights and exit

- Contributors retain copyright in their work. By submitting original code or project documentation, contributors agree to license it under the repository’s MIT license and confirm their authority to do so. Preserve copyright and license notices.
- Document the source, license and permitted uses of data, media, marks and third-party material separately. Exclude material with unclear rights. Participation grants no consent to disclose personal information, private communications or unpublished work.
- Anyone may leave. Hand over open work and revoke individual access. On a removal request, maintainers should stop any further use that lacks permission, clean up copies they control and explain the limits of changing past releases and independent copies. Valid MIT grants remain in effect.

### Decisions and releases

1. Describe the problem, beneficiaries, risks, alternatives and rollback plan in a public proposal. Routine fixes may use the change record. Allow at least seven days of discussion for breaking changes or changes to governance, licensing or maintainer access.
2. Record the rationale, objections, reviews and decision. Disclose conflicts and recuse yourself from affected approvals. Aim for two independent, unconflicted approvals on major changes. Keep proposals in draft while review is insufficient or disputes remain open.
3. Require human review before publication. Check rights, sensitive information, duplicate distribution, test evidence and recovery steps. Release notes should explain changes, compatibility and migration. Increment the major version for breaking changes, minor for compatible additions and patch for compatible fixes. In an emergency, pause distribution or roll back to a reviewed release and record why.

### Autonomy and exchange

Communities may fork under the license and choose their own names, maintainers, rules and release cycles. Connect by mutual agreement on scope, format versions, permissions, provenance, deduplication and disconnection. Forwarding and delegated publishing are opt-in. For impersonation, harassment, spam or unauthorized redistribution, pause affected exchanges, retain minimal evidence and allow objections and independent review.

### Succession and disagreement

Aim for at least two independent maintainers who can each verify recovery. Document responsibilities and release provenance publicly. Keep credentials separate, verify recovery in isolation, transfer only necessary permissions and revoke superseded access.

If a maintainer becomes unreachable, document two contact attempts at least seven days apart. After thirty days without a reply from the first attempt, propose a successor publicly and follow the major-change review process. Only authorized administrators may transfer the original repository. If transfer remains impossible or disagreement persists, the community may fork from the last verifiable release. Preserve attribution and licenses, explain differences and migration choices, distinguish the fork clearly and let users choose whether to migrate.
