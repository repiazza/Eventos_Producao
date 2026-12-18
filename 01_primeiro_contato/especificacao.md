# Módulo 01 — Primeiro contato

Especificação e pacote homologados. Piloto integrado na PR #5. Cobertura: 01.01–01.08 e EX01. Fonte canônica: [contexto](../cenario_ficticio/contexto.md). Aplicar [AGENTS.md](../AGENTS.md). Plataforma operacional: ChatGPT em computador; conceitos independentes da interface. Não apresentar simulação como captura real. Se não houver acesso a captura verificada, usar representação explicitamente ilustrativa e registrar a limitação para homologação.

## Inventário obrigatório

| Caminho relativo | Unidade | Conteúdo e elementos indispensáveis |
|---|---|---|
| midias/01.01.png | 01.01 | Planilha fictícia em inglês e necessidade profissional de tradução; indicar dados fictícios. Mostrar poucas linhas representativas. |
| midias/01.01.gif | 01.01 | Experiência guiada: anexar planilha base, pedir tradução para português, receber arquivo. Não prometer resultado idêntico em execução real. |
| midias/01.02.png | 01.02 | IA como ferramenta capaz de interpretar solicitações e gerar resultados, analogia com assistente profissional sem atribuir consciência ou infalibilidade. |
| midias/01.03.png | 01.03 | Elementos principais da conversa: campo de mensagem, envio, resposta, anexos. Interface verificada ou abstração identificada. |
| midias/01.04.png | 01.04 | Prompt como solicitação ou briefing; exemplo curto: Traduza esta planilha para português. |
| midias/01.05.gif | 01.05 | Anexar arquivo, enviar pedido, localizar e baixar arquivo recebido; conferir abertura. Mostrar estados intermediários. |
| midias/01.05_privacidade.png | 01.05 | Antes de enviar dados reais, verificar autorização, confidencialidade e necessidade; preferir dados fictícios ou minimizados. |
| midias/01.06.gif | 01.06 | Continuidade: pedido inicial, resposta, pedido complementar contextualizando produção de eventos, resposta refinada. |
| midias/01.07.png | 01.07 | Comparar original e resultado ilustrativo aparentemente plausível com quantidade Fence alterada de 200 m para 20 m. IA pode errar mesmo com bom pedido. |
| midias/01.08.gif | 01.08 | Conferir, identificar alteração 200→20, pedir correção, conferir novamente 200 m. Preservar estados intermediários; exemplo simulado. |
| planilha_base.xlsx | 01.01–01.08 | Arquivo real utilizável com 12 linhas canônicas, cabeçalho, unidades e notas; sem fórmulas. |
| exercicio/exercicio1.md | EX01 | Enunciado das duas partes descritas abaixo, sem revelar a inadequação nem impor prompt. |
| exercicio/planilha_ex1.xlsx | EX01 | Arquivo real em inglês com cinco linhas canônicas inéditas. |
| exercicio/planilha_ex1_revisao.xlsx | EX01 | Tradução ilustrativa com uma inadequação controlada, conforme cenário; identificar como material simulado sem revelar a célula. |
| exercicio/gabarito1.md | EX01 | Solução de referência separada, traduções aceitáveis, identificação e correção do erro, critérios de avaliação. |

Total: 15 entregáveis obrigatórios (6 PNGs, 4 GIFs, 3 XLSX, 2 Markdown). Scripts e evidências técnicas pertinentes podem acompanhar o pacote. Não criar outras mídias sem necessidade e autorização.

## EX01 — Traduzir, conferir e corrigir

Parte A: anexar planilha_ex1.xlsx, solicitar tradução, baixar e abrir o resultado, comparar itens, notas, quantidades e unidades. Aceitar resultado correto sem exigir que o aluno invente erro. Se houver inadequação, pedir correção e conferir novamente.

Parte B: comparar planilha_ex1_revisao.xlsx com o original, localizar a inconsistência intencional e solicitar correção, validando o resultado. O gabarito revela a alteração 60→6 m e aceita diferentes formulações de pedido e traduções contextualmente adequadas.

## Homologação

Fundo branco, texto escuro, tipografia ampla, cores funcionais, abstrações de planilhas e conversas, 1920 × 1080 como padrão do piloto. Uma ideia por estado visual. Usar texto ou símbolos além de cor para erros e confirmações. GIFs com leitura confortável e estados intermediários completos. Identificar dados fictícios desde a primeira demonstração e orientar privacidade antes de qualquer envio independente de dados reais. Inspecionar todas as mídias e quadros, abrir e verificar os XLSX, comparar dados com cenário, verificar cobertura e executar git diff --check. Registrar limitações de interface e testes não realizados. Não confundir autoauditoria com homologação. Produzir somente após autorização explícita; PR única do módulo.
