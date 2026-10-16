# Plano de testes — Sprint 1

**QR:** QR-S1. **Baseline:** preencher commit/build antes de executar. **Alocação:** campo `Version = Sprint 1` dos exports de 16/10/2026.

Aplicam-se o [processo e dados comuns](../README.md), as [pendências de fonte](../pendencias.md) e o [padrão de execução](../../tests-results/README.md). O estado Closed no OpenProject não representa aprovação em teste.

| Feature | US desta sprint | Especificação |
| --- | --- | --- |
| #30408 — Cadastro básico de voluntário | #31140 | [Abrir](feature-30408-cadastro-basico-de-voluntario.md) |
| #30420 — Alteração dos dados do perfil | #31100 | [Abrir](feature-30420-alteracao-dos-dados-do-perfil.md) |
| #30421 — Exclusão do perfil | #31101 | [Abrir](feature-30421-exclusao-do-perfil.md) |
| #30538 — Listagem dos eventos | #31125 | [Abrir](feature-30538-listagem-dos-eventos.md) |
| #30540 — Consulta dos dados de um evento específico | #31124 | [Abrir](feature-30540-consulta-dos-dados-de-um-evento-especifico.md) |
| #30541 — Inscrição em um evento | #31127 | [Abrir](feature-30541-inscricao-em-um-evento.md) |
| #30577 — Cadastro de evento | #32113 | [Abrir](feature-30577-cadastro-de-evento.md) |
| #30579 — Consulta dos meus eventos | #31133 | [Abrir](feature-30579-consulta-dos-meus-eventos.md) |
| #30581 — Exclusão de evento | #31241 | [Abrir](feature-30581-exclusao-de-evento.md) |
| #30582 — Alteração de evento | #31135, #31243, #31247 | [Abrir](feature-30582-alteracao-de-evento.md) |
| #30665 — Acesso ao sistema com dados pessoas basicos | #31137 | [Abrir](feature-30665-acesso-ao-sistema-com-dados-pessoas-basicos.md) |
| #30902 — Encerramento de sessão | #31136 | [Abrir](feature-30902-encerramento-de-sessao.md) |
| #30909 — Consulta de perfil de usuário | #31092, #31093 | [Abrir](feature-30909-consulta-de-perfil-de-usuario.md) |
| #30951 — Cadastro de Post | #31102 | [Abrir](feature-30951-cadastro-de-post.md) |
| #30963 — Exclusão de Post | #31108 | [Abrir](feature-30963-exclusao-de-post.md) |
| #30970 — Consulta de Post no Feed | #31103 | [Abrir](feature-30970-consulta-de-post-no-feed.md) |
| #31144 — Criação de projeto Django | #31146 | [Abrir](feature-31144-criacao-de-projeto-django.md) |
| #31145 — Criação de repositório no Github | #31147 | [Abrir](feature-31145-criacao-de-repositorio-no-github.md) |
| #32144 — Configuração do uv | #32151 | [Abrir](feature-32144-configuracao-do-uv.md) |

**Escopo:** 22 US em 19 features. A mesma feature pode reaparecer em outra sprint com US diferentes.

**Entrada para execução:** baseline e ambiente identificados; dados de teste preparados; dependências dos casos disponíveis. **Saída:** reportar todos os casos e variações, defeitos e bloqueios; aplicar a política de build descrita em tests-results.

**Revalidação:** não há lista de bugs/melhorias exportada. Incluir IDs efetivos no relatório quando houver; reexecutar os casos afetados. A suíte unitária atual é regressão da baseline atual e não reconstrói uma build histórica desta sprint.
