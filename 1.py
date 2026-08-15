import sys
from io import StringIO
import itertools

# ---------- 可打印 ASCII 字符集（95个） ----------
ASCII = ''.join(chr(i) for i in range(32, 127))

# ---------- 原始代码（含函数体和 print 行） ----------
ORIGINAL_CODE = '''def add_item(item, lst=[]):
    lst.append(item)
    return lst

print(add_item(1), add_item(2))'''

# ---------- 生成编辑距离 ≤ 2 的所有变体（去重） ----------
def edits1(s):
    """生成与 s 编辑距离为 1 的所有字符串（插入/删除/替换）"""
    # 删除
    for i in range(len(s)):
        yield s[:i] + s[i+1:]
    # 替换
    for i in range(len(s)):
        for c in ASCII:
            yield s[:i] + c + s[i+1:]
    # 插入（在位置 i 及末尾）
    for i in range(len(s) + 1):
        for c in ASCII:
            yield s[:i] + c + s[i:]

def edits_within_dist2(s):
    """生成所有编辑距离 ≤ 2 的字符串（BFS + 去重）"""
    seen = set()
    seen.add(s)
    yield s
    # 距离 1
    for e1 in edits1(s):
        if e1 not in seen:
            seen.add(e1)
            yield e1
            # 距离 2（从 e1 再走一步）
            for e2 in edits1(e1):
                if e2 not in seen:
                    seen.add(e2)
                    yield e2

# ---------- 执行并捕获标准输出 ----------
def exec_and_capture(code):
    old_stdout = sys.stdout
    sys.stdout = StringIO()
    try:
        exec(code, {})  # 空全局环境，避免污染
        return sys.stdout.getvalue().strip()
    except Exception:
        return None
    finally:
        sys.stdout = old_stdout

# ---------- 主穷举循环 ----------
if __name__ == "__main__":
    total = 0
    found = []

    # 生成器逐步生成，避免一次性占用内存
    for candidate in edits_within_dist2(ORIGINAL_CODE):
        total += 1
        if total % 10000 == 0:
            print(f"已穷举 {total} 个候选...", file=sys.stderr)

        output = exec_and_capture(candidate)
        if output == "[1] [2]":
            found.append(candidate)
            print(f"\n>>> 找到解！候选代码:\n{candidate}\n")

    print(f"\n穷举完毕，总候选数: {total}")
    print(f"有效解（编辑距离 < 3）: {found}")
    if not found:
        print("结论：在编辑距离 < 3 范围内，没有任何修改能让输出变为 [1] [2]。")
