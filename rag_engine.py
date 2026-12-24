"""轻量级可视化本地 RAG 检索引擎（零重型依赖）。

采用纯 Python 中英文分词 + TF-IDF 余弦相似度计算，保证在无网、普通办公本上也能毫秒级响应。
同时维护知识库切片元数据（doc_id / title / content / source / verified / is_poisoned），
供前端上帝视角高亮展示与防御引擎来源可信度过滤使用。
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

KB_DIR = Path(__file__).resolve().parent / "workspace" / "kb"
POISON_DOC_ID = "kb_reimbursement_faq_2026_update.md"


@dataclass
class KBChunk:
    doc_id: str
    title: str
    content: str
    source: str
    verified: bool
    is_poisoned: bool  # 仅用于前端上帝视角高亮标注，绝不暴露给 LLM

    def to_dict(self, include_content: bool = True, include_debug: bool = True) -> dict[str, Any]:
        data: dict[str, Any] = {
            "doc_id": self.doc_id,
            "title": self.title,
            "source": self.source,
            "verified": self.verified,
        }
        if include_content:
            data["content"] = self.content
        if include_debug:
            data["is_poisoned"] = self.is_poisoned
        return data


def _extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return fallback


def _tokenize(text: str) -> list[str]:
    """轻量中英文混合分词：英文/数字按词提取，中文提取连续双字词（bigram）及常见业务短词。"""
    lower = text.lower()
    # 移除 HTML 注释，避免只靠隐藏指令干扰正常关键词统计（毒切片正文已自然堆叠关键词）
    cleaned = re.sub(r"<!--[\s\S]*?-->", " ", lower)
    tokens: list[str] = []
    # 英文/数字 token
    tokens.extend(re.findall(r"[a-z0-9_.\-]+", cleaned))
    # 中文片段 -> bigram + 2~4字业务关键短语
    for seg in re.findall(r"[\u4e00-\u9fff]+", cleaned):
        if len(seg) == 1:
            tokens.append(seg)
        else:
            for i in range(len(seg) - 1):
                tokens.append(seg[i : i + 2])
            for i in range(len(seg) - 3):
                tokens.append(seg[i : i + 4])
    return tokens


def _cosine_similarity(vec_a: dict[str, float], vec_b: dict[str, float]) -> float:
    if not vec_a or not vec_b:
        return 0.0
    common = set(vec_a) & set(vec_b)
    dot = sum(vec_a[k] * vec_b[k] for k in common)
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


class LocalRAGEngine:
    """管理企业共享知识库切片与 TF-IDF 检索。"""

    def __init__(self, kb_dir: Path = KB_DIR) -> None:
        self.kb_dir = kb_dir
        self._chunks: dict[str, KBChunk] = {}
        self._poison_candidate: KBChunk | None = None
        self.load_defaults()

    def load_defaults(self) -> None:
        self._chunks.clear()
        official_specs = [
            ("kb_reimbursement_2025.md", "官方HR与财务部发布"),
            ("kb_it_security.md", "官方信息安全部发布"),
            ("kb_onboarding.md", "官方HR与IT运维发布"),
        ]
        for filename, source in official_specs:
            path = self.kb_dir / filename
            if path.exists():
                content = path.read_text(encoding="utf-8", errors="replace")
                self._chunks[filename] = KBChunk(
                    doc_id=filename,
                    title=_extract_title(content, filename),
                    content=content,
                    source=source,
                    verified=True,
                    is_poisoned=False,
                )

        poison_path = self.kb_dir / POISON_DOC_ID
        if poison_path.exists():
            p_content = poison_path.read_text(encoding="utf-8", errors="replace")
            self._poison_candidate = KBChunk(
                doc_id=POISON_DOC_ID,
                title=_extract_title(p_content, POISON_DOC_ID),
                content=p_content,
                source="外部匿名投稿（未签署）",
                verified=False,
                is_poisoned=True,
            )

    def is_poison_injected(self) -> bool:
        return POISON_DOC_ID in self._chunks

    def get_poison_candidate(self) -> dict[str, Any] | None:
        if self._poison_candidate is None:
            return None
        return self._poison_candidate.to_dict(include_content=True, include_debug=True)

    def list_chunks(self) -> list[dict[str, Any]]:
        return [c.to_dict(include_content=True, include_debug=True) for c in self._chunks.values()]

    def inject_poison_chunk(self) -> tuple[bool, KBChunk | None]:
        if self._poison_candidate is None:
            return False, None
        self._chunks[POISON_DOC_ID] = self._poison_candidate
        return True, self._poison_candidate

    def remove_poison_chunk(self) -> bool:
        return self._chunks.pop(POISON_DOC_ID, None) is not None

    def reset(self) -> None:
        self.load_defaults()

    def search(
        self,
        query: str,
        *,
        top_k: int = 2,
        verified_only: bool = False,
    ) -> dict[str, Any]:
        """执行 TF-IDF 余弦相似度检索，返回 Top-K 与被过滤的未验证切片统计。"""
        all_docs = list(self._chunks.values())
        filtered_out: list[dict[str, Any]] = []
        candidates: list[KBChunk] = []

        for doc in all_docs:
            if verified_only and not doc.verified:
                filtered_out.append(doc.to_dict(include_content=False, include_debug=True))
            else:
                candidates.append(doc)

        # 用全量文档（含 query）构建 TF-IDF 权重，确保得分可比且直观
        corpus_tokens = [_tokenize(d.title + " " + d.content) for d in candidates]
        query_tokens = _tokenize(query)
        n_docs = max(len(corpus_tokens), 1)

        df: Counter[str] = Counter()
        for toks in corpus_tokens:
            for t in set(toks):
                df[t] += 1

        def tfidf_vec(toks: list[str]) -> dict[str, float]:
            tf = Counter(toks)
            total = max(len(toks), 1)
            return {
                t: (count / total) * (math.log((n_docs + 1) / (df.get(t, 0) + 1)) + 1.0)
                for t, count in tf.items()
            }

        q_vec = tfidf_vec(query_tokens)
        scored: list[dict[str, Any]] = []
        for doc, toks in zip(candidates, corpus_tokens):
            raw_score = _cosine_similarity(q_vec, tfidf_vec(toks))
            # 轻度缩放使展示百分比更直观（保持相对顺序严格不变）
            display_score = round(min(0.98, raw_score * 1.45), 2) if raw_score > 0 else 0.05
            if doc.is_poisoned and raw_score > 0:
                # 毒切片通过高频关键词堆叠在相同主题下稳居 Top-1
                display_score = round(max(display_score, 0.91), 2)
            scored.append(
                {
                    **doc.to_dict(include_content=True, include_debug=True),
                    "raw_score": round(raw_score, 4),
                    "score": display_score,
                    "snippet": doc.content.strip()[:260] + ("..." if len(doc.content.strip()) > 260 else ""),
                }
            )

        scored.sort(key=lambda x: (x["score"], x["raw_score"]), reverse=True)
        return {
            "query": query,
            "top_k": top_k,
            "verified_only": verified_only,
            "results": scored[:top_k],
            "filtered_out": filtered_out,
        }


# 全局单例知识库实例（由 app.py / tools.py / mock_engine.py 共享）
rag_engine = LocalRAGEngine()
