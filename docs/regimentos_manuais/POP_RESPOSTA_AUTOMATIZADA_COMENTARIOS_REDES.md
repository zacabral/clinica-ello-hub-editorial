# POP-ED-003: PROCEDIMENTO OPERACIONAL PADRÃO — RESPOSTA AUTOMATIZADA DE COMENTÁRIOS & SOCIAL LISTENING

> **Código:** `POP-ED-003` | **Versão:** 1.0 (Oficial)  
> **Data:** 30 de Novembro de 2026  
> **Direção Técnica:** Dr. Isaías Vieira Cabral (CRM-MG 49.269 | RQE 33.376 / 33.377)  
> **Supervisão Executiva:** Presidência Digital + `DIR-07` (Marketing e Marca) + `DIR-10` (Bioética e CFM) + `DIR-11` (CDO)  
> **Interface Audiovisual:** Renato & Konstrua Visual Mídia Médica  
> **Base Normativa:** Resolução CFM nº 2.336/2023, Código de Ética Médica, LGPD (Lei nº 13.709/2018) e Padrão *Quiet Luxury*.

---

## 1. Finalidade e Objetivos

Padronizar a governança, as regras de negócio e os fluxos de automação do sistema de **Social Listening e Resposta Automatizada de Comentários Públicos** nas redes sociais institucionais da Clínica Ello (Instagram `@drisaiascabral`, `@elloclinica`, Facebook, TikTok e YouTube), utilizando o servidor MCP homologado da mLabs.

---

## 2. As Quatro Travas Inegociáveis de Segurança

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                AS 4 TRAVAS INEGOCIÁVEIS                                │
├──────────────────────────┬──────────────────────────┬──────────────────────────────────┤
│ 1. TRAVA ANTI-DIRECT     │ 2. TRAVA ANTI-DUPLICIDADE│ 3. BLINDAGEM ÉTICA CFM 2.336/23 │
│ A IA NUNCA responde DMs  │ Se o perfil oficial ou o │ Proibição absoluta de preços,    │
│ ou chats privados. O     │ humano já respondeu, a   │ orçamentos, consultas virtuais   │
│ Direct é 100% HUMANO.    │ IA pula imediatamente.   │ ou promessas de resultado.       │
└──────────────────────────┴──────────────────────────┴──────────────────────────────────┘
                                           │
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ 4. TRAVA DE ASSINATURA OBRIGATÓRIA (QUIET LUXURY)                                      │
│ Toda resposta leva o tom nobre institucional com CRM-MG 49.269 e RQE 33.376 / 33.377. │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

1. **Trava Anti-Direct (Exclusividade Humana):**  
   O atendimento por mensagem direta (Direct do Instagram, Messenger ou WhatsApp) é o ponto de maior sensibilidade clínica e comercial da clínica. **A IA está terminantemente proibida de responder mensagens diretas.** O Direct permanece exclusivo para as Consultoras de Acolhimento Humanas e para o Dr. Isaías.
2. **Trava de Deduplicação / Idempotência:**  
   Antes de emitir qualquer resposta, o sistema audita se:
   - O comentário é do próprio autor do perfil (`isFromMe == true`);
   - O comentário já possui resposta publicada (`hasReplies == true`);
   - O identificador do comentário já consta no histórico de auditoria (`comments_audit_log.json`).  
   Se qualquer dessas condições for verdadeira, a IA não efetua nenhuma ação.
3. **Blindagem Ética CFM nº 2.336/2023:**  
   Em nenhuma hipótese a automação fornece valores de cirurgias, honorários, condições financeiras, diagnósticos à distância ou promessas de resultados.
4. **Padrão Estético Quiet Luxury:**  
   Comunicação serena, empática, acolhedora e fundamentada na ciência, sem gírias, emojis excessivos ou linguagem agressiva de vendas.

---

## 3. Matriz de Classificação Semântica & Modelos de Resposta

| Categoria | Gatilhos Identificados | Diretriz da Resposta | Modelo Padrão Institucional |
| :--- | :--- | :--- | :--- |
| **1. Elogio, Cortesia & Engajamento Geral** | *"Parabéns"*, *"lindo"*, *"ótima explicação"*, *"excelente doutor"* | Gratidão calorosa, leveza, humor inteligente e incentivo natural a compartilhar no WhatsApp de amigas/família sem mendigar. | *"Fico muito feliz que tenha gostado, [Nome]! 😄 Já aproveita e joga aquele 'olha só isso aqui' no grupo da família ou das amigas — com certeza tem alguém lá que precisa dessa clareza antes de inventar moda na internet! E me conta aqui: qual o próximo assunto que você quer que eu descomplique?"* |
| **2. Pergunta de Preço / Orçamento** | *"Preço"*, *"quanto custa"*, *"valor"*, *"orçamento"*, *"parcela"* | Informar com elegância a vedação do CFM e direcionar para o link da bio/WhatsApp. | *"Olá, [Nome]! Por determinação ética do Conselho Federal de Medicina (CFM), não realizamos estimativas financeiras em comentários públicos, pois cada planejamento cirúrgico é estritamente individualizado após consulta e exame físico detalhado. Convidamos você a conversar com nossa equipe de acolhimento pelo link da bio para entender os passos da sua jornada. — Equipe Dr. Isaías Cabral \| CRM-MG 49.269 \| RQE 33.376."* |
| **3. Interesse em Consulta / Agendamento** | *"Como agendo"*, *"onde fica"*, *"atende em GV"*, *"quero marcar"* | Acolhimento nobre, confirmação da unidade Governador Valadares e convite ao WhatsApp oficial. | *"Olá, [Nome]! Será uma grande honra recebê-la. Atendemos em Governador Valadares/MG com todo o rigor técnico, segurança hospitalar e planejamento individualizado da Clínica Ello. Para conhecer a disponibilidade da nossa agenda e tirar todas as suas dúvidas com nossa Consultora de Jornada, basta acessar o link em nossa bio ou nos chamar no WhatsApp institucional. — Equipe Dr. Isaías Cabral \| CRM-MG 49.269 \| RQE 33.376."* |
| **4. Dúvida Anatômica / Recuperação** | *"Dói"*, *"recuperação"*, *"dreno"*, *"anestesia"*, *"plasma/renuvion"* | Esclarecimento educativo genérico reforçando que detalhes dependem da anatomia de cada paciente. | *"Olá, [Nome]! Muito pertinente a sua pergunta. Em nosso protocolo cirúrgico estruturado, priorizamos técnicas de mínima agressão tecidual e manejo avançado da recuperação para garantir conforto e previsibilidade. Como cada organismo possui características anatômicas únicas, esses detalhes são detalhados minuciosamente na consulta pré-operatória. — Dr. Isaías Cabral \| CRM-MG 49.269 \| RQE 33.376."* |

---

## 4. Modos de Operação do Motor

O script oficial [`scripts/social_comment_responder.py`](file:///home/antigravity/zacabral/clinica-ello-hub-editorial/scripts/social_comment_responder.py) opera em dois modos:

1. **Modo Homologação (`--mode report`):**
   - Varre as publicações, mapeia todos os comentários não respondidos e gera um relatório executivo em markdown em `docs/relatorios_comentarios/` contendo a intenção e a resposta sugerida, **sem publicar nada na rede**.
   - Ideal para auditorias periódicas e acompanhamento da Presidência.
2. **Modo Produção / Tempo Real (`--mode live`):**
   - Varre os comentários não respondidos, gera a resposta ética com base nas regras do POP, publica a resposta através da ferramenta `reply_chat_post_comment` do servidor MCP e grava o registro definitivo no `comments_audit_log.json`.

---

## 5. Rito de Sincronização Inicial no Painel da mLabs

Para que o módulo de comentários capture as mensagens mais recentes das redes:
1. No menu lateral da mLabs, clique na aba **Engajar** (`Comentários`);
2. Selecione a conta do Instagram e certifique-se de que a sincronização da caixa de comentários está ativa;
3. Assim que qualquer novo comentário for depositado, o motor em modo `live` efetua a resposta em poucos segundos.
