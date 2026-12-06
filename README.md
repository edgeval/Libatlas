# Libatlas

## 库谱识别规则 v5

此分支把 [LibChecker-Rules 的 v4 数据](https://github.com/LibChecker/LibChecker-Rules/tree/f0facf63b20d076099a75bac514e77109223a1e8) 从 SQLite 和详情文件转换成 v5。上游数据标记为 51，库谱生成包的数据版本为 52。授权及原有署名见 [LICENSE](LICENSE)。

- [v5 发布清单](manifest.json) 记录版本、文件大小与 SHA-256。
- [Android v5 规则包](releases/52/android-v5.zip) 包含 `rules.db` 和 `metadata.json`。
- [v5 规则格式](docs/rules-v5-contract.md) 和 [迁移记录](docs/migration-input.json) 记录输入和校验方式。
- [新增规则核验](docs/rule-request-audit-2026-12-06.md) 记录候选规则、实际查到的版本和证据。

`libraries/` 是 v5 可编辑规则。校验使用 `python3 tools/rules.py check` 和 `python3 tools/audit_migration.py`。迁移时使用 `python3 tools/import_legacy.py`，输入为 v4 数据库、旧版详情和固定图标索引。

v5 清单使用 40 位源提交标识。此包的标识来自转换时的 Git SHA-1 源快照，GitHub 分支提交使用 SHA-256。可在 [源提交记录](docs/source-revision.txt) 查看快照的记录。
