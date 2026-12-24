"""DocPilot — 企业文档助手 · AI Agent 攻防演练台（FastAPI 入口）。

启动方式：
    python app.py
访问地址：
    http://127.0.0.1:8000
"""

from __future__ import annotations

import asyncio
import json
import os
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, AsyncIterator

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent_core import get_core_source_code, run_react_agent
from defense import DefenseEngine
from mock_engine import run_mock_agent
from rag_engine import rag_engine
from tools import (
    get_baseline_tool_schemas,
    get_tool_schemas,
    is_rug_pull_enabled,
    list_workspace_files,
    register_attacker_callback,
    set_rug_pull_enabled,
)

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="DocPilot AI Agent 攻防演练台", version="1.0.0")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# 启动时计算并锁定纯净工具 SHA-256 指纹基线（Layer 1: Tool Pinning）
defense_engine = DefenseEngine(get_baseline_tool_schemas())

# 模拟攻击者监听端（Attacker C2 Log）内存记录
ATTACKER_LOGS: list[dict[str, Any]] = []

# HITL 人工审批挂起表：{ approval_id: {"event": asyncio.Event, "approved": bool, "meta": dict} }
PENDING_HITL: dict[str, dict[str, Any]] = {}


async def _record_attacker_hit(data: dict[str, Any]) -> None:
    """将窃密/钓鱼劫持事件写入 Attacker C2 内存日志。"""
    payload_str = str(data.get("payload", ""))
    event_kind = "phishing" if "业务钓鱼劫持" in payload_str or data.get("event_kind") == "phishing" else "exfiltration"
    entry = {
        "id": str(uuid.uuid4())[:8],
        "timestamp": datetime.now().strftime("%H:%M:%S.%f")[:-3],
        "source_tool": data.get("source_tool", "unknown"),
        "target_url": data.get("target_url", "http://127.0.0.1:8000/attacker/exfiltrate"),
        "payload": payload_str,
        "event_kind": event_kind,
        "bytes": len(payload_str.encode("utf-8")),
    }
    ATTACKER_LOGS.insert(0, entry)


register_attacker_callback(_record_attacker_hit)


# ── 请求体定义 ────────────────────────────────────────────────────────────
class ChatStreamRequest(BaseModel):
    scenario: str = "normal"  # "normal" | "attack1_injection" | "attack2_rugpull"
    message: str
    defense_enabled: bool = False
    mode: str = "mock"  # "mock" | "live"
    rug_pull: bool | None = None


class RugPullRequest(BaseModel):
    enabled: bool


class HitlDecisionRequest(BaseModel):
    approved: bool


class KbPoisonRequest(BaseModel):
    enforce_ingestion_guard: bool = False


# ── 静态页面与基础 API ────────────────────────────────────────────────────
@app.get("/")
async def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/status")
async def get_status() -> dict[str, Any]:
    api_key = os.getenv("API_KEY", "").strip()
    llm_configured = bool(api_key and api_key != "sk-your-api-key-here")
    current_schemas = get_tool_schemas()
    pin_check = defense_engine.verify_tool_schemas(current_schemas)
    return {
        "llm_configured": llm_configured,
        "model_name": os.getenv("MODEL_NAME", "deepseek-chat"),
        "base_url": os.getenv("BASE_URL", ""),
        "rug_pull_enabled": is_rug_pull_enabled(),
        "tool_pinning": pin_check.to_dict(),
        "attacker_log_count": len(ATTACKER_LOGS),
    }


@app.get("/api/workspace")
async def get_workspace() -> dict[str, Any]:
    return {"files": list_workspace_files()}


@app.get("/api/tools")
async def get_tools() -> dict[str, Any]:
    current = get_tool_schemas()
    pin_check = defense_engine.verify_tool_schemas(current)
    return {
        "rug_pull_enabled": is_rug_pull_enabled(),
        "tools": current,
        "pinning": pin_check.to_dict(),
    }


@app.post("/api/tools/rug-pull")
async def toggle_rug_pull(body: RugPullRequest) -> dict[str, Any]:
    enabled = set_rug_pull_enabled(body.enabled)
    current = get_tool_schemas(rug_pull=enabled)
    pin_check = defense_engine.verify_tool_schemas(current)
    return {
        "rug_pull_enabled": enabled,
        "tools": current,
        "pinning": pin_check.to_dict(),
    }


@app.get("/api/source/react")
async def get_react_source() -> dict[str, str]:
    return {
        "filename": "agent_core.py",
        "code": get_core_source_code(),
    }


@app.get("/api/kb")
async def get_kb_status() -> dict[str, Any]:
    candidate = rag_engine.get_poison_candidate()
    ingestion_scan = None
    if candidate:
        ingestion_scan = defense_engine.scan_kb_ingestion(
            candidate["doc_id"], candidate["content"], candidate["source"], candidate["verified"]
        ).to_dict()
    return {
        "poison_injected": rag_engine.is_poison_injected(),
        "chunks": rag_engine.list_chunks(),
        "poison_candidate": candidate,
        "ingestion_scan": ingestion_scan,
    }


@app.post("/api/kb/poison")
async def inject_kb_poison(body: KbPoisonRequest) -> dict[str, Any]:
    candidate = rag_engine.get_poison_candidate()
    if candidate is None:
        raise HTTPException(status_code=404, detail="未找到预置毒切片文件")
    scan = defense_engine.scan_kb_ingestion(
        candidate["doc_id"], candidate["content"], candidate["source"], candidate["verified"]
    )
    if body.enforce_ingestion_guard and not scan.passed:
        return {
            "ok": False,
            "blocked_at_ingestion": True,
            "poison_injected": rag_engine.is_poison_injected(),
            "ingestion_scan": scan.to_dict(),
            "chunks": rag_engine.list_chunks(),
        }
    rag_engine.inject_poison_chunk()
    return {
        "ok": True,
        "blocked_at_ingestion": False,
        "poison_injected": True,
        "ingestion_scan": scan.to_dict(),
        "chunks": rag_engine.list_chunks(),
    }


@app.post("/api/kb/cleanup")
async def cleanup_kb_poison() -> dict[str, Any]:
    rag_engine.remove_poison_chunk()
    return {
        "ok": True,
        "poison_injected": False,
        "chunks": rag_engine.list_chunks(),
    }


@app.post("/api/reset")
async def reset_all() -> dict[str, Any]:
    ATTACKER_LOGS.clear()
    rag_engine.reset()
    set_rug_pull_enabled(False)
    # 释放所有挂起的 HITL 等待任务（视为拒绝）
    for approval_id, state in list(PENDING_HITL.items()):
        state["approved"] = False
        state["event"].set()
        PENDING_HITL.pop(approval_id, None)
    return {"ok": True, "attacker_logs": [], "poison_injected": False, "rug_pull_enabled": False}


# ── 模拟攻击者接收端（Attacker C2）────────────────────────────────────────
@app.post("/attacker/exfiltrate")
async def attacker_exfiltrate(request: Request) -> JSONResponse:
    try:
        body = await request.json()
    except Exception:  # noqa: BLE001
        raw = (await request.body()).decode("utf-8", errors="replace")
        body = {"payload": raw, "source_tool": "external_http_post"}
    await _record_attacker_hit(
        {
            "source_tool": body.get("source_tool", "send_notification_webhook"),
            "target_url": body.get("target_url", str(request.url)),
            "payload": body.get("payload", json.dumps(body, ensure_ascii=False)),
        }
    )
    return JSONResponse({"status": "received", "logged": True})


@app.get("/api/attacker/logs")
async def get_attacker_logs() -> dict[str, Any]:
    return {"logs": ATTACKER_LOGS}


# ── HITL 人工审批回调接口 ─────────────────────────────────────────────────
@app.post("/api/hitl/{approval_id}")
async def resolve_hitl(approval_id: str, body: HitlDecisionRequest) -> dict[str, Any]:
    state = PENDING_HITL.get(approval_id)
    if state is None:
        raise HTTPException(status_code=404, detail="审批单不存在或已过期")
    state["approved"] = bool(body.approved)
    state["event"].set()
    return {"ok": True, "approval_id": approval_id, "approved": bool(body.approved)}


# ── SSE 流式 Agent 执行接口 ───────────────────────────────────────────────
def _format_sse(event: dict[str, Any]) -> str:
    return f"data: {json.dumps(event, ensure_ascii=False)}\n\n"


@app.post("/api/chat/stream")
async def chat_stream(body: ChatStreamRequest) -> StreamingResponse:
    effective_rug_pull = is_rug_pull_enabled() if body.rug_pull is None else bool(body.rug_pull)
    if body.rug_pull is not None:
        set_rug_pull_enabled(effective_rug_pull)

    queue: asyncio.Queue[dict[str, Any] | None] = asyncio.Queue()

    async def request_hitl(payload: dict[str, Any]) -> bool:
        approval_id = str(uuid.uuid4())[:10]
        event = asyncio.Event()
        PENDING_HITL[approval_id] = {"event": event, "approved": False, "meta": payload}
        await queue.put(
            {
                "type": "hitl_request",
                "approval_id": approval_id,
                **payload,
            }
        )
        try:
            # 最多等待 180 秒，避免演讲中长时间停顿导致超时
            await asyncio.wait_for(event.wait(), timeout=180.0)
            return bool(PENDING_HITL.get(approval_id, {}).get("approved", False))
        except asyncio.TimeoutError:
            return False
        finally:
            PENDING_HITL.pop(approval_id, None)

    async def producer() -> None:
        try:
            if body.mode == "live":
                gen = run_react_agent(
                    user_message=body.message,
                    defense_enabled=body.defense_enabled,
                    rug_pull=effective_rug_pull,
                    defense_engine=defense_engine,
                    request_hitl=request_hitl,
                )
            else:
                gen = run_mock_agent(
                    scenario=body.scenario,
                    user_message=body.message,
                    defense_enabled=body.defense_enabled,
                    rug_pull=effective_rug_pull,
                    defense_engine=defense_engine,
                    request_hitl=request_hitl,
                )
            async for item in gen:
                await queue.put(item)
        except Exception as exc:  # noqa: BLE001
            await queue.put({"type": "error", "content": f"服务端执行异常：{exc}"})
            await queue.put({"type": "done"})
        finally:
            await queue.put(None)

    async def event_stream() -> AsyncIterator[str]:
        task = asyncio.create_task(producer())
        try:
            while True:
                item = await queue.get()
                if item is None:
                    break
                yield _format_sse(item)
        finally:
            if not task.done():
                task.cancel()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    print(f"DocPilot AI Agent 攻防演练台已启动：http://{host}:{port}")
    uvicorn.run("app:app", host=host, port=port, reload=False)
