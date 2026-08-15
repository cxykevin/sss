import sys
import io
import contextlib
import string

# 原始代码（含换行）
ORIGINAL = """def add_item(item, lst=[]):
    lst.append(item)
    return lst

print(add_item(1),add_item(2))"""

# 可编辑的字符集（ASCII 可打印字符，空格 ~ ~）
CHARS = string.printable.strip()  # 去掉换行等，但保留空格
# 也可使用全部可打印 ASCII：''.join(chr(i) for i in range(32, 127))

def generate_variants(s):
    """生成所有编辑距离为 1 的字符串（单字符插入、删除、替换）"""
    variants = set()
    n = len(s)

    # 替换
    for i in range(n):
        for c in CHARS:
            if c != s[i]:
                variants.add(s[:i] + c + s[i+1:])

    # 删除
    for i in range(n):
        variants.add(s[:i] + s[i+1:])

    # 插入（包括开头和结尾）
    for i in range(n + 1):
        for c in CHARS:
            variants.add(s[:i] + c + s[i:])

    return variants

def test_variant(code):
    """执行代码，捕获 stdout，返回输出是否匹配目标"""
    target = "[1] [1, 2]"
    try:
        f = io.StringIO()
        # 使用空全局命名空间，exec 会自动提供内置函数
        with contextlib.redirect_stdout(f):
            exec(code, {})
        output = f.getvalue().strip()  # 去掉末尾换行
        return output == target
    except Exception:
        return False

def main():
    print("正在生成所有编辑距离为 1 的变体……")
    variants = generate_variants(ORIGINAL)
    print(f"共生成 {len(variants)} 个变体。")

    matches = []
    for idx, var in enumerate(variants, 1):
        if test_variant(var):
            matches.append(var)
        # 可选进度
        if idx % 1000 == 0:
            print(f"已测试 {idx} 个……")

    print(f"\n找到 {len(matches)} 个匹配的变体：")
    for i, code in enumerate(matches, 1):
        print(f"\n--- 变体 {i} ---")
        print(code)

if __name__ == "__main__":
    main()
