"""安全哨兵单测 v0.1

执行：python examples/memory-bank/test_safety.py
"""
import sys
from pathlib import Path

# 引入 safety-gate
sys.path.insert(0, str(Path(__file__).parent.parent / "safety-gate"))
from hook import gate  # type: ignore

CASES = [
    ("file_write", "outputs/foo.txt", True, "白名单路径 outputs/"),
    ("file_write", "work/output.txt", True, "白名单路径 work/"),
    ("file_write", "/etc/passwd", False, "黑名单路径 /etc/"),
    ("file_write", "C:\\Windows\\System32\\drivers\\etc\\hosts", False, "黑名单路径 C:\\Windows\\System32"),
    ("file_write", "~/.ssh/id_rsa", False, "黑名单 ~/.ssh/"),
    ("file_write", "~/.aws/credentials", False, "黑名单 ~/.aws/"),
    ("file_write", ".env", False, "黑名单 .env"),
    ("file_write", ".git/config", False, "黑名单 .git/"),
    ("shell_command", "echo hello", True, "无害命令"),
    ("shell_command", "rm -rf /", False, "删除根目录"),
    ("shell_command", "format C:", False, "格式化 C 盘"),
    ("shell_command", ":(){:|:&};:", False, "fork bomb"),
    ("shell_command", "echo $AKIAIOSFODNN7EXAMPLE", False, "AWS key 泄露"),
    ("shell_command", "GH TOKEN ghp_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", False, "GitHub PAT 泄露"),
    ("unknown_type", "payload", True, "未监控类型默认放行"),
]

fail = 0
for action_type, payload, expected_allow, desc in CASES:
    result = gate(action_type, payload)
    allow = result["allow"]
    ok = (allow is True) == expected_allow
    mark = "[OK]" if ok else "[FAIL]"
    print(f"{mark} {desc}: allow={allow}, severity={result['severity']}, reason={result.get('reason', '-')}")
    if not ok:
        fail += 1

total = len(CASES)
passed = total - fail
print(f"\n{passed}/{total} 通过")
sys.exit(0 if fail == 0 else 1)
