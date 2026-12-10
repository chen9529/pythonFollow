# -*- coding: utf-8 -*-
"""
第 5 周练习：工程化

这一周不写业务逻辑，只练"怎么把代码组织成一个别人能用的项目"。
建议直接在 PyCharm 里新建一个项目做完这四步，不要在这个文件里一把梭。
"""

# ========== 任务 1：包结构（30 分钟） ==========
"""
建一个目录 demo_pkg，结构如下：

demo_pkg/
├── __init__.py
├── core.py          # 放业务函数，比如 add / divide
├── utils.py         # 放工具函数，比如 read_file
└── cli.py           # 入口，用 argparse 接收参数并调用 core

要求：
1. cli.py 里写 if __name__ == '__main__': 作为入口
2. 用 from .core import add 这种相对导入
3. 在 demo_pkg 的上一级目录执行 python -m demo_pkg.cli 能正常运行
验收：能解释"为什么用 -m 运行"和"直接 python cli.py 会报什么错"
"""
# TODO: 建目录、写代码


# ========== 任务 2：虚拟环境与依赖（20 分钟） ==========
"""
1. 在项目目录执行 python -m venv .venv
2. 激活：Windows 用 .venv\\Scripts\\activate
3. 装一个包（比如 requests），用 pip freeze > requirements.txt 导出
4. 新建一个空目录，用 pip install -r requirements.txt 还原环境
验收：能说清 venv、pip、requirements.txt 三者的关系，以及它对应 Maven 的哪一部分
"""
# TODO: 动手做


# ========== 任务 3：日志替代 print（30 分钟） ==========
"""
把下面这段"满屏 print"的代码，改成用 logging 的版本。

要求：
1. 同时输出到控制台和文件 app.log
2. 控制台只显示 INFO 及以上，文件里记录 DEBUG 及以上
3. 格式包含：时间、级别、模块名、消息
4. 用 logger = logging.getLogger(__name__)，不要在业务代码里用 root logger
"""
# TODO: 改写下面这段
# def process(items):
#     print('开始处理', len(items), '条')
#     for i, item in enumerate(items):
#         print('处理第', i, '条:', item)
#     print('处理完成')


# ========== 任务 4：类型注解 + 单元测试（40 分钟） ==========
"""
1. 写一个函数 split_amount(total: float, people: int) -> list[float]
   把金额平均分给若干人，要求"分到分"（保留两位小数）且总和与 total 完全一致，
   多出来的 0.01 从第一份开始补。
2. 用 pytest 写测试，至少覆盖：
   - 100 元 3 人
   - 0.03 元 3 人（考验精度）
   - people 为 0 时应抛 ValueError
3. 运行 pytest，全部通过
验收：能说清"为什么浮点数分钱要用整数分（cent）来算"
"""
# TODO: 写函数 + 测试文件 test_split.py


if __name__ == '__main__':
    print('这周的产出不是这个文件，而是 demo_pkg 目录、app.log、test_split.py 三样东西。')