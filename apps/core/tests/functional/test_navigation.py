from html.parser import HTMLParser

from django.test import TestCase, tag
from django.urls import reverse

from apps.core.tests import ScenarioMixin
from apps.social.models import Post
from apps.volunteer.models import Subscription


class Links(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.links = []
        self.anchor = None
        self.heading = False
        self.feed(response.content.decode())

    def handle_starttag(self, tag, attrs):
        if tag == "h3":
            self.heading = True
        elif tag == "a":
            self.anchor = {"attrs": dict(attrs), "text": "", "heading": self.heading}

    def handle_data(self, value):
        if self.anchor is not None:
            self.anchor["text"] += value

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            self.links.append(self.anchor)
            self.anchor = None
        elif tag == "h3":
            self.heading = False


@tag("functional")
class NavigationTests(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.client.force_login(self.clara)

    def assert_back(self, response, expected):
        self.assertEqual(response.status_code, 200)
        links = [link for link in Links(response).links if "data-back-link" in link["attrs"]]
        self.assertTrue(links)
        self.assertTrue(all(link["attrs"]["href"] == expected for link in links))
        self.assertContains(response, 'src="/static/core/navigation.js"')

    def test_detalhes_retornam_a_origem_com_filtros_e_paginacao(self):
        for source in (
            reverse("event:list_events") + "?q=Mutir%C3%A3o&order_by=event_date&page=2",
            reverse("volunteer:mySubscriptions") + "?page=2",
            reverse("volunteer:my_interests") + "?page=3",
            reverse("social:feed") + "?q=evento&order=oldest&page=2",
        ):
            with self.subTest(source=source):
                response = self.client.get(self.event.get_absolute_url(), HTTP_REFERER="http://testserver" + source)
                self.assert_back(response, source)
        self.client.force_login(self.casa)
        source = reverse("event:list_my_events") + "?open=true&page=2"
        self.assert_back(self.client.get(self.event.get_absolute_url(), HTTP_REFERER="http://testserver" + source), source)

    def test_acesso_direto_ou_externo_usa_destino_padrao(self):
        for referrer in ("", "https://externo.example/", "http://testserver" + self.event.get_absolute_url()):
            response = self.client.get(self.event.get_absolute_url(), HTTP_REFERER=referrer)
            self.assert_back(response, reverse("core:home"))

    def test_voltar_no_gerenciamento_tambem_preserva_origem(self):
        self.client.force_login(self.casa)
        source = reverse("event:list_my_events") + "?order_by=event_date&order=-&page=1"
        for name in ("event_attendance", "event_volunteers", "edit_event", "delete_event", "cancel_event"):
            with self.subTest(name=name):
                url = reverse("event:" + name, args=[self.event.slug])
                self.assert_back(self.client.get(url, HTTP_REFERER="http://testserver" + source), source)
        self.assert_back(self.client.get(reverse("event:create_event"), HTTP_REFERER="http://testserver" + source), source)
        self.event.check_in_activated = True
        self.event.save()
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        source = reverse("event:event_attendance", args=[self.event.slug]) + "?attendance=not_checked_in&page=1"
        url = reverse("event:check_in", args=[self.event.slug, self.clara.volunteer.pk])
        self.assert_back(self.client.get(url, HTTP_REFERER="http://testserver" + source), source)

    def test_qrcode_e_publicacoes_tambem_retornam_a_origem(self):
        self.event.check_in_activated = True
        self.event.save()
        Subscription.objects.create(event=self.event, volunteer=self.clara.volunteer)
        source = self.event.get_absolute_url()
        url = reverse("volunteer:qrcode", args=[self.event.slug])
        self.assert_back(self.client.get(url, HTTP_REFERER="http://testserver" + source), source)
        self.client.force_login(self.casa)
        post = Post.objects.create(author=self.casa, title="Ação", content="Participe")
        source = reverse("social:my_posts") + "?q=A%C3%A7%C3%A3o&order=oldest&page=1"
        for name in ("post_detail", "post_likes", "edit_post"):
            url = reverse("social:" + name, args=[post.pk])
            self.assert_back(self.client.get(url, HTTP_REFERER="http://testserver" + source), source)

    def test_titulo_e_icone_da_lista_abrem_os_detalhes(self):
        for user, name in ((self.clara, "event:list_events"), (self.casa, "event:list_my_events")):
            self.client.force_login(user)
            response = self.client.get(reverse(name))
            links = Links(response).links
            for event in response.context["object_list"]:
                heading_links = [link for link in links if link["heading"] and link["attrs"].get("href") == event.get_absolute_url()]
                self.assertEqual(len(heading_links), 1)
                self.assertEqual(heading_links[0]["text"].strip(), event.title)
                self.assertTrue(any(link["attrs"].get("href") == event.get_absolute_url()
                                    and link["attrs"].get("title") == "Ver detalhes" for link in links))
