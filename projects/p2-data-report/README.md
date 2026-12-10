# 项目 2：Excel/CSV 报表自动化（pandas 辅助线）

## 目标

把周报从"手动拼表 + Excel 公式"变成一条命令。这个项目属于辅助线，放在第 27～28 周做，但如果你周末有空提前玩，也没问题。

## 环境

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python gen_sample_data.py
```

## 数据

`data/sales.csv`，列：日期、销售员、地区、产品、数量、单价。共 34 行，其中故意埋了 3 行问题数据：

- 数量为空
- 单价为负
- 完全重复的行

## 分版本推进

| 版本 | 内容 | 完成标志 |
|---|---|---|
| v1 | 读 CSV、加"销售额"列、打印 shape 和 dtypes | 终端能看到 34 行 7 列 |
| v2 | 三张汇总表打印到终端 | 销售员按销售额降序、地区有占比、日期有趋势 |
| v3 | 导出 Excel，三个 sheet + 数据说明 | `report.xlsx` 能打开且内容正确 |
| v4 | 数据清洗 + 报告清洗行数 | 换数据不崩，能说清丢了几行、为什么 |

## 验收

1. 换一份列名相同的 CSV，不改代码能跑
2. 数据里再塞几行脏数据，程序不崩，清洗报告数字对得上
3. 能解释 `groupby` 之后为什么有时要用 `.reset_index()`

## 提示

- 读文件时注意编码：Windows 上 Excel 导出的 CSV 常见 `gbk` 或带 BOM 的 `utf-8-sig`
- 金额计算别直接浮点累加，最好换成整数"分"再算，最后除回来
- `to_excel` 需要 `openpyxl`，写多 sheet 用 `pd.ExcelWriter`

## 和主线的衔接

这个项目练的 `groupby`、`merge`、缺失值处理，在做 RAG 的数据清洗、做评估集统计时都会用到，不是白学的。