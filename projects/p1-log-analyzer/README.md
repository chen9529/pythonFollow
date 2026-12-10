# 项目 1：Spring Boot 访问日志分析器

## 目标

把一份访问日志变成一份可读的性能报告：哪些接口慢、错误率高不高、慢在哪。

## 日志格式

```
2026-12-01 09:12:33.412 INFO  [http-nio-8080-exec-1] GET /api/user/1001 200 35
```

字段：`日期 时间` `级别` `[线程]` `方法` `路径` `状态码` `耗时(ms)`

`sample_access.log` 里故意混了 1 行脏数据（`WARNING: log chunk truncated...`），用来练异常处理。

## 运行

```bash
python main.py --file sample_access.log
python main.py --file sample_access.log --top 10 --slow-ms 300
python main.py --file sample_access.log --format json
```

## 验收参考值

用自带的 `sample_access.log` 跑，应该得到：

| 指标 | 值 |
|---|---|
| 总行数 | 44 |
| 有效行 | 43 |
| 脏数据 | 1 |
| 200 | 34 次 |
| 201 | 3 次 |
| 401 | 1 次 |
| 404 | 3 次 |
| 500 | 2 次 |
| 整体 P95 | 2310 ms |
| 最大耗时 | 3120 ms |
| 平均耗时 | 419 ms |

接口维度（按 P95 降序，前几名）：

| 路径 | 次数 | 平均(ms) | 最大(ms) | P95(ms) |
|---|---|---|---|---|
| /api/order/list | 6 | 2124.8 | 3120 | 3120 |
| /api/product/{id} | 6 | 160.0 | 745 | 745 |
| /api/order | 3 | 378.3 | 405 | 405 |
| /api/order/{id} | 6 | 162.7 | 219 | 219 |
| /api/login | 4 | 115.0 | 128 | 128 |
| /api/product/list | 5 | 83.0 | 92 | 92 |
| /api/user/{id} | 13 | 101.7 | 892 | 44 |

> 注意最后一行：`/api/user/{id}` 平均 101ms、P95 只有 44ms，但有一次 892ms 的失败请求被平均值盖住了。这就是为什么做性能分析要看 P95 和最大值，不能只看平均。

## 分版本推进

- **v0**：能读文件、打印总行数 → 现在就能跑
- **v1**：`parse_line` 解析，脏数据返回 None 并计数
- **v2**：`normalize_path` 归一化路径 + 状态码统计
- **v3**：平均值、最大值、P95 + 排序输出
- **v4**：命令行参数、JSON/CSV 输出、logging
- **v5**：拆文件、写 pytest、补文档

## v5 建议的目录结构

```
p1-log-analyzer/
├── main.py            # 入口，只负责解析参数和调度
├── parser.py          # read_lines / parse_line / normalize_path
├── stats.py           # analyze / percentile
├── report.py          # render_table / render_json / render_csv
├── tests/
│   ├── test_parser.py
│   └── test_stats.py
├── sample_access.log
└── README.md
```

## pytest 用例建议

1. `parse_line` 解析正常行，字段值正确
2. `parse_line` 遇到脏数据返回 None
3. `normalize_path('/api/user/1001') == '/api/user/{id}'`
4. `percentile([1,2,3,4,5], 95)` 结果符合预期
5. `analyze` 跑样例文件，返回的 total/valid/invalid 分别是 44/43/1

## 加分项

- 按分钟聚合，输出 QPS 峰值
- 统计错误率（4xx+5xx 占比）
- 生成 HTML 报表
- 支持多个日志文件合并分析（`--file a.log b.log`）