# -*- coding: utf-8 -*-
"""
第 3～4 周练习：生成器、迭代器、推导式、常用内置函数

重点不是写出来，而是能说清"为什么这样写更省内存 / 更简洁"。
"""
import collections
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
import os
import re
def read_large(path):
    with open(path, encoding='utf8', mode='rt') as file:
        for line in file:
            line = line.strip()
            if line:
                yield line

def xf_file():
    count = 0
    zheng = re.compile(
        r'^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3})\s+'
        r'(?P<level>[A-Z]+)\s+'
        r'\[(?P<thread>[^\]]+)\]\s+'
        r'(?P<method>[A-Z]+)\s+'
        r'(?P<path>\S+)\s+'
        r'(?P<status>\d{3})\s+'
        r'(?P<duration>\d+(?:\.\d+)?)\s*$'
    )
    path = os.path.join('..', 'projects','p1-log-analyzer', 'sample_access.log')
    for large in read_large(path):
        search = re.search(zheng, large)
        if search and search.groups()[-2] == '500':
            print(search.groups())
            count += 1
    # large = read_large(path)
    # while True:
    #     try:
    #         line = next(large)
    #     except StopIteration:
    #         break
    #     else:
    #         search = re.search(zheng, line)
    #         if search and search.groups()[-2] == '500':
    #             count += 1
    return count

# print(xf_file())


# ---------- 4. 迭代器协议 ----------
# 自己写一个类 ReverseIter，传入一个列表，用 for 遍历时倒序输出。
# 要求实现 __iter__ 和 __next__，next 到底时抛 StopIteration。
# 优化点：下边我的写法都是错误的，所有迭代器需要手动维护一个索引，要不然读完list后就空了
class ReverseIter:
    def __init__(self, list1: list):
        self.list1 = list1
        self.index = len(list1) - 1
    def __iter__(self):
        return self
    def __next__(self):
        # 优化点：使用索引来遍历list，而非使用pop函数
        if self.index < 0:
            raise StopIteration
        value = self.list1[self.index]
        self.index -= 1
        return value
        '''
        if not self.list1:
            raise StopIteration
        return self.list1.pop()
        # for l in self.list1:
        #     return l
        '''
# list1 = [1,2,3,4,5,6]
# res = ReverseIter(list1)
# for i in res:
#     print(i)

# ---------- 5. 字典推导式 ----------
# 给定 words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
# 用字典推导式一行得到 {单词: 出现次数}。

def task5():
    words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
    # 优化点：最好别直接遍历整个列表，时间复杂度太高了，将其转成set，去重遍历（缺点，会改变第一次单次出现的顺序），或者dict.fromkeys(words) 会按照原顺序去重
    dict1 = {word: words.count(word) for word in set(words)}
    dict2 = {word: words.count(word) for word in dict.fromkeys(words)}
    # dict1 = {word: words.count(word) for word in words}
    print(dict1)
    print(dict2)
# task5()


# ---------- 6. 集合推导式 ----------
# 给定一段文本，用集合推导式得到其中所有出现过的字符（去重），并输出个数。
from collections import Counter
def task6():
    text = 'hello python world'
    set1 = {chat for chat in text}
    print(set1)
    print(len(set1))
    # 进阶点：可以使用collections中的Counter类，直接使用text.count效率太低了
    counter = Counter(text)
    for ch, count in counter.items():
        print(repr(ch), count)
    # for i in set1:
    #     print(repr(i), text.count(i))
# task6()
# 拓展，如果不需要使用集合推导式，那么两行就搞定了
# text = 'hello python world'
# sets = set(text)
# print(sets)
# print(len(sets))


# ---------- 7. sorted 的 key ----------
# 给定学生字典列表，按分数降序排；分数相同时按名字升序。
# students = [{'name': 'Amy', 'score': 88}, {'name': 'Bob', 'score': 95}, {'name': 'Cat', 'score': 88}]
# 提示：key 可以返回元组，第二个元素用负数实现"分数降序、名字升序"。

def task7():
    students = [{'name': 'Amy', 'score': 88},
                {'name': 'Bob', 'score': 95},
                {'name': 'Cat', 'score': 88}]
    # 优化点：数字类型可以加 - 负号，升序就变成了降序，降序变成升序
    # l = sorted(students, key=(lambda line: (line['score'], line['name'])), reverse=True)
    l = sorted(students, key=(lambda line: (-line['score'], line['name'])))
    print(l)

    # 也可以写成两行
    result = sorted(students, key=lambda s: s['name'])
    result = sorted(result, key=lambda s: s['score'], reverse=True)
    print(result)
# task7()


# ---------- 8. Counter / defaultdict ----------
# 用 collections.Counter 统计一句话的词频，输出出现最多的 3 个词；
# 再用 collections.defaultdict(list) 把一句话按首字母分组，输出 {首字母: [单词...]}。

from collections import defaultdict
def task8():
    sentence = 'the quick brown fox jumps over the lazy dog the end'
    # split()使用默认会按照任意空白分割，比 ' '更稳
    # lists = sentence.split(' ')
    lists = sentence.split()
    words = Counter(lists)
    # 取单次最多的3次  words.most_common
    print(words.most_common(3))

    # 普通字典写法
    dict1 = {}
    for word in lists:
        key = word[0]
        if key not in dict1:
            dict1[key] = []
        dict1[key].append(word)
    print(dict1)

    # collections.defaultdict(list) 获得一个 缺省值为空列表 的字典  defaultdict(<class 'list'>, {})
    print(groups)
    for word in lists:
        groups[word[0]].append(word)
    print(dict(groups))

# task8()


if __name__ == '__main__':
    print('做完 1~8 题，每题的输出都自己核对一遍。')