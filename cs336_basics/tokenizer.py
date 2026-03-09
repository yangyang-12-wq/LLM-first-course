#对于regex它完美支持完整的 Unicode 标准 不会对于其他语言的字符当成标点或乱码切碎。
import regex as re
#defaultdict在遇到没有遇到的字符时候会自动生成一个默认值很方便
from collections import defaultdict
from pathlib import Path

PAT = r"""'(?:[sdmt]|ll|ve|re)|
 ?\p{L}+|
 ?\p{N}+|
 ?[^\s\p{L}\p{N}]+|
 \s+(?!\S)|
 \s+"""


def pretokenize(text):
    tokens = re.findall(PAT, text)
    result = []
    for token in tokens:
        byte_seq = token.encode('utf-8')
        result.append((byte_seq))

    return result

def count_pairs(tokens):
    pair_counts = defaultdict(int)
    for token in tokens:
        for i in range(len(token) - 1):
            pair = (token[i], token[i + 1])
            pair_counts[pair] += 1
    return pair_counts

def count_pairs(tokens):
    pair_counts = defaultdict(int)
    for token in tokens:
        for i in range(len(token) - 1):
            pair = (token[i], token[i + 1])
            pair_counts[pair] += 1
    return pair_counts

def get_best_pair(pair_counts):
    best_pair = max(pair_counts, key=pair_counts.get)
    return best_pair