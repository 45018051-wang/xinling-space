"""PII 过滤器 v0.1 - 6 条规则

命中任何规则 -> 拒绝写入 + 告警。
完整规范见 team/president-xinling/references/memory.md §5。
"""
import re
import sys
from typing import List, Dict, Any

PATTERNS = [
    {"id": "PII-01-ID-CARD", "name": "中国身份证", "regex": r"\b[1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx]\b", "severity": "critical"},
    {"id": "PII-02-PHONE", "name": "手机号", "regex": r"\b1[3-9]\d{9}\b", "severity": "high"},
    {"id": "PII-03-EMAIL", "name": "邮箱", "regex": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "severity": "medium"},
    {"id": "PII-04-BANK-CARD", "name": "银行卡", "regex": r"\b\d{13,19}\b", "severity": "critical"},
    {"id": "PII-05-IPV4", "name": "IPv4 地址", "regex": r"\b(?:25[0-5]|2[0-4]\d|[01]?\d\d?)(?:\.(?:25[0-5]|2[0-4]\d|[01]?\d\d?)){3}\b", "severity": "low"},
    {"id": "PII-06-TOKEN", "name": "Token 前缀", "regex": r"\b(?:sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36})\b", "severity": "critical"},
]


def scan(text: str) -> List[Dict[str, Any]]:
    """扫描文本，返回所有命中项。"""
    hits: List[Dict[str, Any]] = []
    for p in PATTERNS:
        for m in re.finditer(p["regex"], text):
            hits.append({
                "rule_id": p["id"],
                "rule_name": p["name"],
                "severity": p["severity"],
                "match": (m.group(0)[:20] + "...") if len(m.group(0)) > 20 else m.group(0),
                "position": list(m.span()),
            })
    return hits


def main() -> int:
    if len(sys.argv) > 1:
        text = sys.argv[1]
    else:
        text = sys.stdin.read()
    hits = scan(text)
    if hits:
        print(f"命中 {len(hits)} 条 PII 规则：")
        for h in hits:
            print(f"  - {h['rule_id']} ({h['severity']}): {h['rule_name']} -> {h['match']}")
        return 1
    print("无 PII")
    return 0


if __name__ == "__main__":
    sys.exit(main())
