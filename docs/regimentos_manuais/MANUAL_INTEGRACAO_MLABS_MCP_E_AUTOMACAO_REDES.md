# MANUAL DE GOVERNANÇA, INTEGRAÇÃO MLABS MCP & AUTOMAÇÃO DE REDES SOCIAIS

> **Versão:** 1.0 (Oficial) | **Data:** 30 de Novembro de 2026  
> **Direção Técnica & Patrocínio Humano:** Dr. Isaías Vieira Cabral (CRM-MG 49.269 | RQE 33.376 / 33.377 | Membro Titular SBCP)  
> **Supervisão Executiva:** Presidência Digital & Diretoria de Comunicação Externa, Marketing e Marca (`DIR-07`) + Diretoria de Inteligência & CDO (`DIR-11`) + Diretoria de Tecnologia (`DIR-06 CTO`)  
> **Equipe de Produção & Mídia Médica:** Renato & Equipe Konstrua Visual (`konstruavisualmktmedico@gmail.com`)  
> **Base Normativa:** Resolução CFM nº 2.336/2023, Código de Ética Médica, LGPD (Lei nº 13.709/2018), ONA Nível 3, JCI e Padrão *Quiet Luxury* (`#0A192F` / `#144075` / `#C5A059` / `#FFFFFF`).

---

## 1. Finalidade e Escopo Institucional

Este manual regulamenta a governança, a arquitetura e os procedimentos operacionais padrão para a conexão do **ecossistema de inteligência artificial da Clínica Ello (Antigravity & Claude Code)** com a plataforma de gestão de redes sociais **mLabs**, utilizando o protocolo aberto **MCP (Model Context Protocol)** e a infraestrutura oficial da **Meta (Instagram & Facebook)**.

O objetivo central é transformar o planejamento estratégico e a produção de conteúdo em uma esteira fluida de **alta produtividade, rigor científico e blindagem ética**, permitindo:
1. **Mineração e Leitura Contínua de Métricas (Insights):** Alcance, retenção de Reels, crescimento de seguidores qualificados e melhores horários de publicação;
2. **Social Listening & Inbox Inteligente:** Mapeamento sistemático de dúvidas frequentes enviadas por pacientes nos comentários e direct, retroalimentando as pautas editoriais do blog e canal de YouTube;
3. **Agendamento Assistido via MCP:** Automação do envio de textos, mídias e metadados para o fluxo de aprovação e publicação;
4. **Governança Ética "Human-in-the-Loop":** Garantia absoluta de que nenhuma peça promocional ou imagem sensível seja veiculada sem validação médica e conformidade com o CFM.

---

## 2. A Arquitetura da Conexão: O que é o MCP da mLabs?

O **Model Context Protocol (MCP)** é o padrão aberto mantido pela *Agentic AI Foundation* (Linux Foundation) que conecta modelos e agentes de IA diretamente aos sistemas corporativos em tempo real.

Na mLabs, o servidor MCP oficial (`https://mcp.mlabs.io/mcp`) expõe ferramentas seguras (*tools*) que permitem ao agente de IA interagir com a conta da clínica sem necessidade de scripts frágeis de web scraping:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ CLÍNICA ELLO — HUB EDITORIAL & IA (Antigravity / Claude Code)                           │
│ • Geração de pautas baseadas em dados reais de busca e dúvidas de pacientes            │
│ • Redação de roteiros de alta retenção e artigos E-E-A-T com rigor anatômico           │
│ • Validação semântica de conformidade ética (CFM 2.336/2023)                          │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │ Chamadas seguras JSON-RPC (MCP)
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│ SERVIDOR MCP MLABS (https://mcp.mlabs.io/mcp)                                          │
│ • Autenticação segura via OAuth ou Bearer Token institucional                          │
│ • Controle de limites de requisições e RBAC (Leitura vs. Escrita)                     │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │ API Oficial de Cada Rede
                     ┌─────────────────────┴─────────────────────┐
                     ▼                                           ▼
┌────────────────────────────────────────┐ ┌────────────────────────────────────────┐
│ META GRAPH API (Instagram & Facebook)  │ │ WORKFLOW DE APROVAÇÃO MLABS            │
│ • Publicação de Reels, Carrosséis e    │ │ • Interface visual do Renato           │
│   Stories em @drisaiascabral e         │ │   (Konstrua Visual) e Dr. Isaías       │
│   @elloclinica                         │ │ • Gatekeeper de 1 clique antes do ar   │
└────────────────────────────────────────┘ └────────────────────────────────────────┘
```

---

## 3. Passo a Passo para Ativação da Conexão MCP na mLabs

A conta oficial da clínica já está provisionada pelo produtor executivo **Renato (Konstrua Visual)**, com assinatura ativa até **03/11/2027**. Para habilitar o MCP:

### 3.1. Localização na Interface
1. Acesse o painel da mLabs em [`appsocial.mlabs.io`](https://appsocial.mlabs.io);
2. No menu lateral esquerdo, clique no seu perfil / nome no canto inferior e selecione **Configurações de Conta**;
3. No submenu de configurações, selecione a aba **MCP** (abaixo de *Segurança*);
4. Na tela de MCP, você terá acesso a:
   - **URL do Servidor MCP:** `https://mcp.mlabs.io/mcp`
   - **Gerar Token de Conexão (Bearer Token):** Chave de longa duração para clientes que suportam cabeçalho HTTP (`Authorization: Bearer <TOKEN>`);
   - **Controle de Escopos:** Selecionar permissões concedidas à IA (*Leitura de Métricas*, *Leitura do Inbox*, *Criação de Rascunhos/Workflow* e *Agendamento*).

### 3.2. Regra de Ouro Zero Trust de Permissões
- **Ambiente de Análise e Planejamento:** Ativar permissão de **Somente Leitura (Read-Only)** para relatórios, métricas de posts e histórico de engajamento;
- **Ambiente de Publicação:** Ativar permissão de **Criação de Rascunhos / Demandas no Workflow**. A IA nunca deve possuir permissão para publicação imediata autônoma sem passar pelo workflow de aprovação humana.

---

## 4. O Fluxo Operacional a Quatro Mãos (Matriz RACI / DRASCI)

A operação das redes sociais na Clínica Ello segue um fluxo colaborativo estrito entre o Diretor Técnico, a Produtora Audiovisual e os Agentes Digitais:

| Etapa | Ação | Responsável Primário (D/R) | Apoio / Assistência (A) | Suporte / Ferramenta (S) | Homologação / Gate (C/I) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Inteligência & Dados** | Extração de métricas dos posts e dúvidas no Inbox da mLabs | **`DIR-11 CDO`** | Antigravity | mLabs MCP (`get_post_metrics`) | Presidência Digital |
| **2. Pauta & Briefing** | Definição dos temas da semana com base nas dores reais das pacientes | **`DIR-07 MKT`** | Claude Code | Hub Editorial (`pautas_briefings/`) | Dr. Isaías Cabral |
| **3. Roteirização** | Redação de roteiros de alta retenção para Reels e YouTube | **Renato (Konstrua)** | Claude Code | Hub Editorial (`roteiros_piloto/`) | `DIR-07` / `GER-ART` |
| **4. Lapidação Ética** | Checagem de conformidade anatômica e filtro de termos CFM | **`DIR-07` / `DIR-04`** | Antigravity | Dicionário de Blindagem CFM | Dr. Isaías Cabral |
| **5. Captação & Edição** | Gravação com teleprompter e edição visual 4K / cortes | **Renato (Konstrua)** | Equipe Técnica | Câmeras / Iluminação / Premiere | Dr. Isaías Cabral |
| **6. Enfileiramento MCP** | Criação do rascunho com legenda, tags e link do vídeo | **Antigravity / IA** | Claude Code | mLabs MCP (`schedule_post`) | Renato |
| **7. Gatekeeper Final** | Aprovação visual do post e disparo do agendamento | **Dr. Isaías Cabral** | Renato | mLabs Workflow (1 clique) | Publicação Oficial |

---

## 5. Dicionário de Blindagem Ética (CFM nº 2.336/2023)

Antes de qualquer envio para o mLabs via MCP, todo texto e legenda deve passar obrigatoriamente pela validação dos filtros institucionais da Clínica Ello:

### 5.1. Termos Estritamente Proibidos (Veto Automático no Hub)
* ❌ `"Preço"`, `"valor de cirurgia"`, `"quanto custa"`, `"orçamento por direct"`
* ❌ `"Desconto"`, `"promoção"`, `"oferta imperdível"`, `"condição especial de Black Friday"`
* ❌ `"Lipo HD"`, `"barriga tanquinho"`, `"Mommy Makeover"` (nomenclaturas com apelo mercantil sensacionalista)
* ❌ `"Resultado garantido"`, `"sem cicatrizes"`, `"perfeito"`, `"o melhor cirurgião"`
* ❌ `"Antes e depois"` com promessa implícita de replicação estética idêntica

### 5.2. Nomenclaturas Oficiais Institucionais (*Quiet Luxury*)
* ✅ `"Investimento Global no Tratamento"` ou `"Planejamento Financeiro do Tratamento"`
* ✅ `"Incentivo por Flexibilidade de Agenda"` ou `"Janela Estratégica"`
* ✅ `"Lipoaspiração com Definição Anatômica Estruturada"`
* ✅ `"Restauração Pós-Gestacional Estruturada"`
* ✅ `"Resultados dependem de fatores biológicos individuais e da anatomia prévia"`
* ✅ Identificação obrigatória em todas as postagens:  
  * **Dr. Isaías Vieira Cabral — Cirurgião Plástico**  
  * **CRM-MG 49.269 | RQE 33.376 (Cirurgia Plástica) | RQE 33.377 (Cirurgia Geral)**

---

## 6. Governança de Dados e LGPD (Lei nº 13.709/2018)

1. **Separação Rígida de Ambientes (3 Zonas):**
   - **Zona 1 (Cofre Clínico):** Prontuários, nomes completos, exames e documentos médicos ficam restritos ao sistema de gestão clínica homologado. **Nenhum dado clínico de prontuário pode trafegar pela mLabs ou redes sociais.**
   - **Zona 2 (Ecossistema Social & CRM):** Leads e seguidores que entram espontaneamente em contato pelo Instagram/Facebook são tratados pelo Kommo CRM e mLabs Inbox apenas com nome público e identificador social.
   - **Zona 3 (Analytics & BI):** Métricas de visualização, retenção e taxas de conversão consolidadas, sem qualquer dado identificável do paciente.
2. **Imagens Clínicas:** Fotos e vídeos de pacientes exigem Termo de Consentimento Livre e Esclarecido (TCLE) específico para finalidade educativa, assinado via Clicksign com validade jurídica, sem identificação do rosto salvo autorização expressa prevista na Resolução CFM nº 2.336/2023.

---

## 7. Roteiro de Implantação e Próximos Passos

1. **Fase 1 (Hoje):** Acesso à aba MCP da mLabs pelo Dr. Isaías, geração da credencial institucional e cadastro no cofre seguro de configurações.
2. **Fase 2:** Homologação do conector de leitura para teste de extração de relatórios e melhores horários de postagem para o perfil `@drisaiascabral`.
3. **Fase 3:** Primeiro agendamento de post assistido via MCP integrado ao Workflow de aprovação da Konstrua Visual (Renato).
