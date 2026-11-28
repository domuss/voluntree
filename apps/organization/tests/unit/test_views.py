"""Lógica de views e mixins de organização testada diretamente."""

from datetime import timedelta
from types import SimpleNamespace
from unittest.mock import patch

from django.contrib.auth.models import AnonymousUser
from django.http import Http404
from django.test import RequestFactory, SimpleTestCase, TestCase, override_settings, tag

from apps.core.tests import T0, WithoutExampleDataMixin
from apps.organization.mixins import OrganizationRequiredMixin, OwnOrganizationProfileRequiredMixin
from apps.organization.models import Event, Organization
from apps.organization.views import EventAttendanceList, EventDetails, EventList, EventParticipantsExport, EventVolunteerList, _get_event, _get_event_from_org
from apps.user.models import User
from apps.volunteer.models import Subscription, Volunteer


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class EventViewTestCase(WithoutExampleDataMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.casa = User.objects.create_user(username="casa", name="Casa Amiga", email="casa@example.com", password="x")
        cls.org = Organization.objects.create(user=cls.casa, cnpj="11.222.333/0001-81")
        cls.vizinha = User.objects.create_user(username="vizinha", name="ONG Vizinha", email="vizinha@example.com", password="x")
        cls.other_org = Organization.objects.create(user=cls.vizinha, cnpj="11.444.777/0001-61")
        cls.clara = User.objects.create_user(username="clara", name="Clara", email="clara@example.com", password="x")
        Volunteer.objects.create(user=cls.clara, cpf="529.982.247-25")
        cls.joao = User.objects.create_user(username="joao", name="João", email="joao@example.com", password="x")
        Volunteer.objects.create(user=cls.joao, cpf="111.444.777-35")
        # Atributos não correlacionados: cada ordenação produz uma sequência diferente.
        cls.alfa = cls.make("Alfa", "Limpeza da praça", days=2, duration=4, spots=20, org=cls.org)
        cls.bravo = cls.make("Bravo", "Doação de alimentos", days=1, duration=6, spots=8, org=cls.other_org)
        cls.charlie = cls.make("Charlie", "Pintura da escola", days=-2, duration=2, spots=12, org=cls.org)

    @classmethod
    def make(cls, title, description, days, duration, spots, org):
        event = Event.objects.create(title=title, description=description, local="Centro", spots=spots,
                                     duration=duration, event_date=T0 + timedelta(days=days))
        event.organizers.add(org)
        return event

    def setUp(self):
        self.enterContext(patch("django.utils.timezone.now", return_value=T0))

    def request(self, path="/event/list/", user=None, **params):
        request = RequestFactory().get(path, params)
        request.user = user or AnonymousUser()
        return request


@tag("unit")
class EventAttendanceQueryTests(EventViewTestCase):
    def test_exportacao_consulta_evento_e_participantes_sem_totais_ou_paginacao(self):
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.alfa, showed_up_at=T0)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.alfa)
        self.casa.organization
        for export_format in ("csv", "xlsx"):
            for attendance in ("all", "checked_in", "not_checked_in"):
                with self.subTest(export_format=export_format, attendance=attendance), self.assertNumQueries(2):
                    response = EventParticipantsExport.as_view(export_format=export_format)(
                        self.request(user=self.casa, attendance=attendance, page="999"),
                        slug=self.alfa.slug,
                    )
                    self.assertEqual(response.status_code, 200)

    def test_template_com_avatares_nao_consulta_organizacao_por_participante(self):
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.alfa)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.alfa)
        self.casa.organization
        getattr(self.casa, "volunteer", None)
        with self.assertNumQueries(4):
            response = EventAttendanceList.as_view()(
                self.request(user=self.casa), slug=self.alfa.slug
            )
            response.render()
        self.assertContains(response, "Clara")
        self.assertContains(response, "João")
        self.assertContains(response, "data-avatar-seed=")

    def test_consulta_carrega_usuarios_sem_consultas_por_participante(self):
        self.alfa.check_in_activated = True
        self.alfa.save()
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.alfa, showed_up_at=T0)
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.alfa)
        # Carrega a organização da sessão antes de medir a consulta da listagem.
        self.casa.organization
        for attendance, expected in (("checked_in", ["Clara"]), ("all", ["Clara", "João"])):
            with self.subTest(attendance=attendance):
                view = EventAttendanceList()
                view.setup(self.request(user=self.casa, attendance=attendance), slug=self.alfa.slug)
                # Evento autorizado, totais globais, contagem filtrada, página com JOINs.
                with self.assertNumQueries(4):
                    view.object_list = view.get_queryset()
                    context = view.get_context_data()
                    names = [s.volunteer.user.name for s in context["subscriptions"]]
                    statuses = [s.showed_up for s in context["subscriptions"]]
                self.assertEqual(names, expected)
                self.assertEqual(statuses, [True] if attendance == "checked_in" else [True, False])


@tag("unit")
class EventListQueryTests(EventViewTestCase):
    def titles(self, path="/event/list/", user=None, **params):
        view = EventList()
        view.setup(self.request(path, user, **params))
        return [event.title for event in view.get_queryset()]

    def test_ordenacao_padrao_e_pelo_titulo(self):
        self.assertEqual(self.titles(), ["Alfa", "Bravo", "Charlie"])

    def test_ordenacao_por_data_crescente_e_decrescente(self):
        self.assertEqual(self.titles(order_by="event_date"), ["Charlie", "Bravo", "Alfa"])
        self.assertEqual(self.titles(order_by="event_date", order="-"), ["Alfa", "Bravo", "Charlie"])

    def test_ordenacao_por_vagas_e_duracao(self):
        self.assertEqual(self.titles(order_by="spots", order="-"), ["Alfa", "Charlie", "Bravo"])
        self.assertEqual(self.titles(order_by="DURATION"), ["Charlie", "Alfa", "Bravo"])

    def test_campo_de_ordenacao_desconhecido_usa_titulo(self):
        self.assertEqual(self.titles(order_by="local", order="-"), ["Alfa", "Bravo", "Charlie"])

    def test_busca_no_titulo_ou_na_descricao_sem_diferenciar_maiusculas(self):
        self.assertEqual(self.titles(q="BRAVO"), ["Bravo"])
        self.assertEqual(self.titles(q="limpeza"), ["Alfa"])
        self.assertEqual(self.titles(q="inexistente"), [])

    def test_filtro_de_eventos_abertos_e_encerrados(self):
        self.assertEqual(self.titles(open="true"), ["Alfa", "Bravo"])
        self.assertEqual(self.titles(open="FALSE"), ["Charlie"])
        self.assertEqual(self.titles(open=""), ["Alfa", "Bravo", "Charlie"])

    def test_evento_iniciado_nao_aceita_inscricoes_conforme_is_active(self):
        self.charlie.event_date = T0 - timedelta(hours=1)
        self.charlie.save()
        self.assertEqual(self.titles(open="true"), ["Alfa", "Bravo"])
        self.assertEqual(self.titles(open="false"), ["Charlie"])

    def test_filtro_de_duracao_inclui_o_limite(self):
        self.assertEqual(self.titles(duration_gte=4), ["Alfa", "Bravo"])
        self.assertEqual(self.titles(duration_lte=4), ["Alfa", "Charlie"])

    def test_filtro_de_data_exata_a_partir_de_e_ate(self):
        self.assertEqual(self.titles(event_date_e="2030-05-15"), ["Bravo"])
        self.assertEqual(self.titles(event_date_gte="2030-05-16"), ["Alfa"])
        self.assertEqual(self.titles(event_date_lte="2030-05-12"), ["Charlie"])

    def test_filtros_de_atributos_diferentes_se_combinam(self):
        self.assertEqual(self.titles(open="true", duration_gte=5), ["Bravo"])

    def test_meus_eventos_mostra_somente_a_organizacao_autenticada(self):
        self.assertEqual(self.titles("/event/list/my", self.casa), ["Alfa", "Charlie"])
        self.assertEqual(self.titles("/event/list/my", self.casa, q="pintura"), ["Charlie"])

    def test_contexto_indica_se_a_lista_e_de_meus_eventos(self):
        for path, expected in (("/event/list/", False), ("/event/list/my", True)):
            view = EventList()
            view.setup(self.request(path, self.casa))
            view.object_list = view.get_queryset()
            self.assertIs(view.get_context_data()["my"], expected)


@tag("unit")
class EventDetailsContextTests(EventViewTestCase):
    def test_inscricao_e_credenciamento_sao_carregados_em_uma_unica_consulta(self):
        Subscription.objects.create(event=self.alfa, volunteer=self.clara.volunteer, showed_up_at=T0)
        self.clara.volunteer
        getattr(self.clara, "organization", None)
        # Evento e organizadores, inscrição atual e interesse: quatro consultas.
        with self.assertNumQueries(4):
            context = self.context(self.clara)
            self.assertTrue(context["volunteer_subscription"].showed_up)
            self.assertEqual(context["volunteer_subscription"].showed_up_at, T0)

    def context(self, user, event=None):
        view = EventDetails()
        view.setup(self.request(user=user), slug=(event or self.alfa).slug)
        view.object = view.get_object()
        return view.get_context_data()

    def test_voluntario_inscrito_ve_a_propria_inscricao_e_as_vagas(self):
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.alfa)
        context = self.context(self.clara)
        self.assertTrue(context["is_subscribe"])
        self.assertEqual((context["available_spots"], context["participants_count"]), (19, 1))
        self.assertFalse(context["is_organizer"])

    def test_inscricao_de_outra_pessoa_nao_marca_o_voluntario(self):
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.alfa)
        self.assertFalse(self.context(self.clara)["is_subscribe"])

    def test_organizadora_do_evento_e_identificada(self):
        self.assertTrue(self.context(self.casa)["is_organizer"])
        self.assertFalse(self.context(self.vizinha)["is_organizer"])

    def test_evento_futuro_nao_esta_encerrado_e_passado_esta(self):
        self.assertFalse(self.context(self.clara)["event_has_finished"])
        self.assertTrue(self.context(self.clara, self.charlie)["event_has_finished"])
        self.assertTrue(self.context(self.clara)["event_is_active"])
        self.assertFalse(self.context(self.clara, self.charlie)["event_is_active"])

    def test_organizadoras_vem_ordenadas_pelo_nome(self):
        self.alfa.organizers.add(self.other_org)
        view = EventDetails()
        view.setup(self.request(user=self.clara), slug=self.alfa.slug)
        self.assertEqual([org.user.name for org in view.get_object().organizers.all()], ["Casa Amiga", "ONG Vizinha"])


@tag("unit")
class EventLookupTests(EventViewTestCase):
    def test_sem_slug_nao_ha_evento(self):
        self.assertIsNone(_get_event(None))
        self.assertIsNone(_get_event_from_org(self.org, None))

    def test_slug_existente_retorna_o_evento(self):
        self.assertEqual(_get_event("alfa"), self.alfa)
        self.assertEqual(_get_event_from_org(self.org, "alfa"), self.alfa)

    def test_slug_inexistente_gera_404(self):
        with self.assertRaises(Http404):
            _get_event("inexistente")

    def test_evento_de_outra_organizacao_gera_404(self):
        with self.assertRaises(Http404):
            _get_event_from_org(self.other_org, "alfa")

    def test_voluntarios_do_evento_em_ordem_de_nome(self):
        Subscription.objects.create(volunteer=self.joao.volunteer, event=self.alfa)
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.alfa)
        Subscription.objects.create(volunteer=self.clara.volunteer, event=self.bravo)
        view = EventVolunteerList()
        view.setup(self.request(user=self.casa), slug="alfa")
        self.assertEqual([volunteer.user.name for volunteer in view.get_queryset()], ["Clara", "João"])


@tag("unit")
class OrganizationRequiredMixinTests(SimpleTestCase):
    def allowed(self, user):
        mixin = OrganizationRequiredMixin()
        mixin.request = SimpleNamespace(user=user)
        return mixin.test_func()

    def test_permissao_aceita_usuario_com_perfil_organizacao(self):
        self.assertTrue(self.allowed(SimpleNamespace(organization=object())))

    def test_permissao_recusa_usuario_sem_perfil_organizacao(self):
        self.assertFalse(self.allowed(SimpleNamespace(volunteer=object())))


@tag("unit")
class OwnOrganizationProfileRequiredMixinTests(SimpleTestCase):
    def allowed(self, user, profile_pk):
        mixin = OwnOrganizationProfileRequiredMixin()
        mixin.request = SimpleNamespace(user=user)
        mixin.kwargs = {"pk": profile_pk}
        return mixin.test_func()

    def test_aceita_ong_dona_do_perfil(self):
        user = SimpleNamespace(pk=10, organization=object())

        self.assertTrue(self.allowed(user, profile_pk=10))

    def test_recusa_ong_em_perfil_de_outra_conta(self):
        user = SimpleNamespace(pk=10, organization=object())

        self.assertFalse(self.allowed(user, profile_pk=20))

    def test_recusa_conta_sem_ong_mesmo_no_proprio_perfil(self):
        user = SimpleNamespace(pk=10, volunteer=object())

        self.assertFalse(self.allowed(user, profile_pk=10))
