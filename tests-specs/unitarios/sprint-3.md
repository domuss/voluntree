# Especificações de testes unitários — Sprint 3

[Índice de unitários](README.md) · [Plano funcional](../funcionais/sprint-3/README.md) · [Resultados e evidências](../../reports/sprint-3.md#casos-e-evidências-unitárias)

As unidades abaixo usam `SimpleTestCase`. As variações de um mesmo método são executadas como subtestes. As regras de persistência e unicidade da configuração Pix são verificadas no teste funcional com banco.

## Unidade — SPEC-S3-US35020-formulario-pix

**Feature:** #35019. **US:** #35020. **Alvo:** `OrganizationPixForm`. **Objetivo:** validar os campos de divulgação e preservar a chave cadastrada.

| Variação | Entrada e ação | Resultado esperado | Método |
| --- | --- | --- | --- |
| V01 | Validar chave `Doacoes+Pix@EXAMPLE.com` com espaços nas extremidades e enviar também um identificador de ONG | Chave preservada. Os dados limpos contêm chave e beneficiário. | [`test_chave_e_preservada_e_organizacao_do_envio_e_ignorada`](../../apps/organization/tests/unit/test_forms.py#L82) |
| V02 | Validar chave ou beneficiário vazio ou só com espaços | Erro no campo correspondente. | [`test_chave_e_beneficiario_exigem_conteudo`](../../apps/organization/tests/unit/test_forms.py#L91) |
| V03 | Validar chave com LF, CR ou CRLF | Erro no campo da chave. | [`test_chave_recusa_quebras_de_linha`](../../apps/organization/tests/unit/test_forms.py#L102) |
| V04 | Validar ambos os campos com 255 caracteres e, em seguida, enviar 256 em cada campo separadamente | 255 aceito. 256 gera erro de tamanho no campo excedido. | [`test_limite_de_tamanho_e_aplicado_aos_dois_campos`](../../apps/organization/tests/unit/test_forms.py#L112) |

## Unidade — SPEC-S3-US35021-CA35032-dados-completos

**Feature:** #35019. **US:** #35021. **CA:** #35032. **Alvo:** `OrganizationPix.has_complete_data`. **Objetivo:** identificar configurações aptas à divulgação.

| Variação | Estado do modelo e ação | Resultado esperado |
| --- | --- | --- |
| V01 | Consultar a propriedade com chave e beneficiário preenchidos | `True` |
| V02 | Consultar a propriedade com chave ou beneficiário vazio ou só com espaços | `False` para cada campo incompleto |

**Método:** [`test_dados_completos_exigem_chave_e_beneficiario`](../../apps/organization/tests/unit/test_models.py#L101).

## Unidade — SPEC-S3-US35020-CA35038-propriedade

**Feature:** #35019. **US:** #35020. **CA:** #35038. **Alvo:** `OwnOrganizationProfileRequiredMixin.test_func()`. **Objetivo:** exigir perfil de ONG e titularidade do perfil solicitado.

| Variação | Usuário e perfil solicitado | Resultado esperado | Método |
| --- | --- | --- | --- |
| V01 | ONG e seu próprio perfil | `True` | [`test_aceita_ong_dona_do_perfil`](../../apps/organization/tests/unit/test_views.py#L258) |
| V02 | ONG e perfil de outra conta | `False` | [`test_recusa_ong_em_perfil_de_outra_conta`](../../apps/organization/tests/unit/test_views.py#L263) |
| V03 | Voluntária e seu próprio perfil | `False` | [`test_recusa_conta_sem_ong_mesmo_no_proprio_perfil`](../../apps/organization/tests/unit/test_views.py#L268) |

## Unidade — SPEC-S3-US35085-disponibilidade

**Melhoria:** #33377. **US:** #35085. **Alvo:** `Subscription.can_generate_qr_code`. **Objetivo:** aplicar a combinação entre credenciamento e cancelamento à disponibilidade do QR Code.

| Variação | Credenciamento | Evento cancelado | Resultado ao ler a propriedade |
| --- | --- | --- | --- |
| V01 | Habilitado | Não | `True` |
| V02 | Desabilitado | Não | `False` |
| V03 | Habilitado | Sim | `False` |
| V04 | Desabilitado | Sim | `False` |

**Método:** [`test_qr_code_exige_check_in_habilitado_e_evento_sem_cancelamento`](../../apps/volunteer/tests/unit/test_models.py#L29).
