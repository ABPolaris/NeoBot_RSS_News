# Changelog

<!-- qegg:release 0.3.1 -->
## v0.3.1 - 2026-12-18

### Bug Fixes

- [`c6c5517`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/c6c55176bc8de12931093b45a0acae01daef1e2a): 修复发布 0.3.0 时插件运行版本号未同步，导致重载失败的问题。

**Full Changelog**: https://github.com/ABPolaris/NeoBot_RSS_News/compare/v0.3.0...v0.3.1
<!-- qegg:release:end -->

<!-- qegg:release 0.3.0 -->
## v0.3.0 - 2026-12-18

### Features

- [`4617816`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/4617816e861ab5c083752bc8667cee1434abdf28): 改为指令驱动的按需拉取与私聊发送
- [`ba55871`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/ba55871a1f1929c7f49126c84e7f3fc0a3ebba39): NeoBot_RSS_News 改为指令驱动的按需拉取与私聊发送：新增 /RSS新闻、/所有RSS新闻、/RSS列表、/设置昵称，取消定时发送、发送格式、接收者与已发送表，订阅增加唯一简称。
- [`a26b14d`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/a26b14d1afd1e60572fceb9f6217b8902f1785ad): 订阅名称增加唯一约束并禁止空白：v3 迁移会去掉历史名称中的空白、重名追加 `-2`/`-3`，新建和改名也会统一校验。
- [`475a741`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/475a741c1a80d20f0e6a5d790a51bb3ae4b67345): 三个新闻指令的消息都以“我从订阅全称看到这样的文章：”开头，超过 3950 字时改为截断并加省略号。
- [`fc25c82`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/fc25c827fa324a7a5cdd0999c0a4af9ab55deab1): 新增 `/随机RSS新闻`：按需拉取后随机发送一篇缓存文章，可指定一个订阅。

### Bug Fixes

- [`a26b14d`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/a26b14d1afd1e60572fceb9f6217b8902f1785ad): 拉取失败、超时或取消时不再更新 `pull_at`，下一次请求会重新尝试拉取。
- [`a26b14d`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/a26b14d1afd1e60572fceb9f6217b8902f1785ad): `/随机RSS新闻` 改为仅私聊可用，群聊统一回复“新闻仅支持在私聊中查看。”。

### Chores

- [`a26b14d`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/a26b14d1afd1e60572fceb9f6217b8902f1785ad): 修复 PR 门禁脚本的 lint 问题，让 QuailEgg 的 release 发布 PR 豁免人工评审门禁，并让发布工作流跳过依赖宿主测试环境的 verify。
- [`099488f`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/099488fe4736eb225ca62a029fed4ac763bb90fb): 加入qegg的changelog
- [`bee7999`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/bee799979f6780f28dbf04720b53ed8fa27dabb2): 修改版本号演进，适配QuailEgg
- [`7371142`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/7371142e4fec6a872312463f44e0b515644aa06f): "所有RSS新闻"的每条消息添加开头

**Full Changelog**: https://github.com/ABPolaris/NeoBot_RSS_News/compare/v0.2.0...v0.3.0
<!-- qegg:release:end -->

<!-- qegg:release 0.3.0-a1 -->
## v0.3.0-a1 - 2026-11-13

### Features

- [`4617816`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/4617816e861ab5c083752bc8667cee1434abdf28): 改为指令驱动的按需拉取与私聊发送
- [`ba55871`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/ba55871a1f1929c7f49126c84e7f3fc0a3ebba39): NeoBot_RSS_News 改为指令驱动的按需拉取与私聊发送：新增 /RSS新闻、/所有RSS新闻、/RSS列表、/设置昵称，取消定时发送、发送格式、接收者与已发送表，订阅增加唯一简称。

### Chores

- [`bee7999`](https://github.com/ABPolaris/NeoBot_RSS_News/commit/bee799979f6780f28dbf04720b53ed8fa27dabb2): 修改版本号演进，适配QuailEgg
<!-- qegg:release:end -->
