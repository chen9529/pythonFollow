# -*- coding: utf-8 -*-
"""
项目 2：Excel/CSV 报表自动化

当前进度：v0 —— 环境准备与骨架。
按 README 的 v1 → v4 顺序写。

运行：
    python gen_sample_data.py          # 先生成示例数据
    python main.py --input data/sales.csv --output report.xlsx
"""
import argparse
import os


def load_data(path: str):
    """
    TODO v1：用 pandas 读 CSV，返回 DataFrame。
    要求：读进来先打印 shape、列名、dtypes，确认读对了。
    """
    import pandas as pd
    return pd.read_csv(path)


def add_amount(df):
    """
    TODO v1：新增列 '销售额' = 数量 * 单价。
    """
    return df


def clean_data(df):
    """
    TODO v4：清洗，返回 (清洗后 df, 清洗报告 dict)
    规则：
      1. 数量或单价为空的行 → 删除，计入 'missing'
      2. 单价 <= 0 或数量 <= 0 → 删除，计入 'invalid'
      3. 完全重复的行 → 去重，计入 'duplicate'
    """
    report = {'missing': 0, 'invalid': 0, 'duplicate': 0}
    return df, report


def summary_by_sales(df):
    """TODO v2：按销售员汇总：销售额合计、订单数、平均客单价，销售额降序。"""
    return None


def summary_by_region(df):
    """TODO v2：按地区汇总销售额与占比。"""
    return None


def summary_by_day(df):
    """TODO v2：按日期汇总销售额。"""
    return None


def export_excel(df_sales, df_region, df_day, out_path: str, clean_report: dict):
    """
    TODO v3：用 pandas 的 ExcelWriter 写三个 sheet：
      '销售员汇总'、'地区汇总'、'日趋势'
    最后再加一个 '数据说明' sheet，写明清洗掉了多少行。
    """
    pass


def build_parser():
    p = argparse.ArgumentParser(description='销售数据报表生成')
    p.add_argument('--input', default='data/sales.csv')
    p.add_argument('--output', default='report.xlsx')
    return p


def main():
    args = build_parser().parse_args()
    if not os.path.exists(args.input):
        print('数据文件不存在，请先运行 python gen_sample_data.py')
        return

    df = load_data(args.input)
    df = add_amount(df)
    df, clean_report = clean_data(df)

    s1 = summary_by_sales(df)
    s2 = summary_by_region(df)
    s3 = summary_by_day(df)

    print('清洗报告：', clean_report)
    if s1 is not None:
        print(s1)
    export_excel(s1, s2, s3, args.output, clean_report)


if __name__ == '__main__':
    main()