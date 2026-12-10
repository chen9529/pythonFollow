# Python 进阶 · AI 应用工程学习目录

这个目录是给你自己用的工作区，不是交作业用的。

## 目录结构

```
pythonFollow/
├── README.md                  本文件：怎么用这套资料
├── 00-学习计划.md              28 周详细计划，按周打勾
├── 01-资源清单.md              视频搜索词、官方文档、书籍
├── 02-项目说明.md              4 个项目的需求、分期、验收标准
├── exercises/                 基础补强期的练习题（留空让你自己写）
├── notes/                     你的笔记、踩坑记录，随便写
└── projects/
    ├── p1-log-analyzer/       Spring Boot 访问日志分析器（核心项目）
    ├── p2-data-report/        Excel/CSV 报表自动化（pandas 入门）
    ├── p3-llm-service/        LLM 网关服务（FastAPI）
    └── p4-rag-qa/             文档问答（RAG）
```

## 三条使用规则

1. **计划表只用来打勾，不用来焦虑。** 落后一周不用补，把后面内容压缩即可，别停。
2. **每个项目必须先自己写一版能跑的，再去看别人的实现。** 顺序反了就没有训练效果。
3. **卡住超过 40 分钟就记到 `notes/卡点.md` 里跳过**，周末统一解决。不要在一个问题上耗一晚上。

## 建议的 PyCharm 设置

- 每个 `projects/pX-*` 单独开一个 PyCharm 项目，各自建虚拟环境
- 打开 `Settings → Tools → Python Integrated Tools`，测试框架选 pytest
- 装 `Ruff` 插件做格式化和静态检查，省得手写不规范
- 用 Git 提交，每个项目一个仓库，commit 信息写清楚做了什么

## 第一阶段先做什么

打开 `00-学习计划.md`，从第 1 周开始。第一周只要做两件事：
把 `exercises/w1_文件与异常.py` 里 8 道题做完，并跑通 `projects/p1-log-analyzer/main.py` 的 v0（只读文件）。