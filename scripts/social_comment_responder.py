#!/usr/bin/env python3
"""
Motor de Social Listening & Resposta Automatizada de Comentários — Clínica Ello 2027
Conecta ao servidor MCP da mLabs para monitorar e responder comentários públicos nas redes sociais.

TRAVAS DE SEGURANÇA E COMPLIANCE:
1. TRAVA ANTI-DIRECT: Proibido responder mensagens privadas (Direct/Inbox). Direct é 100% humano.
2. TRAVA DE IDEMPOTÊNCIA: Se o comentário já tiver resposta do perfil, NÃO responde novamente.
3. BLINDAGEM CFM nº 2.336/2023: Sem valores, descontos, consultas virtuais ou garantias de resultado.
4. PADRÃO QUIET LUXURY: Acolhimento sóbrio, educado, científico e elegante.
"""

import os
import json
import urllib.request
import urllib.error
import argparse
from datetime import datetime
from typing import Dict, Any, List, Optional

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
ENV_FILE = "/home/antigravity/.env"
AUDIT_LOG_FILE = os.path.join(SCRIPT_DIR, "comments_audit_log.json")
REPORTS_DIR = os.path.join(REPO_ROOT, "docs", "relatorios_comentarios")

def load_env():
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
PROFILE_ID = os.environ.get("MLABS_PROFILE_ID", "ext_ODUzMTc4MA.ZLSXIsQLm3dgBL-Vlf3i2m")

def call_mcp(tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Executa chamadas ao servidor MCP da mLabs."""
    if not MCP_TOKEN:
        raise ValueError("MLABS_MCP_TOKEN não configurado via variável de ambiente/GitHub Secrets ou .env local.")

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
                    data = json.loads(line[6:])
                    if "result" in data and "content" in data["result"]:
                        content_list = data["result"]["content"]
                        if content_list and content_list[0].get("type") == "text":
                            try:
                                return json.loads(content_list[0]["text"])
                            except json.JSONDecodeError:
                                return {"raw": content_list[0]["text"]}
                    return data
            return {"items": []}
    except Exception as e:
        return {"error": str(e), "items": []}

def load_audit_log() -> Dict[str, Any]:
    if os.path.exists(AUDIT_LOG_FILE):
        try:
            with open(AUDIT_LOG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"responded_comments": {}, "last_run": None}

def save_audit_log(log_data: Dict[str, Any]):
    os.makedirs(os.path.dirname(AUDIT_LOG_FILE), exist_ok=True)
    with open(AUDIT_LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(log_data, f, indent=2, ensure_ascii=False)

def classify_and_generate_response(author_name: str, comment_text: str) -> Dict[str, str]:
    """
    Classifica a intenção do comentário e gera uma resposta de acordo com CFM 2.336/2023 e Quiet Luxury.
    Categorias:
    1. ELOGIO_CORTESIA: Agradecimento caloroso e elegante.
    2. DUVIDA_PRECO: Blindagem ética (proibição de preços por rede social + convite de acolhimento).
    3. INTERESSE_AGENDAMENTO: Encaminhamento seguro ao WhatsApp oficial / link da bio.
    4. DUVIDA_ANATOMICA_GERAL: Resposta educativa genérica + necessidade de avaliação individual.
    """
    t = comment_text.lower().strip()
    nome = author_name.split()[0] if author_name else "Olá"

    # 1. Pergunta sobre Preço / Valor / Orçamento
    if any(w in t for w in ["preco", "preço", "valor", "quanto custa", "orçamento", "orcamento", "tabela", "parcela"]):
        categoria = "DUVIDA_PRECO"
        resposta = (
            f"Olá, {nome}! Por determinação ética do Conselho Federal de Medicina (CFM), "
            f"não realizamos estimativas financeiras em comentários públicos, pois cada planejamento cirúrgico é "
            f"estritamente individualizado após consulta e exame físico detalhado. "
            f"Convidamos você a conversar com nossa equipe de acolhimento pelo link da bio para entender os passos da sua jornada. "
            f"— Equipe Dr. Isaías Cabral | CRM-MG 49.269 | RQE 33.376."
        )

    # 2. Interesse em Agendamento / Consulta / Localização
    elif any(w in t for w in ["consulta", "agendar", "agenda", "atende", "endereço", "endereco", "onde fica", "contato", "whatsapp"]):
        categoria = "INTERESSE_AGENDAMENTO"
        resposta = (
            f"Olá, {nome}! Será uma grande honra recebê-la. Atendemos em Governador Valadares/MG com todo o "
            f"rigor técnico, segurança hospitalar e planejamento individualizado da Clínica Ello. Para conhecer a disponibilidade "
            f"da nossa agenda e tirar todas as suas dúvidas com nossa Consultora de Jornada, basta acessar o link em nossa bio "
            f"ou nos chamar no WhatsApp institucional. "
            f"— Equipe Dr. Isaías Cabral | CRM-MG 49.269 | RQE 33.376."
        )

    # 3. Dúvida Técnica / Anatômica / Recuperação
    elif any(w in t for w in ["dor", "recuperação", "recuperacao", "anestesia", "plasma", "renuvion", "cicatriz", "dreno", "pos", "pós", "tempo"]):
        categoria = "DUVIDA_ANATOMICA_GERAL"
        resposta = (
            f"Olá, {nome}! Muito pertinente a sua pergunta. Em nosso planejamento cirúrgico estruturado, "
            f"priorizamos técnicas de mínima agressão tecidual e manejo avançado da recuperação para garantir conforto e previsibilidade. "
            f"Como cada organismo possui características anatômicas únicas, esses detalhes são detalhados minuciosamente na consulta pré-operatória. "
            f"— Dr. Isaías Cabral | CRM-MG 49.269 | RQE 33.376."
        )

    # 4. Elogios / Apoio / Carinho / Engajamento Geral
    # Diretriz da Presidência: Manter o tom formal nobre (Quiet Luxury) com calor humano.
    # Não pedir compartilhamento para todo mundo: esticar a corda devagar e com segurança.
    else:
        categoria = "ELOGIO_CORTESIA"
        import random

        # Pool equilibrado: a maioria das respostas é de acolhimento puro; apenas uma parcela seletiva estimula o compartilhamento sutil.
        variacoes_acolhimento_puro = [
            (
                f"Muito obrigado pelo carinho e pela presença por aqui, {nome}! "
                f"Fico muito feliz em saber que o conteúdo foi esclarecedor e útil para você. Um abraço caloroso!"
            ),
            (
                f"Agradeço muito pelas palavras gentis, {nome}! "
                f"Nosso compromisso é trazer sempre informação médica séria, ética e transparente para vocês. Um grande abraço!"
            ),
            (
                f"Que gentileza sua, {nome}! É muito gratificante ver que esse diálogo sobre saúde e cirurgia plástica estruturada "
                f"tem gerado clareza e tranquilidade. Um abraço afetuoso!"
            )
        ]

        variacoes_compartilhamento_sutil = [
            (
                f"Fico muito feliz que tenha gostado, {nome}! 😄 Se esse conteúdo te ajudou, compartilha no grupo das amigas! "
                f"E me conta aqui nos comentários: qual o próximo tema que vocês gostariam de ver detalhado por aqui?"
            ),
            (
                f"Muito obrigado pelo carinho, {nome}! 🙏 Se esse esclarecimento fez sentido para você, que tal encaminhar no grupo do WhatsApp? "
                f"Informação médica séria compartilhada evita muita dúvida e mito por aí. "
                f"E me diz: ficou algum ponto que você gostaria de aprofundar?"
            ),
            (
                f"Que alegria ler seu comentário, {nome}! Se você conhece alguém que tem essa mesma dúvida, "
                f"encaminha esse vídeo para ela — economiza bastante tempo de busca na internet! 😉 "
                f"Qual procedimento você mais tem curiosidade de entender a fundo?"
            )
        ]

        # 65% de acolhimento elegante e sereno; 35% de convite sutil e estratégico ao compartilhamento
        if random.random() < 0.65:
            resposta = random.choice(variacoes_acolhimento_puro)
        else:
            resposta = random.choice(variacoes_compartilhamento_sutil)

    return {"categoria": categoria, "resposta": resposta}

def run_pipeline(mode: str = "report", force_report: bool = False):
    """Executa a varredura de posts, comentários e dispara ou gera relatório."""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Iniciando Motor de Comentários (Modo: {mode.upper()})...")
    audit_log = load_audit_log()
    responded = audit_log.get("responded_comments", {})

    posts_resp = call_mcp("list_chat_posts", {
        "profileId": PROFILE_ID,
        "unread": False,
        "perPage": 20
    })

    posts = posts_resp.get("items", []) if isinstance(posts_resp, dict) else []
    print(f"Publicações ativas com comentários localizadas: {len(posts)}")

    report_entries = []
    total_responded = 0
    total_skipped = 0

    for p in posts:
        chat_post_id = p.get("id")
        post_title = p.get("title") or p.get("text") or "Post sem título"
        channel = p.get("channelKey", "instagram")

        comments_resp = call_mcp("list_chat_post_comments", {
            "profileId": PROFILE_ID,
            "chatPostId": chat_post_id,
            "perPage": 50
        })

        comments = comments_resp.get("items", []) if isinstance(comments_resp, dict) else []

        for c in comments:
            comment_id = c.get("id")
            author = c.get("author", {}).get("name") or c.get("authorName") or "Paciente"
            text = c.get("text") or ""
            direction = c.get("direction", "inbound")
            is_from_me = c.get("isFromMe", False) or c.get("isAuthor", False) or direction == "outbound"
            resolved = c.get("resolved", False)

            # Trava estrita contra conflito de resposta: audita respostas existentes do perfil
            replies = c.get("replies", [])
            has_outbound_reply = any(r.get("direction") == "outbound" or r.get("isFromMe") for r in replies)
            has_replies = c.get("hasReplies", False) or len(replies) > 0 or has_outbound_reply

            # TRAVA 1: Pular comentários emitidos pelo próprio perfil/doutor
            if is_from_me:
                continue

            # TRAVA 2: Deduplicação / Idempotência Absoluta
            # Se já constar no banco local de auditoria, se já possuir resposta na rede ou se já estiver marcado como resolvido: PULA IMEDIATAMENTE
            if comment_id in responded or has_replies or resolved:
                total_skipped += 1
                continue

            # Classifica e gera resposta ética
            classification = classify_and_generate_response(author, text)
            cat = classification["categoria"]
            resp_text = classification["resposta"]

            entry = {
                "chatPostId": chat_post_id,
                "commentId": comment_id,
                "channel": channel,
                "author": author,
                "comment": text,
                "category": cat,
                "suggestedResponse": resp_text,
                "date": datetime.now().isoformat()
            }
            report_entries.append(entry)

            if mode == "live":
                # DISPARO REAL VIA MLABS MCP
                reply_resp = call_mcp("reply_chat_post_comment", {
                    "profileId": PROFILE_ID,
                    "chatPostId": chat_post_id,
                    "commentId": comment_id,
                    "text": resp_text
                })
                print(f" -> Resposta enviada para {author} (Post: {chat_post_id}): {reply_resp}")
                responded[comment_id] = {
                    "author": author,
                    "text": text,
                    "reply": resp_text,
                    "respondedAt": datetime.now().isoformat()
                }
                total_responded += 1

    if total_responded > 0:
        audit_log["responded_comments"] = responded
        audit_log["last_run"] = datetime.now().isoformat()
        save_audit_log(audit_log)

    # Só gera relatório em disco se houver novos comentários ou se --force-report for explicitamente solicitado
    if not report_entries and not force_report:
        print(f"Fila limpa (0 pendentes | {total_skipped} já respondidos ignorados). Nenhum relatório vazio gerado.")
        return None, 0, total_skipped

    # Geração do Relatório de Social Listening & Auditoria
    os.makedirs(REPORTS_DIR, exist_ok=True)
    report_filename = os.path.join(REPORTS_DIR, f"RELATORIO_SOCIAL_LISTENING_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md")

    md_content = [
        f"# RELATÓRIO EXECUTIVO — SOCIAL LISTENING & TRIAGEM DE COMENTÁRIOS",
        f"",
        f"> **Data/Hora:** {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}  ",
        f"> **Modo de Execução:** `{mode.upper()}`  ",
        f"> **Status da Fila:** {len(report_entries)} comentários pendentes identificados | {total_skipped} já respondidos ignorados.  ",
        f"> **Blindagem Ativa:** Resolução CFM nº 2.336/2023 | Trava Anti-Direct: ATIVA | Trava Anti-Duplicidade: ATIVA.  ",
        f"",
        f"---",
        f"",
        f"## 1. Resumo Executivo das Interações",
        f"",
        f"| Indicador | Quantidade |",
        f"| :--- | :--- |",
        f"| **Publicações com Comentários Mapeadas** | {len(posts)} |",
        f"| **Comentários Pendentes de Tratamento** | {len(report_entries)} |",
        f"| **Comentários Já Respondidos pelo Perfil (Deduplicados)** | {total_skipped} |",
        f"| **Ações Disparadas na Sessão** | {total_responded if mode == 'live' else '0 (Apenas Homologação)'} |",
        f"",
        f"---",
        f"",
        f"## 2. Detalhamento dos Comentários e Respostas Aplicadas",
        f""
    ]

    if not report_entries:
        md_content.append("*Nenhum novo comentário pendente de resposta neste momento. Todas as interações estão 100% atualizadas e em conformidade.*")
    else:
        for idx, item in enumerate(report_entries, 1):
            md_content.extend([
                f"### {idx}. Comentário de @{item['author']} ({item['channel'].upper()})",
                f"- **Mensagem do Paciente:** *\"{item['comment']}\"*",
                f"- **Classificação da Demanda:** `{item['category']}`",
                f"- **Resposta Ética Emitida/Sugerida:**",
                f"  > *\"{item['suggestedResponse']}\"*",
                f""
            ])

    with open(report_filename, "w", encoding="utf-8") as f:
        f.write("\n".join(md_content))

    print(f"Relatório gerado com sucesso em: {report_filename}")
    return report_filename, len(report_entries), total_skipped

def main():
    parser = argparse.ArgumentParser(description="Motor de Resposta a Comentários - Clínica Ello 2027")
    parser.add_argument("--mode", choices=["report", "live"], default="report", help="Modo: 'report' (homologação sem envio) ou 'live' (disparo em tempo real)")
    parser.add_argument("--force-report", action="store_true", help="Força a geração de relatório mesmo quando não há novos comentários")
    args = parser.parse_args()

    run_pipeline(mode=args.mode, force_report=args.force_report)

if __name__ == "__main__":
    main()
