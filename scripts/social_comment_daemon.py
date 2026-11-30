#!/usr/bin/env python3
"""
Daemon de Monitoramento e Resposta Automatizada de Comentários em Tempo Real — Clínica Ello 2027
Executa varredura contínua com travas estritas contra conflito de resposta e idempotência absoluta.
"""

import time
import os
import sys
from datetime import datetime

# Adiciona o diretório de scripts ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_comment_responder import run_pipeline

LOG_FILE = "/home/antigravity/zacabral/clinica-ello-hub-editorial/scripts/daemon_responder.log"
POLL_INTERVAL_SECONDS = 60  # Ciclo de varredura a cada 60 segundos

def log_msg(msg: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] {msg}"
    print(formatted)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(formatted + "\n")

def main():
    log_msg("=== DAEMON DE COMENTÁRIOS DA CLÍNICA ELLO INICIADO (MODO LIVE / TEMPO REAL) ===")
    log_msg("Travas ativas: Anti-Direct [ATIVA], Anti-Duplicidade [ATIVA], Blindagem CFM [ATIVA]")

    while True:
        try:
            report_path, pendentes, ignorados = run_pipeline(mode="live")
            if pendentes > 0:
                log_msg(f"Varredura concluída: {pendentes} novos comentários tratados e respondidos | {ignorados} já respondidos ignorados.")
            else:
                log_msg(f"Varredura periódica: Fila limpa (0 comentários pendentes | {ignorados} já respondidos ignorados).")
        except Exception as e:
            log_msg(f"ERRO durante o ciclo do daemon: {e}")

        time.sleep(POLL_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
