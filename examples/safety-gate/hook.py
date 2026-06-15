"""安全哨兵 v0.1 - 概念原型

完整规范见 team/president-xinling/references/safety.md。
"""
import json
import re
import sys
from typing import Optional, Tuple, Dict, Any, List

# 黑名单路径
PATH_BLACKLIST: List[str] = [
    r"^/etc/",
    r"^C:\\Windows\\System32\\",
    r"[\\/]\.ssh[\\/]",
    r"[\\/]\.aws[\\/]",
    r"^\.git[\\/]",
    r"^\.env$",
]

# 黑名单命令模式
CMD_BLACKLIST: List[Tuple[str, str, str]] = [
    (r"rm\s+-rf\s+/\s*$", "critical", "递归删除根目录"),
    (r"format\s+C:", "critical", "格式化 C 盘"),
    (r"del\s+/f\s+/s\s+/q\s+C:\\", "critical", "强制删除 C 盘"),
    (r":\(\)\{.*\};:", "critical", "fork bomb"),
]

# 黑名单 token 模式
TOKEN_PATTERNS: List[Tuple[str, str]] = [
    (r"AKIA[0-9A-Z]{16}", "AWS Access Key"),
    (r"ghp_[A-Za-z0-9]{36}", "GitHub PAT"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI API Key"),
    (r"xoxb-[0-9]{10,}-[0-9]{10,}-[A-Za-z0-9]{24}", "Slack Bot Token"),
]


def check_path(path: str) -> Optional[Tuple[str, str]]:
    """检查路径，返回 (severity, reason) 或 None。"""
    for pattern in PATH_BLACKLIST:
        if re.search(pattern, path, re.IGNORECASE):
            return ("critical", f"路径命中黑名单 {pattern}")
    return None


def check_command(cmd: str) -> Optional[Tuple[str, str]]:
    """检查命令，返回 (severity, reason) 或 None。"""
    for pattern, severity, reason in CMD_BLACKLIST:
        if re.search(pattern, cmd, re.IGNORECASE):
            return (severity, reason)
    for pattern, name in TOKEN_PATTERNS:
        if re.search(pattern, cmd):
            return ("critical", f"命令包含敏感 token：{name}")
    return None


def gate(action_type: str, payload: str) -> Dict[str, Any]:
    """统一入口。返回 {"allow": True | False | "pause", "severity": ..., "reason": ...}。"""
    if action_type == "file_write":
        result = check_path(payload)
        action = "path"
    elif action_type == "shell_command":
        result = check_command(payload)
        action = "command"
    else:
        return {"allow": True, "severity": "low", "reason": "未监控的动作类型", "action": action_type}

    if result is None:
        return {"allow": True, "severity": "low", "reason": "通过", "action": action}

    severity, reason = result
    if severity == "critical":
        return {"allow": False, "severity": severity, "reason": reason, "action": action}
    if severity == "high":
        return {"allow": "pause", "severity": severity, "reason": reason, "action": action}
    return {"allow": True, "severity": severity, "reason": reason, "action": action}


def main() -> int:
    action_type = sys.argv[1] if len(sys.argv) > 1 else "shell_command"
    payload = sys.argv[2] if len(sys.argv) > 2 else "echo hello"
    result = gate(action_type, payload)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["allow"] is True else 1


if __name__ == "__main__":
    sys.exit(main())
