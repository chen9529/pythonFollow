# -*- coding: utf-8 -*-
"""
第 1～2 周练习：文件读写 + 异常处理

怎么用：先看 exercises/README.md 的配对表，看一节视频就做对应的 1～2 题，
不要一个系列看完再动手。下面每道题都标了"先学什么"。
不会就跳过，记到 notes/卡点.md，周末统一解决。
"""
import os

BASE = os.path.dirname(os.path.abspath(__file__))


# ---------- 1. 基本读取 ----------
# 用 with open 读取 sample.txt（没有就自己建一个，写 5 行中文），逐行打印，行号从 1 开始。
# 要求：打印格式 "1: 内容"，不能出现多余的换行。
def add_file(file_name, encoding, str_list):
    # 优化点：使用os.path.join,自动拼接路径，不需要手动os.sep
    # sep = os.sep
    # file_path = os.getcwd() + sep + 'resources'
    file_path = os.path.join(os.getcwd(), 'resources')
    if not os.path.isdir(file_path):
        # 优化点：替换成makedirs，逐级创建，避免多层路径不存在情况
        # os.mkdir(file_path)
        os.makedirs(file_path)
    # 优化点：替换sep
    # name = file_path + sep + file_name
    name = os.path.join(file_path, file_name)
    if os.path.isfile(name) and os.path.getsize(name) > 0:
        return name
    # 使用with open，不存在文件就直接新建了，不用手动os.path.isfile判断，os模块没有创建文件的函数
    with open(name, mode='wt', encoding=encoding) as file:
        # 优化点，最后一行没有换行符，替换成生成器表达式。或者使用for s in str_list:  file.write(f'{s}\n')
        # file.write('\n'.join(str_list))
        file.writelines(f'{i}\n' for i in str_list)
    return name

def task1():
    # TODO
    str_list = ['apple', 'banana', 'orange', 'watermelon', 'pear']
    file_name = add_file('sample.txt', 'utf8', str_list)
    with open(file_name, mode='rt', encoding='utf8') as file:
        for i,v in enumerate(file):
            # 优化点，取消replace，替换成rstrip，原因是：replace会将所有\n都替换掉，有些不是换行也会替换掉
            # print(f'{i + 1}: ' + v.replace('\n', ''))
            print(f'{i + 1}: ' + v.rstrip())
    pass


# ---------- 2. 编码问题 ----------
# 用 gbk 写一个文件（内容含中文），再用 utf-8 读它，观察报什么错（UnicodeDecodeError）。
# 然后加上 errors='replace' 再读一次，看看结果。用注释写下你的理解：为什么工程上统一用 utf-8。

def task2():
    # TODO
    str_list = ['苹果ipad','HuaWei','小米','OPPO']
    filename = add_file('zh_sample.txt', 'gbk', str_list)
    # 优化点，open添加errors参数，知识点已补充进93 文件处理open中了
    with open(filename, encoding='utf8', mode='rt', errors='replace') as file:
        while True:
            try:
                # 优化点，取消file.readline读取，空行也会返回空串，不会报迭代完成的异常
                # print(file.readline())
                print(next(file))
            except StopIteration as stop:
                print(repr(stop))
                break
            except UnicodeDecodeError as ude:
                print(repr(ude))
                break
            except Exception as e:
                print(repr(e))
                break
    pass
# task2()

# ---------- 3. 大文件流式处理 ----------
# 造一个 50 万行的文本文件（每行一个 1~1000 的随机数），统计有多少行大于 500。
# 要求：不能一次性 read() 全部内容，内存占用要小（用 for line in f 或生成器）。
from random import randint
# 优化点：不能使用列表推导式，一瞬间50万数据会爆掉内存，直接创建一个生成器，不只有写的时候会爆掉内存，生成也是
# random_list = [randint(1, 1000) for i in range(500000)]
random_list = (randint(1, 1000) for i in range(500000))
# TODO
max_num = {}
count_num = 0
def task3():
    global max_num
    global count_num
    file = add_file('big_number_file.txt', encoding='utf8', str_list=random_list)
    with open(file, encoding='utf8', mode='rt') as f:
        for line in f:
            # 优化点：line是包含换行符的，需要去除换行符，不然永远是false
            if line.rstrip().isdigit() and int(line) > 500:
                count_num += 1
                # 优化点，不能用% ，是求余数的，要用整除//
                # line = int(line) % 100
                line = int(line) // 100
                fanwei = f'{line}00~{line + 1}00'
                # 优化点：dict[不存在key] 会直接报错 keyError，而不是none，需要使用dict.get()或者fanwei not in dict
                # if max_num[fanwei] is None:
                if fanwei not in max_num:
                    max_num[fanwei] = 1
                else:
                    max_num[fanwei] += 1
    pass
# task3()
# print(count_num)
# print(max_num)
# sortdict = sorted(max_num.keys(), key=lambda x : x.split('~')[0])
# for key in sortdict:
#     print(f'{key}: {max_num[key]}')

# ---------- 4. CSV 读写 ----------
# 读 projects/p1-log-analyzer/sample_access.log，把合法的行解析成
# [时间, 方法, 路径, 状态码, 耗时] 五列，写到一个新的 CSV 里（表头自己定）。
# 提示：先用 re 写正则，再决定哪部分是"合法"。
import csv
zheng = r'^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}).*?\s(GET|POST|PUT|DELETE)\s(/[^\s]+)\s(\d{3})\s(\d+)$'
def task4():
    # TODO
    pass


# ---------- 5. 基础异常捕获 ----------
# 写一个 safe_divide(a, b)：正常返回 a/b；
# b 为 0 返回 "除数不能为0"；a 或 b 不是数字返回 "参数必须是数字"。

def safe_divide(a, b):
    # TODO
    pass


# ---------- 6. else 与 finally ----------
# 写一个函数 read_first_line(path)：
# 成功时返回第一行；文件不存在时返回 None；无论成功失败都要打印 "读取结束"。
# 要求：不能用 if os.path.exists，必须用 try/except/else/finally 的结构。

def read_first_line(path):
    # TODO
    pass


# ---------- 7. 主动抛出异常 ----------
# 写一个函数 check_age(age)：
# age 不在 0~150 之间时抛 ValueError，错误信息为 "年龄不合法: {age}"；
# 正常时返回 age。

def check_age(age):
    # TODO
    pass


# ---------- 8. 自定义异常 + 批量处理 ----------
# 定义异常类 LogParseError(Exception)。
# 写 parse_lines(lines)：逐行解析日志格式，解析失败的行抛 LogParseError，
# 由调用方捕获并统计失败行数，最后打印 "成功 x 行，失败 y 行"。

class LogParseError(Exception):
    pass


def parse_lines(lines):
    # TODO
    pass


if __name__ == '__main__':
    # task1()
    print('按顺序完成上面 8 道题，做完把 task1~task8 都调用一次验证。')