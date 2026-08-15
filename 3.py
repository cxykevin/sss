import sys, io, contextlib, string

ORIGINAL = """funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])"""
TARGET = "[0, 1, 2]"
CHARS = string.printable.strip()

def gen_variants(s):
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
    # 插入
    for i in range(n+1):
        for c in CHARS:
            variants.add(s[:i] + c + s[i:])
    return variants

def test(code):
    try:
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            exec(code, {})
        return f.getvalue().strip() == TARGET
    except:
        return False

variants = gen_variants(ORIGINAL)
print(f"生成 {len(variants)} 个变体")
found = [v for v in variants if test(v)]
print(f"匹配数: {len(found)}")
for v in found:
    print(v)
