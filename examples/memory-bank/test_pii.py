"""PII 过滤器单测 v0.1

执行：python examples/memory-bank/test_pii.py
"""
import sys
from pathlib import Path

# 引入 pii-filter
sys.path.insert(0, str(Path(__file__).parent.parent / "pii-filter"))
from rules import scan  # type: ignore

CASES = [
    ("张三，13800138000，身份证 110101199003078819", 2, "手机 + 身份证"),
    ("联系我：test@example.com", 1, "邮箱"),
    ("IP 是 192.168.1.1", 1, "IPv4"),
    ("key: sk-abcdefghijklmnopqrstuvwxyz1234567890", 1, "OpenAI key"),
    ("AWS key: AKIAIOSFODNN7EXAMPLE", 1, "AWS key"),
    ("GitHub PAT: ghp_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 1, "GitHub PAT"),
    ("银行卡 6222021234567890123", 1, "银行卡"),
    ("纯文本无敏感信息", 0, "干净文本"),
]

fail = 0
for text, expected_min, desc in CASES:
    hits = scan(text)
    ok = len(hits) >= expected_min
    mark = "[OK]" if ok else "[FAIL]"
    print(f"{mark} {desc}: {len(hits)} hits (expected >= {expected_min})")
    if not ok:
        fail += 1

total = len(CASES)
passed = total - fail
print(f"\n{passed}/{total} 通过")
sys.exit(0 if fail == 0 else 1)
