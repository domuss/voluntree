"""Reproduz as seleções de testes do relatório da Sprint 3."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from django.conf import settings
from django.db import connection
from django.test import TestCase, override_settings
from django.test.runner import DiscoverRunner
from django.urls import reverse

from apps.core.tests import ScenarioMixin, WithoutExampleDataMixin
from apps.organization.models import Event, Organization
from apps.social.models import Post
from apps.user.models import Follow
from apps.volunteer.models import Subscription, Volunteer

# O pacote apps.social.tests tem precedência sobre o arquivo homônimo na descoberta.
social_spec = spec_from_file_location(
    "apps.social.sprint3_legacy_tests", Path(settings.BASE_DIR) / "apps/social/tests.py"
)
social_module = module_from_spec(social_spec)
social_spec.loader.exec_module(social_module)


class SprintThreeSocialTests(WithoutExampleDataMixin, social_module.SprintThreeSocialTests):
    pass


class SocialInteractionTests(WithoutExampleDataMixin, social_module.SocialInteractionTests):
    pass


class SprintThreeAuditTests(ScenarioMixin, TestCase):
    def test_34655_unaccent_em_titulo_e_descricao(self):
        self.client.force_login(self.clara)
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1 FROM pg_extension WHERE extname = 'unaccent'")
            self.assertEqual(cursor.fetchone(), (1,))
        for term, expected in (("MUTIRAO", self.event), ("DOACAO", self.other_event), ("PRAÇA", self.event)):
            with self.subTest(term=term):
                response = self.client.get(reverse("event:list_events"), {"q": term})
                self.assertEqual(list(response.context["object_list"]), [expected])

    def test_34940_omite_responsavel_no_get_e_inclui_na_criacao(self):
        self.client.force_login(self.casa)
        create = reverse("event:create_event")
        edit = reverse("event:edit_event", args=[self.event.slug])
        for url in (create, edit):
            form = self.client.get(url).context["form"]
            self.assertEqual(list(form.fields["organizers"].queryset), [self.other_org])
        response = self.client.post(create, self.event_data(organizers=[self.other_org.pk]))
        self.assertEqual(response.status_code, 302)
        event = Event.objects.get(title="Novo evento")
        self.assertCountEqual(event.organizers.all(), [self.org, self.other_org])

    def test_34940_preserva_responsavel_ao_salvar_edicao(self):
        self.client.force_login(self.casa)
        edit = reverse("event:edit_event", args=[self.event.slug])
        data = self.event_data(title=self.event.title, organizers=[self.other_org.pk])
        self.assertEqual(self.client.post(edit, data).status_code, 302)
        self.assertTrue(
            self.event.organizers.filter(pk=self.org.pk).exists(),
            "A ONG que editou o evento perdeu seu vínculo",
        )

    def test_31095_34633_escopo_acesso_e_ordem_basica(self):
        self.client.force_login(self.casa)
        joao = self.joao.volunteer
        clara = self.clara.volunteer
        Subscription.objects.create(volunteer=joao, event=self.event)
        Subscription.objects.create(volunteer=clara, event=self.event)
        unrelated = Volunteer.objects.create(user=self.sem_perfil, cpf="491.509.130-10")
        Subscription.objects.create(volunteer=unrelated, event=self.other_event)
        url = reverse("event:event_volunteers", args=[self.event.slug])
        self.assertEqual(list(self.client.get(url).context["volunteers"]), [clara, joao])
        self.client.force_login(self.vizinha)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_31095_34631_segunda_pagina_precisa_ser_distinta(self):
        self.client.force_login(self.casa)
        for number in range(22):
            user = self.make_user(f"vol{number}", f"Pessoa {number:02d}")
            volunteer = Volunteer.objects.create(user=user, cpf=f"{number:011d}")
            Subscription.objects.create(volunteer=volunteer, event=self.event)
        url = reverse("event:event_volunteers", args=[self.event.slug])
        first = self.client.get(url).context
        second = self.client.get(url, {"page": 2}).context
        self.assertNotEqual(
            list(first["volunteers"]),
            list(second["volunteers"]),
            "As duas requisições devolvem as mesmas 22 inscrições",
        )

    def test_31099_34634_organizadores_precisam_paginar(self):
        self.client.force_login(self.casa)
        for number in range(22):
            user = self.make_user(f"ong{number}", f"ONG {number:02d}")
            org = Organization.objects.create(user=user, cnpj=f"{number:014d}")
            self.event.organizers.add(org)
        url = self.event.get_absolute_url()
        first = self.client.get(url)
        second = self.client.get(url, {"page": 2})
        self.assertContains(first, "ONG 21")
        self.assertContains(second, "ONG 00")
        self.assertContains(second, "ONG 21")
        self.assertTrue(
            second.context.get("is_paginated", False),
            "Os detalhes exibem a lista completa também em page=2",
        )

    def test_31096_34639_34641_protege_conta_alheia_e_inativa(self):
        url = reverse("user:profile", args=[self.joao.pk])
        self.assertEqual(self.client.get(url).status_code, 302)
        self.client.force_login(self.clara)
        profile = self.client.get(url)
        self.assertContains(profile, self.joao.name)
        self.assertNotContains(profile, self.joao.email)
        self.assertNotContains(profile, self.joao.volunteer.cpf)
        self.joao.is_active = False
        self.joao.save(update_fields=["is_active"])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.get(reverse("user:profile", args=[999999])).status_code, 404)

    def test_31097_34638_totais_sociais_nos_perfis(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        self.client.force_login(self.casa)
        profile = self.client.get(reverse("user:profile", args=[self.casa.pk]))
        self.assertTrue(
            "Seguidores" in profile.content.decode(),
            "Perfil próprio omite seguidores mesmo com um vínculo salvo",
        )

    def test_34306_34640_menu_mostra_somente_dados_da_sessao(self):
        self.client.force_login(self.clara)
        response = self.client.get(reverse("social:feed"))
        self.assertContains(response, 'id="profilePopover"')
        self.assertContains(response, self.clara.email)
        self.assertNotContains(response, self.joao.email)
        self.client.logout()
        self.assertEqual(self.client.get(reverse("social:feed")).status_code, 302)

    def test_31117_34643_acao_deixar_de_seguir_no_perfil(self):
        Follow.objects.create(follower=self.clara, followed=self.casa)
        self.client.force_login(self.clara)
        profile = self.client.get(reverse("user:profile", args=[self.casa.pk]))
        self.assertContains(profile, "Seguindo")
        self.assertTrue("Deixar de seguir" in profile.content.decode(), "O perfil exibe Seguindo sem ação de desfazer")

    def test_31111_comentarios_vazios_mostram_mensagem_e_total_zero(self):
        self.client.force_login(self.clara)
        post = Post.objects.create(author=self.casa, title="Sem comentários", content="Publicação")
        response = self.client.get(reverse("social:post_detail", args=[post.pk]))
        self.assertContains(response, "Ainda não há comentários.")
        self.assertEqual(response.context["post"].comment_count, 0)

    def test_32185_32187_admin_edita_perfil_e_preserva_tipo(self):
        self.client.force_login(self.admin)
        url = reverse("admin:user_user_change", args=[self.clara.pk])
        form = self.client.get(url).context["adminform"].form
        self.assertNotIn("profile_type", form.fields)
        data = {
            "username": self.clara.username,
            "name": "Nome novo",
            "email": "clara-nova@example.com",
            "photo_url": "https://example.com/foto.png",
            "profile_type": "organization",
            "_save": "Salvar",
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.clara.refresh_from_db()
        self.assertEqual(
            (self.clara.name, self.clara.email, self.clara.photo_url),
            (data["name"], data["email"], data["photo_url"]),
        )
        self.assertTrue(Volunteer.objects.filter(user=self.clara).exists())
        self.assertFalse(Organization.objects.filter(user=self.clara).exists())


SUITES = {
    "unit": (
        "apps.social.tests.unit.test_models.SocialPersistenceTests.test_post_novo_nao_esta_arquivado",
        "apps.social.tests.unit.test_models.SocialPersistenceTests.test_comentarios_sao_ordenados_por_criacao_e_pk",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_post_arquivado_so_e_visivel_para_o_autor",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_contadores_nao_se_multiplicam_e_ignoram_comentarios_excluidos",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_respostas_ficam_abaixo_do_pai_com_recuo_limitado",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_pai_de_outra_pagina_aparece_apenas_como_contexto",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_pai_excluido_continua_como_contexto_da_resposta",
        "apps.social.tests.unit.test_views.SocialQueryTests.test_comentarios_de_outro_post_nao_entram_no_contexto",
        "apps.organization.tests.unit.test_exports.CSVTextTests",
        "apps.organization.tests.unit.test_views.EventAttendanceQueryTests",
        "apps.organization.tests.unit.test_views.EventDetailsContextTests",
        "apps.organization.tests.unit.test_eventos.EventUnitTests.test_is_active_considera_data_vagas_e_cancelamento",
        "apps.user.tests.unit.test_admin.AdminUserFormTests.test_edicao_recusa_email_de_outra_conta",
        "apps.user.tests.unit.test_admin.AdminUserFormTests.test_edicao_aceita_o_proprio_email_normalizado",
        "apps.user.tests.unit.test_social_settings.SocialSettingsTests",
        "apps.user.tests.unit.test_social_accounts_tags",
    ),
    "functional": (
        f"{__name__}.SprintThreeSocialTests",
        f"{__name__}.SocialInteractionTests.test_only_owner_can_edit_archive_restore",
        f"{__name__}.SocialInteractionTests.test_comment_endpoint_is_post_scoped_chronological_and_paginated",
        f"{__name__}.SocialInteractionTests.test_comment_pages_keep_ancestor_context_without_counting_it_twice",
        "apps.volunteer.tests.test_interests.EventInterestTests",
        "apps.user.tests.functional.test_allauth.AllauthFlowsTests",
        "apps.organization.tests.functional.test_attendance.EventAttendanceTests",
        "apps.organization.tests.functional.test_event_cancellation.EventCancellationTests",
        "apps.organization.tests.functional.test_participant_export.ParticipantExportTests",
        "apps.organization.tests.functional.test_own_checkin.OwnEventCheckInTests",
        "apps.core.tests.functional.test_staticfiles.ProductionStaticFilesTests",
        "apps.organization.tests.functional.test_features.FeatureEventosTests.test_feature_30938_listagem_de_voluntarios_por_evento",
        "apps.organization.tests.functional.test_features.FeatureEventosTests.test_feature_30939_listagem_de_organizacoes_por_evento",
        "apps.organization.tests.functional.test_features.FeatureEventosTests.test_feature_32616_credenciamento_do_evento",
        "apps.user.tests.functional.test_features.FeatureContasTests.test_feature_30909_consulta_de_perfil_de_usuario",
        "apps.user.tests.functional.test_features.FeatureContasTests.test_feature_30420_alteracao_dos_dados_do_perfil",
    ),
    "verificacoes": (f"{__name__}.SprintThreeAuditTests",),
    "legado": ("apps.social.tests.functional.test_features.FeatureSocialTests.test_feature_30963_exclusao_de_post",),
}


class SprintThreeRunner(DiscoverRunner):
    @classmethod
    def add_arguments(cls, parser):
        super().add_arguments(parser)
        parser.add_argument("--sprint3-suite", choices=SUITES, required=True)

    def __init__(self, *, sprint3_suite, **options):
        super().__init__(**options)
        self.sprint3_suite = sprint3_suite

    @override_settings(
        MAILERS={"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}},
    )
    def run_tests(self, test_labels, **kwargs):
        return super().run_tests(test_labels or SUITES[self.sprint3_suite], **kwargs)
