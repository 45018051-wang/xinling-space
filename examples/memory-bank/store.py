"""记忆库 v0.1 - chromadb 适配（带文件降级）

如果 chromadb 不可用，自动降级为 work/memory/ JSONL 文件存储。
完整规范见 team/president-xinling/references/memory.md。
"""
import json
import os
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Dict, Any, List

MEMORY_DIR = Path(os.environ.get("XINLING_MEMORY_DIR", "work/memory"))
COLLECTIONS = ["tasks", "decisions", "reflections", "preferences"]


class MemoryStore:
    def __init__(self, backend: str = "auto"):
        self.backend = backend
        self._chroma = None
        if backend in ("auto", "chroma"):
            try:
                import chromadb  # type: ignore
                MEMORY_DIR.mkdir(parents=True, exist_ok=True)
                self._chroma = chromadb.PersistentClient(path=str(MEMORY_DIR / "chroma"))
                for name in COLLECTIONS:
                    self._chroma.get_or_create_collection(name=name)
                self.backend = "chroma"
            except ImportError:
                if backend == "chroma":
                    raise
                self.backend = "file"
            except Exception as e:  # chromadb 自身也可能因环境问题失败
                print(f"[warn] chromadb 初始化失败 ({e.__class__.__name__})，降级到 file", file=sys.stderr)
                self.backend = "file"
        if self.backend == "file":
            MEMORY_DIR.mkdir(parents=True, exist_ok=True)
            for name in COLLECTIONS:
                (MEMORY_DIR / f"{name}.jsonl").touch()

    def add(self, collection: str, doc: Dict[str, Any]) -> str:
        if collection not in COLLECTIONS:
            raise ValueError(f"unknown collection: {collection}")
        doc.setdefault("id", str(uuid.uuid4()))
        doc.setdefault("timestamp", datetime.now(timezone.utc).isoformat())
        if self.backend == "chroma":
            self._chroma.get_collection(collection).add(  # type: ignore
                ids=[doc["id"]],
                documents=[json.dumps(doc, ensure_ascii=False)],
                metadatas=[{k: v for k, v in doc.items() if isinstance(v, (str, int, float, bool))}],
            )
        else:
            with open(MEMORY_DIR / f"{collection}.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps(doc, ensure_ascii=False) + "\n")
        return doc["id"]

    def query(self, collection: str, query_text: str, top_k: int = 5) -> List[Dict[str, Any]]:
        if collection not in COLLECTIONS:
            raise ValueError(f"unknown collection: {collection}")
        if self.backend == "chroma":
            results = self._chroma.get_collection(collection).query(  # type: ignore
                query_texts=[query_text], n_results=top_k
            )
            docs = results.get("documents", [[]])[0]
            return [json.loads(d) for d in docs]
        items: List[Dict[str, Any]] = []
        path = MEMORY_DIR / f"{collection}.jsonl"
        if not path.exists():
            return []
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                d = json.loads(line)
                if query_text.lower() in json.dumps(d, ensure_ascii=False).lower():
                    items.append(d)
        return items[:top_k]


def main() -> int:
    store = MemoryStore()
    print(f"后端: {store.backend}")
    tid = store.add("tasks", {
        "date": "2026-06-15",
        "mode": "normal",
        "user_objective": "芯灵空间韧性升级 v0.4.0",
        "outcome": "完成方案 + 规范 + 4 子系统",
        "tags": ["v0.4.0", "resilience"],
        "risk_score": 6,
    })
    print(f"写入 task: {tid}")
    results = store.query("tasks", "韧性")
    print(f"检索 {len(results)} 条")
    for r in results:
        print(f"  - {r.get('user_objective')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

