# -*- coding: utf-8 -*-
"""
第 3～4 周练习：生成器、迭代器、推导式、常用内置函数

重点不是写出来，而是能说清"为什么这样写更省内存 / 更简洁"。
"""
import sys


# ---------- 1. 生成器入门 ----------
# 写一个生成器 countdown(n)，依次 yield n, n-1, ..., 1。
# 用 for 消费它，并在消费过程中打印，观察它是"边产边消费"。
def countdown(n):
    while n > 0:
        print(f'产生数字{n}')
        yield n
        n -= 1
        print(f'恢复n变成{n}')
def run_task1():
    for i in countdown(10):
        print(i)


# ---------- 2. 生成器表达式 ----------
# 用生成器表达式求 1~1000000 中所有 3 的倍数的和，要求不创建列表。
# 再用列表推导写一遍，比较两者的内存占用（可用 sys.getsizeof 观察，说明差异原因）。

# 优化点：将下边两个放进函数中，用到时再计算，其次，题目要求是3的倍数，可以直接用range的步长来实现。
# gen = (num for num in range(1, 1000001) if num % 3 == 0)
# list1 = [num for num in range(1, 1000001) if num % 3 == 0]
def task2():
    # 优化点：先算大小，再求和
    gen = (num for num in range(3, 1000001, 3))
    gensize = sys.getsizeof(gen)
    print('gen ', sum(gen), gensize)
    list1 = [num for num in range(3, 1000001, 3)]
    listsize = sys.getsizeof(list1)
    print('list', sum(list1), listsize)
# task2()


# ---------- 3. 用生成器读大文件 ----------
# 写一个生成器 read_large(path)，逐行 yield 去掉空白后的非空行。
# 用它统计 projects/p1-log-analyzer/sample_access.log 中状态码 500 的行数。

def read_large(path):
    # TODO
    pass


# ---------- 4. 迭代器协议 ----------
# 自己写一个类 ReverseIter，传入一个列表，用 for 遍历时倒序输出。
# 要求实现 __iter__ 和 __next__，next 到底时抛 StopIteration。

class ReverseIter:
    # TODO
    pass


# ---------- 5. 字典推导式 ----------
# 给定 words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
# 用字典推导式一行得到 {单词: 出现次数}。

def task5():
    words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
    # TODO
    pass


# ---------- 6. 集合推导式 ----------
# 给定一段文本，用集合推导式得到其中所有出现过的字符（去重），并输出个数。

def task6():
    text = 'hello python world'
    # TODO
    pass


# ---------- 7. sorted 的 key ----------
# 给定学生字典列表，按分数降序排；分数相同时按名字升序。
# students = [{'name': 'Amy', 'score': 88}, {'name': 'Bob', 'score': 95}, {'name': 'Cat', 'score': 88}]
# 提示：key 可以返回元组，第二个元素用负数实现"分数降序、名字升序"。

def task7():
    students = [{'name': 'Amy', 'score': 88},
                {'name': 'Bob', 'score': 95},
                {'name': 'Cat', 'score': 88}]
    # TODO
    pass


# ---------- 8. Counter / defaultdict ----------
# 用 collections.Counter 统计一句话的词频，输出出现最多的 3 个词；
# 再用 collections.defaultdict(list) 把一句话按首字母分组，输出 {首字母: [单词...]}。

def task8():
    from collections import Counter, defaultdict
    sentence = 'the quick brown fox jumps over the lazy dog the end'
    # TODO
    pass


if __name__ == '__main__':
    print('做完 1~8 题，每题的输出都自己核对一遍。')