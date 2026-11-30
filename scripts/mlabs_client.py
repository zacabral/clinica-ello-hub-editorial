#!/usr/bin/env python3
"""
Cliente MCP Oficial da mLabs — Ecossistema Clínica Ello 2027
Conecta o Antigravity / Claude Code ao servidor MCP da mLabs via JSON-RPC / SSE.
"""

import os
import json
import urllib.request
import urllib.error
import argparse
from typing import Dict, Any, Optional

ENV_FILE = "/home/antigravity/.env"

def load_env():
    """Carrega variáveis de ambiente de /home/antigravity/.env se não definidas."""
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    if key.strip() not in os.environ:
                        os.environ[key.strip()] = val.strip()

load_env()

MCP_URL = os.environ.get("MLABS_MCP_URL", "https://mcp.mlabs.io/mcp")
MCP_TOKEN = os.environ.get("MLABS_MCP_TOKEN", "")
DEFAULT_PROFILE_ID = os.environ.get("MLABS_PROFILE_ID", "ext_ODUzMTc4MA.ZLSXIsQLm3dgBL-Vlf3i2m")

def call_mcp_tool(tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Executa uma ferramenta no servidor MCP da mLabs via protocolo JSON-RPC sobre HTTP SSE."""
    if not MCP_TOKEN:
        raise ValueError("MLABS_MCP_TOKEN não configurado. Defina em /home/antigravity/.env")

    headers = {
        "Authorization": f"Bearer {MCP_TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }

    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            for line in body.splitlines():
                if line.startswith("data: "):
                    return json.loads(line[6:])
            return {"error": "Nenhum evento SSE data retornado", "raw": body}
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        return {"error": f"HTTP {e.code}: {e.reason}", "details": error_body}
    except Exception as e:
        return {"error": str(e)}

def parse_tool_content(response: Dict[str, Any]) -> Any:
    """Extrai e faz o parse do JSON contido no campo 'content' retornado pelo MCP."""
    if "result" in response and "content" in response["result"]:
        content_list = response["result"]["content"]
        if content_list and content_list[0].get("type") == "text":
            try:
                return json.loads(content_list[0]["text"])
            except json.JSONDecodeError:
                return content_list[0]["text"]
    return response

def get_channels(profile_id: str = DEFAULT_PROFILE_ID):
    """Lista todos os canais sociais conectados (Instagram, TikTok, YouTube, etc)."""
    resp = call_mcp_tool("list_channels", {"profileId": profile_id})
    return parse_tool_content(resp)

def get_best_times(profile_id: str = DEFAULT_PROFILE_ID, channel_id: Optional[str] = None):
    """Obtém os melhores horários de publicação sugeridos pela mLabs."""
    if not channel_id:
        channels = get_channels(profile_id)
        if isinstance(channels, list) and len(channels) > 0:
            channel_id = channels[0]["id"]
    resp = call_mcp_tool("get_best_posting_times", {"profileId": profile_id, "channelId": channel_id})
    return parse_tool_content(resp)

def get_metrics(profile_id: str = DEFAULT_PROFILE_ID, channel_id: Optional[str] = None, start_date: str = "2026-11-01", end_date: str = "2026-11-30"):
    """Extrai métricas agregadas do canal (views de reels, engajamento, crescimento)."""
    if not channel_id:
        channels = get_channels(profile_id)
        if isinstance(channels, list):
            for c in channels:
                if c.get("channel") == "instagram":
                    channel_id = c["id"]
                    break
    resp = call_mcp_tool("get_aggregated_metrics", {
        "profileId": profile_id,
        "channelId": channel_id,
        "startDate": start_date,
        "endDate": end_date
    })
    return parse_tool_content(resp)

def main():
    parser = argparse.ArgumentParser(description="Cliente MCP mLabs - Clínica Ello 2027")
    parser.add_argument("--action", choices=["channels", "best-times", "metrics"], default="metrics", help="Ação a executar")
    parser.add_argument("--channel", default="instagram", help="Canal alvo (instagram, facebook, youtube, etc)")
    parser.add_argument("--start", default="2026-11-01", help="Data início YYYY-MM-DD")
    parser.add_argument("--end", default="2026-11-30", help="Data fim YYYY-MM-DD")
    args = parser.parse_args()

    channels = get_channels(DEFAULT_PROFILE_ID)
    selected_channel_id = None
    if isinstance(channels, list):
        for c in channels:
            if c.get("channel", "").lower() == args.channel.lower():
                selected_channel_id = c["id"]
                break
        if not selected_channel_id and len(channels) > 0:
            selected_channel_id = channels[0]["id"]

    if args.action == "channels":
        print(json.dumps(channels, indent=2, ensure_ascii=False))
    elif args.action == "best-times":
        times = get_best_times(DEFAULT_PROFILE_ID, selected_channel_id)
        print(json.dumps(times, indent=2, ensure_ascii=False))
    elif args.action == "metrics":
        metrics = get_metrics(DEFAULT_PROFILE_ID, selected_channel_id, args.start, args.end)
        print(json.dumps(metrics, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
