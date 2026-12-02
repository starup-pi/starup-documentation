---
document_id: "DOC-PI-05-STARUP-3F7464BE0A10"
title: "Módulo 08 — Banco de dados e engenharia de dados"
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
document_type: "HISTORICO_CONSOLIDADO"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Módulo 08 — Banco de dados e engenharia de dados

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 08 — Banco de dados e engenharia de dados

> Fonte interna: `documentacao/edicao_2.0/08_Banco_de_Dados_e_Engenharia_de_Dados/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-08-001 |
| Versão / data | 2.0 / 17/11/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Victor Torres e Luis Augusto: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | AGUARDANDO VALIDAÇÃO |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| backend | Parte que processa as ações e aplica as regras do sistema. |
| backup | Cópia de segurança dos dados. |
| restore | Restauração dos dados a partir de uma cópia de segurança. |
| UUID | Identificador usado para distinguir registros. |
| schema | Estrutura dos dados ou descrição do contrato de uma API, conforme o contexto. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| índice | Estrutura do banco que ajuda a localizar registros com mais rapidez. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Documentamos a estrutura dos dados, os relacionamentos e os cuidados necessários para sua manutenção.

PostgreSQL é o banco configurado; o Compose declara PostgreSQL 17. A versão realmente implantada não foi consultada.

##### Entidades e integridade

Usuário com UUID e perfil ativo; perfis cliente, startup e investidor; categoria; demanda; imagem; solução; evento de status; avaliação; post público; consentimento; inscrição e mensagem push. `dicionario_campos.csv` extrai os campos diretamente declarados nos models; campos herdados e tabelas internas Django exigem consulta às classes base e ao schema efetivo.

Demandas têm status OPEN, IN_PROGRESS, COMPLETED e CANCELLED e visibilidade PUBLIC/PRIVATE. Soluções possuem unicidade startup/demanda e uma única solução aceita/ativa por demanda. Review é OneToOne com solução, com CHECK de nota 1 a 5. Índices incluem status/data de demanda, categoria/status e startup/status de solução.

##### Migrações

Apps possuem migrações versionadas. `demands.0003_demand_tags_images` adiciona tags e imagens. Migrações legadas de usuários permanecem preservadas; importações posteriores criam perfis atuais. Não executar retorno de versão que possa apagar dados depois de novos vínculos sem backup e plano de dados.

##### Recuperação — execução local e procedimento operacional

Definir frequência, retenção, RPO/RTO e responsáveis; salvar banco e MEDIA_ROOT de forma consistente; criptografar e restringir backups; restaurar em ambiente isolado; reaplicar solicitações de exclusão; conferir contagens, vínculos e imagens; registrar tempo e perda real de dados. Em 17/11/2026, backup e restauração sintéticos locais foram executados com 27 tabelas e uma imagem idênticas. A cópia e a recuperação da operação real permanecem sem verificação.

##### Retenção e dados de teste

Prazos legais e operacionais ainda precisam ser definidos. Usar factories e documentos sintéticos; não copiar produção para desenvolvimento. Preservar a separação entre dados públicos e privados. Os models legados permanecem no inventário, sem presumir exposição por rotas atuais.

##### Fontes, evidências e dependências

Backend: models dos apps, migrações, `compose.yaml`, `privacy/services.py`. Modelo ER editável no módulo 06.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

#### 08 — Banco de Dados e Engenharia de Dados: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/08_Banco_de_Dados_e_Engenharia_de_Dados/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como os dados representam o negócio

O banco relaciona identidade, perfis, demandas, propostas e avaliações. Essa organização evita repetir informações e permite aplicar regras. A proposta aponta para a demanda e para a startup; a avaliação aponta para uma proposta entregue. Assim, a nota não é um registro solto sem vínculo com execução.

O dicionário detalhado complementa o CSV de campos. Ele explica os tipos, relacionamentos e restrições encontrados. Campos herdados da classe base também precisam ser considerados. A estrutura descrita por models e migrações não é prova de que o mesmo schema esteja aplicado em produção: essa confirmação depende de consultar o ambiente autorizado.

##### Regras de integridade

Uma chave primária identifica um registro. Uma chave estrangeira liga duas entidades. Uma restrição única impede duplicidade. Uma restrição CHECK impede valores fora de uma condição. Um índice ajuda a localizar registros, mas não substitui uma regra de permissão.

No StarUP, a combinação startup/demanda é única. A restrição condicional de solução selecionada impede mais de uma proposta nos estados selecionados para a mesma demanda. A avaliação é única por solução e sua nota precisa estar entre 1 e 5. O status de demanda concluída exige data de conclusão correspondente.

##### Transações e concorrência

Uma transação reúne gravações que devem ocorrer juntas. Ao avaliar, não basta inserir uma nota e deixar a demanda em andamento. O serviço grava a avaliação e muda os estados na mesma transação. No aceite, bloqueios de registros evitam que duas requisições simultâneas sejam tratadas como se cada uma fosse a única.

##### Migrações

Migração é uma alteração controlada do banco. Arquivos numerados indicam a ordem e dependências. Antes de aplicar uma versão, conferir migrações, executar backup e testar em ambiente separado. Não editar uma migração antiga já aplicada sem avaliar os efeitos sobre outros ambientes.

A migração de tags e imagens é aditiva, mas o sistema também possui estruturas legadas. Manter uma tabela antiga não significa que a API atual a expõe. Importações e rollback exigem cuidado para preservar os vínculos criados após a migração.

##### Backup e restauração

O backup precisa incluir banco e arquivos de mídia. Copiar somente o banco pode deixar referências a imagens que não existem no storage restaurado. O procedimento deve indicar frequência, local, proteção, retenção e responsável. O teste de restauração deve verificar contagens, vínculos, arquivos e acesso, além de registrar tempo.

RTO é o tempo desejado para recuperar o serviço. RPO é a perda de dados tolerável, medida em tempo. Não há valores aprovados nesta baseline. Pedidos de exclusão também precisam ser tratados ao restaurar backups para não reintroduzir dados removidos.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

##### Consulta técnica completa

Dicionário completo dos modelos e campos (`DICIONARIO_DADOS_DETALHADO.md`).

#### StarUP — Dicionário de dados detalhado

> Fonte interna: `documentacao/edicao_2.0/08_Banco_de_Dados_e_Engenharia_de_Dados/DICIONARIO_DADOS_DETALHADO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

Extraído dos models no commit de referência. O inventário contém 19 definições de modelo: UUIDModel é abstrata e 18 são classes concretas descritas. Isso não é uma contagem de tabelas físicas, pois herança, migrações e tabelas internas/adicionais do Django precisam ser considerados. As definições de campos são preservadas para conferência técnica. Inclui modelos atuais e legados; presença no código não significa exposição na API. Nomes físicos finais e estado de migração devem ser confirmados no ambiente do banco.

##### UUIDModel

Fonte: `src/starup_backend/common/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `created_at` | DateTimeField — data e horário | `models.DateTimeField(auto_now_add=True)` |
| `updated_at` | DateTimeField — data e horário | `models.DateTimeField(auto_now=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        abstract = True
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### Category

Fonte: `src/starup_backend/demands/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `slug` | SlugField — texto normalizado usado em identificação | `models.SlugField(unique=True)` |
| `name` | CharField — texto com limite de tamanho | `models.CharField(max_length=80)` |

**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### Demand

Fonte: `src/starup_backend/demands/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `client` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( "profiles.ClientProfile", on_delete=models.PROTECT, related_name="demands" )` |
| `category` | ForeignKey — vínculo com outro modelo | `models.ForeignKey(Category, on_delete=models.PROTECT)` |
| `title` | CharField — texto com limite de tamanho | `models.CharField(max_length=160)` |
| `description` | TextField — texto mais longo | `models.TextField(max_length=10000)` |
| `tags` | JSONField — estrutura de dados em JSON | `models.JSONField(default=list, blank=True)` |
| `status` | CharField — texto com limite de tamanho | `models.CharField( max_length=16, choices=Status.choices, default=Status.OPEN )` |
| `visibility` | CharField — texto com limite de tamanho | `models.CharField( max_length=8, choices=Visibility.choices, default=Visibility.PUBLIC )` |
| `completed_at` | DateTimeField — data e horário | `models.DateTimeField(null=True, blank=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        indexes = [
            models.Index(
                fields=["status", "-created_at"], name="demand_status_created"
            ),
            models.Index(fields=["category", "status"], name="demand_category_status"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    status__in=["OPEN", "IN_PROGRESS", "COMPLETED", "CANCELLED"]
                ),
                name="demand_valid_status",
            ),
            models.CheckConstraint(
                condition=models.Q(visibility__in=["PUBLIC", "PRIVATE"]),
                name="demand_valid_visibility",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(status="COMPLETED", completed_at__isnull=False)
                    | (
                        ~models.Q(status="COMPLETED")
                        & models.Q(completed_at__isnull=True)
                    )
                ),
                name="demand_completion_date",
            ),
        ]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### DemandImage

Fonte: `src/starup_backend/demands/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `demand` | ForeignKey — vínculo com outro modelo | `models.ForeignKey(Demand, on_delete=models.CASCADE, related_name="images")` |
| `image` | ImageField — referência a arquivo de imagem | `models.ImageField(upload_to="demand-images/%Y/%m/", max_length=200)` |
| `content_type` | CharField — texto com limite de tamanho | `models.CharField(max_length=20)` |
| `ordering` | PositiveSmallIntegerField — número inteiro não negativo de pequeno porte | `models.PositiveSmallIntegerField(default=0)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        ordering = ["ordering", "created_at", "id"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### FeedPost

Fonte: `src/starup_backend/feed/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `position` | BigAutoField — número inteiro gerado automaticamente | `models.BigAutoField(primary_key=True)` |
| `id` | UUIDField — identificador UUID | `models.UUIDField(default=uuid.uuid4, unique=True, editable=False)` |
| `kind` | CharField — texto com limite de tamanho | `models.CharField(max_length=24, choices=Kind.choices)` |
| `published_at` | DateTimeField — data e horário | `models.DateTimeField(auto_now_add=True)` |
| `demand` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( "demands.Demand", on_delete=models.CASCADE, null=True, blank=True )` |
| `review` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( "reviews.Review", on_delete=models.CASCADE, null=True, blank=True )` |
| `startup` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( "profiles.StartupProfile", on_delete=models.CASCADE, null=True, blank=True )` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        ordering = ["-position"]
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(
                        kind="DEMAND",
                        demand__isnull=False,
                        review__isnull=True,
                        startup__isnull=True,
                    )
                    | models.Q(
                        kind="REVIEWED_SOLUTION",
                        demand__isnull=True,
                        review__isnull=False,
                        startup__isnull=True,
                    )
                    | models.Q(
                        kind="STARTUP",
                        demand__isnull=True,
                        review__isnull=True,
                        startup__isnull=False,
                    )
                ),
                name="feed_exactly_one_target",
            ),
        ]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PushSubscription

Fonte: `src/starup_backend/notifications/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="push_subscriptions", )` |
| `endpoint` | URLField — endereço web | `models.URLField(max_length=2048, unique=True)` |
| `p256dh` | CharField — texto com limite de tamanho | `models.CharField(max_length=128)` |
| `auth` | CharField — texto com limite de tamanho | `models.CharField(max_length=64)` |

**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PushMessage

Fonte: `src/starup_backend/notifications/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="push_messages" )` |
| `sent_at` | DateTimeField — data e horário | `models.DateTimeField(null=True, blank=True)` |
| `attempts` | PositiveSmallIntegerField — número inteiro não negativo de pequeno porte | `models.PositiveSmallIntegerField(default=0)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        indexes = [models.Index(fields=["sent_at", "created_at"], name="push_pending")]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### ConsentRecord

Fonte: `src/starup_backend/privacy/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="consents" )` |
| `purpose` | CharField — texto com limite de tamanho | `models.CharField(max_length=32, choices=Purpose.choices)` |
| `policy_version` | CharField — texto com limite de tamanho | `models.CharField(max_length=32)` |
| `granted_at` | DateTimeField — data e horário | `models.DateTimeField(auto_now_add=True)` |
| `revoked_at` | DateTimeField — data e horário | `models.DateTimeField(null=True, blank=True)` |

**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### ClientProfile

Fonte: `src/starup_backend/profiles/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="client_profile", )` |
| `person_type` | CharField — texto com limite de tamanho | `models.CharField(max_length=2, choices=PersonType.choices)` |
| `document` | CharField — texto com limite de tamanho | `models.CharField( max_length=14, unique=True, null=True, validators=[validate_document] )` |
| `display_name` | CharField — texto com limite de tamanho | `models.CharField(max_length=120)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(document__isnull=True)
                    | models.Q(person_type="PF", document__regex=r"^[0-9]{11}$")
                    | models.Q(
                        person_type="PJ", document__regex=r"^[A-Z0-9]{12}[0-9]{2}$"
                    )
                ),
                name="client_document_format",
            ),
        ]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### StartupProfile

Fonte: `src/starup_backend/profiles/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="startup_profile", )` |
| `name` | CharField — texto com limite de tamanho | `models.CharField(max_length=100)` |
| `description` | CharField — texto com limite de tamanho | `models.CharField(max_length=300)` |
| `website` | URLField — endereço web | `models.URLField(blank=True)` |
| `category` | CharField — texto com limite de tamanho | `models.CharField(max_length=40, blank=True)` |

**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### InvestorProfile

Fonte: `src/starup_backend/profiles/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `user` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="investor_profile", )` |
| `alias` | CharField — texto com limite de tamanho | `models.CharField( max_length=32, unique=True, default=generate_alias, editable=False )` |

**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### Review

Fonte: `src/starup_backend/reviews/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `solution` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( "solutions.Solution", on_delete=models.PROTECT, related_name="review" )` |
| `rating` | PositiveSmallIntegerField — número inteiro não negativo de pequeno porte | `models.PositiveSmallIntegerField( validators=[MinValueValidator(1), MaxValueValidator(5)] )` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(rating__gte=1, rating__lte=5),
                name="review_rating_range",
            ),
        ]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### Solution

Fonte: `src/starup_backend/solutions/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `demand` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( "demands.Demand", on_delete=models.PROTECT, related_name="solutions" )` |
| `startup` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( "profiles.StartupProfile", on_delete=models.PROTECT, related_name="solutions" )` |
| `proposal` | TextField — texto mais longo | `models.TextField(max_length=10000)` |
| `delivery` | TextField — texto mais longo | `models.TextField(max_length=10000, blank=True)` |
| `status` | CharField — texto com limite de tamanho | `models.CharField( max_length=16, choices=Status.choices, default=Status.SUBMITTED )` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        indexes = [
            models.Index(fields=["startup", "status"], name="solution_startup_status")
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["demand", "startup"], name="one_startup_proposal"
            ),
            models.UniqueConstraint(
                fields=["demand"],
                condition=models.Q(
                    status__in=["ACCEPTED", "IN_PROGRESS", "DELIVERED", "COMPLETED"]
                ),
                name="one_accepted_solution",
            ),
            models.CheckConstraint(
                condition=models.Q(
                    status__in=[
                        "SUBMITTED",
                        "ACCEPTED",
                        "IN_PROGRESS",
                        "DELIVERED",
                        "COMPLETED",
                        "REJECTED",
                        "WITHDRAWN",
                    ]
                ),
                name="solution_valid_status",
            ),
        ]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### SolutionStatusEvent

Fonte: `src/starup_backend/solutions/models.py`. Classes base: `UUIDModel`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `solution` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( Solution, on_delete=models.CASCADE, related_name="history" )` |
| `actor` | ForeignKey — vínculo com outro modelo | `models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="+" )` |
| `previous_status` | CharField — texto com limite de tamanho | `models.CharField(max_length=16, blank=True)` |
| `new_status` | CharField — texto com limite de tamanho | `models.CharField(max_length=16)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        ordering = ["created_at", "id"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### Usuario

Fonte: `src/starup_backend/usuarios/models.py`. Classes base: `AbstractBaseUser`, `PermissionsMixin`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `email` | EmailField — endereço de e-mail | `models.EmailField("e-mail", max_length=255, unique=True)` |
| `password` | CharField — texto com limite de tamanho | `models.CharField("senha (hash)", max_length=255, db_column="senha_hash")` |
| `nome_civil` | CharField — texto com limite de tamanho | `models.CharField("nome civil", max_length=150)` |
| `telefone` | CharField — texto com limite de tamanho | `models.CharField("telefone", max_length=30, blank=True, null=True)` |
| `perfil_ativo` | CharField — texto com limite de tamanho | `models.CharField( "perfil ativo", max_length=20, choices=PerfilAtivo.choices )` |
| `termo_privacidade_aceito` | BooleanField — valor verdadeiro ou falso | `models.BooleanField( "termo de privacidade aceito", default=False )` |
| `data_aceite_termos` | DateTimeField — data e horário | `models.DateTimeField( "data de aceite dos termos", auto_now_add=True )` |
| `ativo` | BooleanField — valor verdadeiro ou falso | `models.BooleanField("ativo", default=True)` |
| `criado_em` | DateTimeField — data e horário | `models.DateTimeField("criado em", auto_now_add=True)` |
| `atualizado_em` | DateTimeField — data e horário | `models.DateTimeField("atualizado em", auto_now=True)` |
| `is_staff` | BooleanField — valor verdadeiro ou falso | `models.BooleanField("acesso ao admin", default=False)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        db_table = "usuario"
        constraints = [
            models.UniqueConstraint(Lower("email"), name="user_email_case_insensitive")
        ]
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"
        ordering = ["-criado_em"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PerfilStartup

Fonte: `src/starup_backend/usuarios/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `usuario` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( Usuario, on_delete=models.CASCADE, related_name="perfil_startup", db_column="usuario_id", verbose_name="usuário", )` |
| `nome_startup` | CharField — texto com limite de tamanho | `models.CharField("nome da startup", max_length=100)` |
| `cnpj` | CharField — texto com limite de tamanho | `models.CharField("CNPJ", max_length=18, unique=True, blank=True, null=True)` |
| `website` | CharField — texto com limite de tamanho | `models.CharField("website", max_length=100, blank=True, null=True)` |
| `setor_mercado` | CharField — texto com limite de tamanho | `models.CharField( "setor de mercado", max_length=20, choices=SetorMercado.choices )` |
| `estagio_desenvolvimento` | CharField — texto com limite de tamanho | `models.CharField( "estágio de desenvolvimento", max_length=20, choices=EstagioDesenvolvimento.choices, )` |
| `pitch_resumido` | CharField — texto com limite de tamanho | `models.CharField("pitch resumido", max_length=300)` |
| `pontuacao_reputacao` | DecimalField — número decimal com precisão definida | `models.DecimalField( "pontuação de reputação", max_digits=4, decimal_places=2, default=0 )` |
| `total_testes_concluidos` | PositiveIntegerField — número inteiro não negativo | `models.PositiveIntegerField( "total de testes concluídos", default=0 )` |
| `criado_em` | DateTimeField — data e horário | `models.DateTimeField("criado em", auto_now_add=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        db_table = "perfil_startup"
        verbose_name = "Perfil de Startup"
        verbose_name_plural = "Perfis de Startup"
        ordering = ["-criado_em"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PerfilEmpresaCliente

Fonte: `src/starup_backend/usuarios/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `usuario` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( Usuario, on_delete=models.CASCADE, related_name="perfil_empresa_cliente", db_column="usuario_id", verbose_name="usuário", )` |
| `razao_social` | CharField — texto com limite de tamanho | `models.CharField("razão social", max_length=120)` |
| `nome_fantasia` | CharField — texto com limite de tamanho | `models.CharField("nome fantasia", max_length=100)` |
| `cnpj` | CharField — texto com limite de tamanho | `models.CharField("CNPJ", max_length=18, unique=True)` |
| `segmento_operacional` | CharField — texto com limite de tamanho | `models.CharField( "segmento operacional", max_length=20, choices=SegmentoOperacional.choices )` |
| `porte_empresa` | CharField — texto com limite de tamanho | `models.CharField( "porte da empresa", max_length=15, choices=PorteEmpresa.choices )` |
| `endereco_cidade_uf` | CharField — texto com limite de tamanho | `models.CharField("cidade / UF", max_length=255)` |
| `criado_em` | DateTimeField — data e horário | `models.DateTimeField("criado em", auto_now_add=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        db_table = "perfil_empresa_cliente"
        verbose_name = "Perfil de Empresa Cliente"
        verbose_name_plural = "Perfis de Empresa Cliente"
        ordering = ["-criado_em"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PerfilInvestidor

Fonte: `src/starup_backend/usuarios/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `usuario` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( Usuario, on_delete=models.CASCADE, related_name="perfil_investidor", db_column="usuario_id", verbose_name="usuário", )` |
| `instituicao_origem` | CharField — texto com limite de tamanho | `models.CharField( "instituição de origem", max_length=120, blank=True, null=True )` |
| `cargo_funcao` | CharField — texto com limite de tamanho | `models.CharField( "cargo / função", max_length=80, blank=True, null=True )` |
| `tipo_investidor` | CharField — texto com limite de tamanho | `models.CharField( "tipo de investidor", max_length=20, choices=TipoInvestidor.choices )` |
| `teses_interesse` | JSONField — estrutura de dados em JSON | `models.JSONField("teses de interesse", default=list)` |
| `ticket_medio_min` | DecimalField — número decimal com precisão definida | `models.DecimalField( "ticket médio mínimo", max_digits=14, decimal_places=2, blank=True, null=True )` |
| `ticket_medio_max` | DecimalField — número decimal com precisão definida | `models.DecimalField( "ticket médio máximo", max_digits=14, decimal_places=2, blank=True, null=True )` |
| `confidencialidade_ativa` | BooleanField — valor verdadeiro ou falso | `models.BooleanField( "confidencialidade ativa", default=True )` |
| `criado_em` | DateTimeField — data e horário | `models.DateTimeField("criado em", auto_now_add=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        db_table = "perfil_investidor"
        verbose_name = "Perfil de Investidor"
        verbose_name_plural = "Perfis de Investidor"
        ordering = ["-criado_em"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

##### PerfilEntidadeFomento

Fonte: `src/starup_backend/usuarios/models.py`. Classes base: `models.Model`.

| Campo | Tipo e significado | Definição no código |
|---|---|---|
| `id` | UUIDField — identificador UUID | `models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)` |
| `usuario` | OneToOneField — vínculo único com outro modelo | `models.OneToOneField( Usuario, on_delete=models.CASCADE, related_name="perfil_entidade_fomento", db_column="usuario_id", verbose_name="usuário", )` |
| `nome_instituicao` | CharField — texto com limite de tamanho | `models.CharField("nome da instituição", max_length=120)` |
| `cnpj` | CharField — texto com limite de tamanho | `models.CharField("CNPJ", max_length=18, unique=True)` |
| `tipo_entidade` | CharField — texto com limite de tamanho | `models.CharField( "tipo de entidade", max_length=20, choices=TipoEntidade.choices )` |
| `site_institucional` | CharField — texto com limite de tamanho | `models.CharField( "site institucional", max_length=100, blank=True, null=True )` |
| `verificado_por_admin` | BooleanField — valor verdadeiro ou falso | `models.BooleanField( "verificado por administrador", default=False )` |
| `criado_em` | DateTimeField — data e horário | `models.DateTimeField("criado em", auto_now_add=True)` |

###### Restrições e configuração do modelo

O trecho abaixo registra as condições reais. UniqueConstraint impede duplicidade; CheckConstraint limita os valores; Index apoia consultas; ordering define ordenação padrão.

```python
class Meta:
        db_table = "perfil_entidade_fomento"
        verbose_name = "Perfil de Entidade de Fomento"
        verbose_name_plural = "Perfis de Entidade de Fomento"
        ordering = ["-criado_em"]
```


**Cuidados:** campos herdados também fazem parte do modelo. null=True permite valor nulo no banco; blank=True se refere à validação de preenchimento. on_delete define o efeito sobre o vínculo quando o registro referenciado é removido. Essas opções não substituem a autorização da aplicação.

#### Migrações inventariadas

> Fonte interna: `documentacao/edicao_2.0/08_Banco_de_Dados_e_Engenharia_de_Dados/migracoes.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP

- `src/starup_backend/demands/migrations/0001_initial.py`
- `src/starup_backend/demands/migrations/0002_seed_categories.py`
- `src/starup_backend/demands/migrations/0003_demand_tags_images.py`
- `src/starup_backend/feed/migrations/0001_initial.py`
- `src/starup_backend/feed/migrations/0002_import_startup_posts.py`
- `src/starup_backend/notifications/migrations/0001_initial.py`
- `src/starup_backend/privacy/migrations/0001_initial.py`
- `src/starup_backend/profiles/migrations/0001_initial.py`
- `src/starup_backend/profiles/migrations/0002_import_legacy_profiles.py`
- `src/starup_backend/reviews/migrations/0001_initial.py`
- `src/starup_backend/solutions/migrations/0001_initial.py`
- `src/starup_backend/usuarios/migrations/0001_initial.py`
- `src/starup_backend/usuarios/migrations/0002_email_uniqueness.py`

Presença verificada. Em novembro, migrações foram aplicadas no banco local; testes de migração/importação e rollback integraram a suíte de 255 casos aprovada. A aplicação e recuperação da instalação publicada não foram conferidas.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-08)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-08)
