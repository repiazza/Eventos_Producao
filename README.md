# Eventos_Producao

Material educacional em português brasileiro sobre inteligência artificial aplicada à direção de produção de eventos. Destina-se a profissionais experientes na área, sem exigir formação técnica em IA.

## Objetivo

Desenvolver autonomia para solicitar, contextualizar, questionar, corrigir e validar resultados de IA em atividades profissionais. Não formar especialistas em engenharia de prompts nem substituir o julgamento do diretor de produção.

A aprendizagem parte de situações práticas, começando pela tradução de uma planilha fictícia simplificada. Os conceitos são introduzidos conforme a necessidade, por contraste entre solicitações e resultados. Os documentos evoluem ao longo de um cenário fictício coerente.

## Trilha pedagógica

| Seção | Tema |
|---|---|
| 01 | Primeiro contato |
| 02 | Comunicação e solicitações |
| 03 | Tradução contextual |
| 04 | Planilhas |
| 05 | E-mails, documentos e relatórios |
| 06 | Orçamentos e fornecedores |
| 07 | Cronogramas e gestão de produção |
| 08 | Investigação e tomada de decisões |
| 09 | Contexto e agentes especializados |
| 10 | Integrações e automações |
| 11 | Consolidação da autonomia |

O [roadmap.md](roadmap.md) homologado estabelece as 119 unidades pedagógicas e os 11 exercícios. Uma unidade não corresponde necessariamente a uma mídia.

## Responsabilidades

- Renato e Educação PSCi: concepção pedagógica, especificações e auditoria.
- Codex: produção técnica dos materiais conforme especificação homologada e autorização de execução.
- Renato: homologação e integração das PRs.
- Futuro assistente profissional: produto distinto, destinado ao aluno; não se confunde com o Codex produtor de conteúdo.

## Fluxo de produção

```mermaid
flowchart TD
 A[Concepção e roadmap] --> B[Especificação do pacote]
 B --> C[Homologação e autorização humanas]
 C --> D[Produção pelo Codex]
 D --> E[Autoauditoria e PR]
 E --> F[Revisão humana]
 F -->|Correções| D
 F -->|Homologação| G[Merge humano]
 G --> H[Próximo pacote]
```

## Organização prevista

Diretórios numerados por seção, documentos de cenário compartilhados, especificações e ferramentas de geração quando necessárias. Criar diretórios e materiais conforme o escopo autorizado.

Priorizar slides sóbrios e minimalistas, com fundo branco, texto escuro, cores funcionais e uma ideia central por estado visual. Representar planilhas, e-mails e conversas por abstrações legíveis. Usar GIFs quando a evolução temporal for relevante, sem efeitos decorativos. Não exigir produção cinematográfica ou formato de shorts.

Cada módulo constitui um pacote de produção completo, com exercício profissional simples ao final, arquivos de apoio quando necessários e critérios de validação. O objetivo é resolver problemas com autonomia, não memorizar prompts.

As regras operacionais estão em [AGENTS.md](AGENTS.md). O [Class Material](https://github.com/repiazza/Class_Material) é referência metodológica, não fonte de conteúdo deste curso nem alvo de alterações.

## Estado atual

Governança, identidade visual, exercícios e roadmap homologados. O [piloto](01_primeiro_contato/especificacao.md) baseado no [cenário inicial](cenario_ficticio/contexto.md) foi homologado e integrado na [PR #5](https://github.com/repiazza/Eventos_Producao/pull/5). É a referência visual, pedagógica e operacional do curso.

O [módulo 02](02_comunicacao/especificacao.md) foi homologado e integrado na [PR #6](https://github.com/repiazza/Eventos_Producao/pull/6). A [especificação do módulo 03](03_traducao/especificacao.md) foi homologada. Pacote produzido para auditoria humana. O assistente profissional permanece um produto futuro.
