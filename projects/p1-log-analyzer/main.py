# -*- coding: utf-8 -*-
"""
项目 1：Spring Boot 访问日志分析器

当前进度：v0 —— 只实现了"读文件并统计行数"。
按 README 里的 v1 → v5 顺序往下写，每完成一版先跑一遍再继续。

运行：
    python main.py --file sample_access.log
"""
import argparse
import sys


def read_lines(path: str):
    """逐行读取，跳过空行。返回一个生成器（不要一次性读进内存）。"""
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.rstrip('\n')
            if line.strip():
                yield line


def parse_line(line: str):
    """
    TODO v1：把一行日志解析成字典，例如：
        {'time': '2026-12-01 09:12:33.412', 'level': 'INFO',
         'method': 'GET', 'path': '/api/user/1001', 'status': 200, 'cost': 35}
    解析失败返回 None（不要抛异常，由上层统计脏数据）。
    日志格式见 README。
    """
    return None


def normalize_path(path: str) -> str:
    """
    TODO v2：把路径里的数字段替换成 {id}，
    例如 /api/user/1001 -> /api/user/{id}
    提示：用正则 re.sub(r'/\\d+', '/{id}', path)
    """
    return path


def percentile(values, p: float) -> float:
    """
    TODO v3：计算分位数（p 取 0~100）。
    做法：排序后取索引 int(round(p / 100 * (len(values) - 1)))，空列表返回 0。
    """
    return 0.0


def analyze(lines):
    """
    TODO v2~v3：返回统计结果字典，至少包含：
        total, valid, invalid,
        status_count: {200: 34, ...},
        endpoints: {路径: {'count': n, 'avg': x, 'max': y, 'p95': z}}
    """
    return {}


def render_table(result) -> str:
    """TODO v3：把结果格式化成终端表格（自己对齐列宽，不要求美观到极致）。"""
    return ''


def render_json(result) -> str:
    """TODO v4：json.dumps(result, ensure_ascii=False, indent=2)"""
    return ''


def render_csv(result, out_path: str) -> None:
    """TODO v4：把接口统计写成 CSV 文件。"""
    pass


def build_parser():
    p = argparse.ArgumentParser(description='分析 Spring Boot 访问日志')
    p.add_argument('--file', default='sample_access.log', help='日志文件路径')
    p.add_argument('--top', type=int, default=5, help='展示最慢的 N 个接口')
    p.add_argument('--slow-ms', type=int, default=500, help='慢请求阈值（毫秒）')
    p.add_argument('--format', choices=['table', 'json', 'csv'], default='table')
    return p


def main():
    args = build_parser().parse_args()

    total = 0
    for _ in read_lines(args.file):
        total += 1

    # v0 的成果
    print(f'文件：{args.file}')
    print(f'总行数：{total}')

    # v1 之后把下面接起来：
    # result = analyze(read_lines(args.file))
    # if args.format == 'table':
    #     print(render_table(result))
    # elif args.format == 'json':
    #     print(render_json(result))
    # else:
    #     render_csv(result, 'report.csv')


if __name__ == '__main__':
    try:
        main()
    except FileNotFoundError:
        print('找不到日志文件，检查 --file 参数', file=sys.stderr)
        sys.exit(1)