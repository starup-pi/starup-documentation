---
document_id: "DOC-PI-05-STARUP-2DCF581B5C76"
title: "Protocolo complementar de validação"
version: "2.0.0"
status: "Em revisão"
created_at: "2026-12-02"
updated_at: "2026-12-02"
authors:
  - name: "João Pedro"
    role: "CTO / Líder Técnico"
  - name: "Luís Augusto"
    role: "Desenvolvedor Backend"
  - name: "Victor Torres"
    role: "Desenvolvedor Frontend"
  - name: "Marlio Ramos"
    role: "Líder de Documentação"
  - name: "Guilherme Ramos"
    role: "Líder de UX/UI e Desenvolvedor Backend"
  - name: "Giseli Felix"
    role: "Apresentação, Apoio Geral, Figma e Documentação"
domain: "Matchmaking e validação comercial de startups"
tech_stack: ["HTML", "CSS", "JavaScript", "PWA", "Python", "Django", "Django REST Framework", "PostgreSQL", "Redis (conforme configuração)", "Git", "GitHub", "pytest", "Node.js", "Vercel", "Render", "Matchmaking por regras", "Simulação de contratação"]
compliance_standards: ["IEEE 830", "ISO/IEC 25010", "RESTful OpenAPI 3.0"]
project_id: "PI-05-STARUP"
product_version: "2.0"
document_type: "ENTREGA"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Protocolo complementar de validação

[← Relatório](relatorio-de-execucao-dos-testes.md)

Cenários planejados para verificação posterior. Nenhum resultado novo é declarado.

| ID | Cenário / precondição | Resultado esperado | Evidência necessária | Status |
| --- | --- | --- | --- | --- |
| CT-ML-01 | Modelo e conjunto de avaliação versionados | Recomendações reproduzíveis, métricas definidas e comparação com baseline | Versão, dados autorizados, métrica e log | Não comprovado |
| CT-PAY-01 | Ambiente autorizado e pedido válido | Cobrança de R$ 19,90, identificação do pagamento, conciliação e repasses coerentes | Comprovante sanitizado e estados | Não comprovado |
| CT-PAY-02 | Piloto concluído e autorização explícita | Continuidade a R$ 34,90; sem renovação automática do piloto; comissão e repasse corretos | Registro de consentimento e transação | Não comprovado |
| CT-PAY-03 | Operação recusada, cancelada ou duplicada | Estado consistente, sem duplicidade de cobrança, tratamento de erro | Log e respostas sanitizadas | Não comprovado |
| CT-MATCH-01 | Perfis e interesses de startup e investidor | Score, interesse, match, conexão e acompanhamento conforme requisitos da rubrica | Registros por perfil, API e UI | Não comprovado |
| CT-BETA-01 | Participantes reais com consentimento | Completar tarefas, registrar dificuldade, satisfação e feedback | Formulário e resultados anonimizados | Não comprovado |
| CT-PUSH-01 | PWA publicada com permissão | Receber aviso no dispositivo após aceite | Captura do recebimento e log de fila | Reteste externo pendente |
| CT-RESTORE-01 | Backup atual em ambiente isolado | Restauração íntegra e funcionamento | Log, contagens e checagem de integridade | Nova rodada não comprovada |

| CT-DASH-01 | Base controlada e administrador autorizado | Contagens, filtros, gráficos por papel e bloqueio de acesso indevido | Capturas e consulta agregada sanitizada | Não comprovado |
| CT-CLOUD-01 | Deploy autorizado e contas de teste | UI/API/banco integrados, versão e estados consistentes | Roteiro de ponta a ponta e registros sanitizados | Não comprovado |

Não confundir este plano com testes executados. Utilizar ambiente autorizado e dados de teste; não executar cobranças reais sem consentimento.
