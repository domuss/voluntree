# Relatório de testes — Sprint 3

**Execução:** 30/11/2026, America/Fortaleza. **Baseline:** `9940135e698544b552701ac95320e5420172e944`, commit que integrou o PR #40 à `main`. **Entrega:** Davi Leite Alencar Bezerra. [Plano e especificações da Sprint 3](../tests-specs/funcionais/sprint-3/README.md).

**Ambiente:** Python 3.14.7, Django 6.1.1, SQLite em memória e e-mail em locmem. `ScenarioMixin` usa o relógio de referência 14/05/2030 às 09:00 em America/Fortaleza. Os testes de navegador executaram em Chromium headless 149.0.7827.55.

## Resultado e escopo

A execução cobre os 8 CAs da feature #35019 (US #35020 e #35021) e os 3 cenários da melhoria #33377 (US #35085), conforme os dados do OpenProject fornecidos por Davi. **Os 21 testes Django direcionados passaram.** Os 22 itens funcionais passaram nas camadas previstas. São 19 verificações HTTP e 4 de navegador, com o caso de correspondência do QR Code verificado nas duas camadas.

| App | Camada | Métodos executados | Passaram | Falharam |
| --- | --- | ---: | ---: | ---: |
| `organization` | Unitária | 8 | 8 | 0 |
| `volunteer` | Unitária | 1 | 1 | 0 |
| `user` | Funcional HTTP | 8 | 8 | 0 |
| `volunteer` | Funcional HTTP | 4 | 4 | 0 |
| **Total Django** | | **21** | **21** | **0** |

Os totais por método incluem testes complementares de validação, unicidade e acesso. As quatro verificações de navegador foram executadas à parte e estão identificadas na rastreabilidade abaixo.

## Casos e evidências funcionais por app

### user — Doações via Pix

[Especificação da feature #35019](../tests-specs/funcionais/sprint-3/feature-35019-doacoes-via-pix.md).

| Caso / variação | Camada | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- | --- |
| `TC-S3-US35020-CA35030` | HTTP | Recuperar chave e beneficiário após novo acesso | **Passou.** O formulário apresenta os valores gravados antes de sair. | [Método](../apps/user/tests/functional/test_pix.py#L27) · [log L74](evidencias/2026-11-30/functional.log#L74) |
| `SPEC-S3-US35021-CA35032` / V01 | HTTP | Exibir Doar com os dois campos preenchidos | **Passou.** O perfil oferece o link, que abre os dados de doação. | [Método](../apps/user/tests/functional/test_pix.py#L71) · [log L77](evidencias/2026-11-30/functional.log#L77) |
| `SPEC-S3-US35021-CA35032` / V02–V04 | HTTP | Ocultar Doar sem configuração, sem chave ou sem beneficiário | **Passou.** O botão fica oculto em todos os estados. Para registros incompletos, o link direto também mantém os dados ocultos. | [Método](../apps/user/tests/functional/test_pix.py#L59) · [log L78](evidencias/2026-11-30/functional.log#L78) |
| `TC-S3-US35021-CA35033` | HTTP | Exibir a chave e o beneficiário cadastrados | **Passou.** A resposta contém ambos os valores e fornece a chave exata para cópia, incluindo espaços. | [Método](../apps/user/tests/functional/test_pix.py#L71) · [log L77](evidencias/2026-11-30/functional.log#L77) |
| `SPEC-S3-US35021-CA35034` / V01 | Navegador | Copiar a chave exata e confirmar após sucesso | **Passou.** A Clipboard API simulada recebe a chave intacta e a mensagem aparece após a resolução. | [JavaScript](../apps/user/static/user/pix.js#L6) · [log L7](evidencias/2026-11-30/navegador.log#L7) |
| `SPEC-S3-US35021-CA35034` / V02 | Navegador | Informar falha e permitir seleção manual | **Passou.** A rejeição exibe a mensagem de falha e mantém a chave disponível. | [JavaScript](../apps/user/static/user/pix.js#L12) · [log L8](evidencias/2026-11-30/navegador.log#L8) |
| `TC-S3-US35020-CA35035` | HTTP | Atualizar a configuração e divulgar os valores novos | **Passou.** A edição mantém um registro por ONG e a área de doação exibe a nova chave e o novo beneficiário. | [Persistência](../apps/user/tests/functional/test_pix.py#L41) · [Divulgação](../apps/user/tests/functional/test_pix.py#L89) · [log L74](evidencias/2026-11-30/functional.log#L74) e [L77](evidencias/2026-11-30/functional.log#L77) |
| `TC-S3-US35020-CA35036` | HTTP | Remover o registro e ocultar Doar, inclusive pelo link antigo | **Passou.** A remoção pelo formulário apaga o registro e o link antigo abre o perfil sem área de doação. | [Método](../apps/user/tests/functional/test_pix.py#L100) · [log L80](evidencias/2026-11-30/functional.log#L80) |
| `SPEC-S3-US35020-CA35038` / V01–V03 | HTTP | Recusar cadastro, edição e remoção por outra ONG | **Passou.** As requisições retornam 403, preservando o estado original. | [Método](../apps/user/tests/functional/test_pix.py#L115) · [log L81](evidencias/2026-11-30/functional.log#L81) |
| `TC-S3-US35021-CA35039` | HTTP | Orientar transferência no banco e conferência do beneficiário, com os limites do Voluntree | **Passou.** A resposta contém as orientações e informa a ausência de verificação de titularidade e de confirmação de recebimento. | [Asserções](../apps/user/tests/functional/test_pix.py#L85) · [log L77](evidencias/2026-11-30/functional.log#L77) |

Três métodos HTTP complementares passaram. Eles verificam [a exigência dos dois campos](../apps/user/tests/functional/test_pix.py#L51), [a unicidade por ONG no banco](../apps/user/tests/functional/test_pix.py#L46) e [a autenticação, o perfil de ONG e a proteção CSRF](../apps/user/tests/functional/test_pix.py#L129). [Log L79](evidencias/2026-11-30/functional.log#L79) e [L82–L83](evidencias/2026-11-30/functional.log#L82-L83).

### volunteer — QR Code na listagem de inscrições

[Especificação da melhoria #33377](../tests-specs/funcionais/sprint-3/melhoria-33377-qrcode-na-listagem-de-inscricoes.md).

| Caso / variação | Camada | Esperado | Resultado observado | Teste e evidência |
| --- | --- | --- | --- | --- |
| `TC-S3-US35085-QR01` | HTTP | Abrir o QR Code da inscrição selecionada | **Passou.** As duas inscrições oferecem links distintos e cada resposta fornece o título e o destino de credenciamento da inscrição solicitada. | [Método](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L20) · [log L86](evidencias/2026-11-30/functional.log#L86) |
| `TC-S3-US35085-QR01` | Navegador | Gerar o código para o destino de cada inscrição | **Passou.** Os dois QR Codes renderizados foram decodificados para os destinos esperados. | [Template](../apps/volunteer/templates/volunteer/qrcode.html) · [log L9–L10](evidencias/2026-11-30/navegador.log#L9-L10) |
| `SPEC-S3-US35085-QR02` / V01–V03 | HTTP | Recusar acesso direto a quem não tem permissão | **Passou.** Voluntário sem inscrição recebe 404 sem o título do evento ou o link de credenciamento, ONG recebe 403 e visitante sem sessão recebe 302. | [Método](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L33) · [log L87](evidencias/2026-11-30/functional.log#L87) |
| `SPEC-S3-US35085-QR03` / V01–V02 | HTTP | Ocultar botão após desativação do credenciamento ou cancelamento e informar erro pelo link anterior | **Passou.** A listagem oculta o link e a URL anterior responde com mensagem de indisponibilidade em página 404 sem código. | [Método](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L45) · [log L84](evidencias/2026-11-30/functional.log#L84) |
| `SPEC-S3-US35085-QR03` / V03 | HTTP | Informar a inscrição removida sem exibir QR Code de outro evento | **Passou.** A resposta exibe somente a indisponibilidade, sem o título ou o link da inscrição restante. | [Método](../apps/volunteer/tests/functional/test_subscription_qrcode.py#L59) · [log L85](evidencias/2026-11-30/functional.log#L85) |
| `SPEC-S3-US35085-QR03` / V04 | Navegador | Informar falha do gerador, manter o código oculto e habilitar nova tentativa | **Passou.** Um 404 no carregamento da biblioteca produz a mensagem de falha e deixa a área vazia com a nova tentativa habilitada. | [Template](../apps/volunteer/templates/volunteer/qrcode.html) · [log L11](evidencias/2026-11-30/navegador.log#L11) |

## Casos e evidências unitárias

[Especificações de unidade da Sprint 3](../tests-specs/unitarios/sprint-3.md).

| Caso / variação | Componente | Resultado observado | Evidência |
| --- | --- | --- | --- |
| `SPEC-S3-US35020-formulario-pix` / V01–V04 | `OrganizationPixForm` | **Passou.** Preservou a chave, ignorou o identificador de ONG recebido no formulário e aplicou a obrigatoriedade, a rejeição de quebras de linha e o limite de 255 caracteres. | [4 métodos](../apps/organization/tests/unit/test_forms.py#L81) · [log L4–L7](evidencias/2026-11-30/unit.log#L4-L7) |
| `SPEC-S3-US35021-CA35032-dados-completos` / V01–V02 | `OrganizationPix.has_complete_data` | **Passou.** A elegibilidade exige conteúdo nos dois campos. | [Método](../apps/organization/tests/unit/test_models.py#L101) · [log L8](evidencias/2026-11-30/unit.log#L8) |
| `SPEC-S3-US35020-CA35038-propriedade` / V01–V03 | `OwnOrganizationProfileRequiredMixin` | **Passou.** Somente a ONG titular do perfil é autorizada. | [3 métodos](../apps/organization/tests/unit/test_views.py#L251) · [log L9–L11](evidencias/2026-11-30/unit.log#L9-L11) |
| `SPEC-S3-US35085-disponibilidade` / V01–V04 | `Subscription.can_generate_qr_code` | **Passou.** O código fica disponível para eventos com credenciamento habilitado e sem cancelamento. | [Método](../apps/volunteer/tests/unit/test_models.py#L29) · [log L12](evidencias/2026-11-30/unit.log#L12) |

## Limites da execução

O Chromium executou os scripts sobre páginas renderizadas pelo Django e servidas localmente. A Clipboard API foi simulada para verificar a chave enviada e as mensagens. A leitura foi feita a partir do canvas renderizado com `qrcodejs` 1.0.0 e decodificado com `jsQR` 1.4.0. A execução não abrangeu a área de transferência do sistema, a câmera, a disponibilidade do CDN em produção nem o PostgreSQL.

## Reprodução e evidência bruta

Na baseline indicada, executar o runner Django com as dependências do `uv.lock` e sobrescrever o banco e o e-mail antes de inicializar a aplicação.

```bash
DJANGO_SETTINGS_MODULE=config.settings uv run --locked python - <<'PY'
import django
from django.conf import settings
from django.core.management import call_command

settings.DATABASES = {
    "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"},
}
settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
django.setup()

call_command(
    "test",
    "apps.organization.tests.unit.test_forms.OrganizationPixFormTests",
    "apps.organization.tests.unit.test_models.OrganizationPixModelTests",
    "apps.organization.tests.unit.test_views.OwnOrganizationProfileRequiredMixinTests",
    "apps.volunteer.tests.unit.test_models.SubscriptionQRCodeAvailabilityTests",
    "apps.user.tests.functional.test_pix.OrganizationPixTests",
    "apps.volunteer.tests.functional.test_subscription_qrcode.SubscriptionQRCodeTests",
    verbosity=2,
    interactive=False,
)
PY
```

[Log unitário](evidencias/2026-11-30/unit.log) · [Log funcional HTTP](evidencias/2026-11-30/functional.log) · [Execução conjunta](evidencias/2026-11-30/todos.log) · [Verificações de navegador](evidencias/2026-11-30/navegador.log)
