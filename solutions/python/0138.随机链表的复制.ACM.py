import sys
from collections import deque, defaultdict, Counter
from typing import List, Optional, Tuple, Dict, Set

# —— 数据结构定义 ——
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

# —— 核心解法 ——
class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        copy = defaultdict(lambda: Node(0))
        copy[None] = None
        node = head
        while node:
            copy[node].val = node.val
            copy[node].next = copy[node.next]
            copy[node].random = copy[node.random]
            node = node.next
        return copy[head]

# —— ACM 标准输入输出 ——
_SIG = {"fn":"copyRandomList","params":["RandomList"],"ret":"RandomList"}
_lines = sys.stdin.read().replace("\r", "").split("\n")
_at = 0
def _next():
    global _at
    s = _lines[_at] if _at < len(_lines) else ""
    _at += 1
    return s
def _item(t):
    return t[:-2] if t.endswith("[]") else t[5:-1] if t.startswith("List<") else None
def _atom(s, t):
    if t in ("string", "char"):
        return s
    if t == "bool":
        return s in ("true", "True", "1")
    if s == "null" or (t == "NodeIndex" and s == "-1"):
        return None
    return float(s) if t == "double" else int(s)
def _build_random(rows):
    nodes = [Node(v) for v, _ in rows]
    for i, (_, r) in enumerate(rows):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = None if r is None else nodes[r]
    return nodes[0] if nodes else None
def _dump_random(head):
    idx = {}
    p = head
    while p and len(idx) < 100000:
        idx[p] = len(idx)
        p = p.next
    lines, p = [], head
    while p and len(lines) < 100000:
        r = -1 if p.random is None else idx[p.random]
        lines.append(f"{p.val} {r}")
        p = p.next
    return [str(len(lines))] + lines
def _read_tokens(cnt, item):
    toks = []
    while len(toks) < cnt:
        toks.extend(_next().split())
    return [_atom(x, item) for x in toks]
def _read(t):
    if t == "RandomList":
        rows = []
        for _ in range(int(_next())):
            v, r = map(int, _next().split())
            rows.append([v, None if r == -1 else r])
        return _build_random(rows)
    item = _item(t)
    if item is None:
        return _atom(_next(), t)
    cnt = int(_next())
    if item in ("int", "long", "double", "bool", "char", "nullable-int"):
        return _read_tokens(cnt, item)
    return [_read(item) for _ in range(cnt)]
def _text(v, t=""):
    if v is None:
        return "-1" if t == "NodeIndex" else "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)
def _format(v, t):
    if t == "RandomList":
        return _dump_random(v)
    item = _item(t)
    if item:
        if item in ("int", "long", "double", "bool", "char", "nullable-int"):
            return [str(len(v))] + ([" ".join(_text(x) for x in v)] if v else [])
        return [str(len(v))] + [line for x in v for line in _format(x, item)]
    return [_text(v, t)]

if __name__ == "__main__":
    args = [_read(t) for t in _SIG["params"]]
    res = Solution().copyRandomList(*args)
    ans = res
    sys.stdout.write("\n".join(_format(ans, "RandomList")) + "\n")
