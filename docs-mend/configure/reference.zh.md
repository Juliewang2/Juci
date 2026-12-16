# 配置项参考

所有配置项都在 `agent.`（或 `model.`）之下。默认值是代码里的默认值；标着 **Juci** 的，是 `mend` 的本机配置
改过的值。

## agent 与界面

| 配置项 | 默认 | 含义 |
|---|---|---|
| `mode` | `confirm` | `confirm` 执行前询问，`yolo` 不询问（`-y`、`/y`） |
| `whitelist_actions` | `[]` | 永远不询问的命令（正则表达式） |
| `confirm_exit` | `true` | 完成后询问是否接新任务（`--exit-immediately` 关闭） |
| `output_lines` | `12` | 每条命令显示的输出行数；模型能看到全部 |
| `ascii` | 自动 | 使用纯 ASCII 图案和转动符号（`--ascii`） |
| `cost_limit` | `3` | 美元；`0` 表示不限（`-l`） |
| `step_limit` | `0` | 模型调用次数；`0` 表示不限 |

## docs

| 配置项 | 默认 | 含义 |
|---|---|---|
| `docs.enabled` | `false`（**Juci**：`true`） | 文档库 |
| `docs.dir` | `~/.config/mend/docs` | 每个库一个子文件夹 |
| `docs.chunk_chars` | `1500` | 更长的段落在空行处切开 |
| `docs.max_results` | `5` | 每次检索返回的段落数 |
| `docs.result_chars` | `900` | 每段显示的字符数 |

## mcp

| 配置项 | 默认 | 含义 |
|---|---|---|
| `mcp.enabled` | `false`（**Juci**：`true`） | `search_online`、`mcp_tools`、`mcp_call` |
| `mcp.servers` | `context7` | 名称 → `url` 与 `headers` |
| `mcp.docs_server` | `context7` | `search_online` 背后的服务 |
| `mcp.max_chars` | `6000` | 交给模型的回答最大长度 |
| `mcp.timeout` | `60` | 每次调用的秒数，含连接 |

## todo、tools

| 配置项 | 默认 | 含义 |
|---|---|---|
| `todo.enabled` | `false`（**Juci**：`true`） | `todo` 命令 |
| `tools.enabled` | `false`（**Juci**：`true`） | `view`、`py_outline`、`find_def`、`find_refs` |
| `tools.bin_dir` | `/usr/local/bin`（**Juci**：`~/.local/share/mend/bin`） | 命令装在哪里；必须在 `PATH` 上 |
| `tools.lib_dir` | `/opt/miniplus`（**Juci**：`~/.local/share/mend`） | 脚本装在哪里 |

## spill、compact

| 配置项 | 默认 | 含义 |
|---|---|---|
| `spill.enabled` | `false`（**Juci**：`true`） | 长输出存进文件 |
| `spill.threshold` | `10000` | 超过这个字符数就存文件 |
| `spill.head` / `spill.tail` | `3000` / `3000` | 留在对话里的字符数 |
| `spill.max_saved_chars` | `1000000` | 存进文件的字符数 |
| `spill.dir` | `/tmp/outputs`（**Juci**：`/tmp/mend-outputs`） | 文件存在哪里 |
| `compact.enabled` | `false`（**Juci**：`true`） | 总结早期步骤 |
| `compact.trigger_tokens` | `40000` | 触发总结的请求大小 |
| `compact.keep_recent_steps` | `10` | 始终完整保留的步数 |
| `compact.summarizer_kwargs` | `{}` | 例如 `{model_name: ...}`，用更便宜的模型来总结 |

## hooks

| 配置项 | 默认 | 含义 |
|---|---|---|
| `hooks.enabled` | `false`（**Juci**：`true`） | 运行 hooks |
| `hooks.handlers` | `block_dangerous`、`syntax_check`、`check_submission`（**Juci**：`syntax_check`） | `{event, function, kwargs}` 列表 |

## hints、rag、subagent

| 配置项 | 默认 | 含义 |
|---|---|---|
| `hints.enabled` | `false` | 从任务文本提取线索 |
| `hints.max_symbols` / `max_defs` / `max_path_matches` | `10` / `3` / `3` | 线索数量的限制 |
| `rag.commands` | `false` | `rag_search`、`rag_symbol`、`repo_map` |
| `rag.inject` | `false` | 把相关文件附在任务后面 |
| `rag.inject_files` / `chunks_per_file` | `5` / `3` | 附加列表的大小 |
| `rag.max_results` | `10` | 每次 `rag_search` 的结果数 |
| `rag.retrieval.sources` | `[bm25, symbol, hints]` | 加上 `vector` 使用向量检索（没有 GPU 时很慢） |
| `subagent.enabled` | `false` | `subagent explore` / `review` |
| `subagent.step_limit` / `cost_limit` | `30` / `0.5` | 每位助手的上限 |
