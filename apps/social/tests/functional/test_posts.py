"""Functional HTTP oracles for social specifications; every variation has fresh data."""
import json
from datetime import timedelta
from urllib.parse import urlencode

from django.test import Client, TestCase, tag
from django.urls import reverse

from apps.social.models import Comment, Post, PostLike
from apps.user.models import User
from apps.core.tests import ScenarioMixin, case


@tag("functional")
class SocialHTTP(ScenarioMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.client.force_login(self.clara)

    def post_fixture(self, author=None, title="Original", content="Texto original", days=0, archived=False):
        post = Post.objects.create(author=author or self.casa, title=title, content=content)
        Post.objects.filter(pk=post.pk).update(created_at=self.clock.return_value + timedelta(days=days), archived_at=self.clock.return_value if archived else None)
        post.refresh_from_db()
        return post

    def comment_fixture(self, post, author=None, content="Comentário original", parent=None):
        return Comment.objects.create(post=post, author=author or self.clara, content=content, parent=parent)

    def json_request(self, method, route, pk, data=None, client=None):
        client = client or self.client
        if method == "get":
            return client.get(reverse(route, args=[pk]), HTTP_ACCEPT="application/json")
        return getattr(client, method)(reverse(route, args=[pk]), data=json.dumps(data or {}), content_type="application/json", HTTP_ACCEPT="application/json")

    def assert_post_unchanged(self, post, original):
        post.refresh_from_db()
        self.assertEqual((post.title, post.content, post.author_id, post.created_at, post.archived_at), original)

    def snapshot(self, post):
        return (post.title, post.content, post.author_id, post.created_at, post.archived_at)

    def csrf_client(self, user=None):
        client = Client(enforce_csrf_checks=True)
        client.force_login(user or self.casa)
        client.get(reverse("social:feed"))
        return client, client.cookies["csrftoken"].value

    @case("TC-S1-US31102-CA32123")
    def test_create_post(self):
        response = self.client.post(reverse("social:feed"), {"title":"Ação solidária", "content":"Encontro na praça"})
        self.assertRedirects(response, reverse("social:feed"))
        post = Post.objects.get()
        self.assertContains(self.client.get(reverse("social:feed")), post.content)
        self.assertEqual(post.title, "Ação solidária")

    @case("TC-S1-US31102-CA32124")
    def test_author_from_session(self):
        self.client.post(reverse("social:feed"), {"title":"Ação solidária", "content":"Encontro na praça", "author":self.casa.pk})
        self.assertEqual(Post.objects.get().author, self.clara)

    @case("TC-S1-US31102-CA32126")
    def test_creation_timestamp(self):
        start = self.clock.return_value
        self.client.post(reverse("social:feed"), {"title":"Ação solidária", "content":"Encontro na praça"})
        self.assertEqual(Post.objects.get().created_at, start)

    @case("TC-S1-US31103-CA32131")
    def test_feed_attributes(self):
        own = self.post_fixture(self.clara, "Clara publica", "Encontro", days=-1)
        other = self.post_fixture(self.casa, "Casa publica", "Apoio")
        response = self.client.get(reverse("social:feed"))
        self.assertEqual(response.status_code, 200)
        for post in (own, other):
            self.assertContains(response, post.title)
            self.assertContains(response, post.content)
            self.assertContains(response, post.author.name)
            self.assertContains(response, post.created_at.strftime("%Y-%m-%dT"))

    @case("TC-S1-US31103-CA32132")
    def test_feed_chronological_order(self):
        old = self.post_fixture(title="P1", days=-2)
        middle = self.post_fixture(title="P2", days=-1)
        new = self.post_fixture(title="P3")
        response = self.client.get(reverse("social:feed"))
        self.assertEqual(list(response.context["posts"]), [new, middle, old])

    @case("TC-S1-US31103-CA32133")
    def test_feed_empty(self):
        self.assertContains(self.client.get(reverse("social:feed")), "Nenhum post ainda")

    @case("TC-S1-US31108-CA32404")
    def test_delete_other_post(self):
        post = self.post_fixture()
        before = self.snapshot(post)
        self.assertEqual(self.client.post(reverse("social:delete_post", args=[post.pk])).status_code, 404)
        self.assert_post_unchanged(post, before)
        self.client.force_login(self.casa)
        self.assertRedirects(self.client.post(reverse("social:delete_post", args=[post.pk])), reverse("social:feed"))
        self.assertFalse(Post.objects.filter(pk=post.pk).exists())

    @case("TC-S1-US31108-exclusao-propria")
    def test_delete_own_permanently(self):
        post = self.post_fixture(self.clara)
        self.comment_fixture(post)
        PostLike.objects.create(post=post, user=self.joao)
        self.assertRedirects(self.client.post(reverse("social:delete_post", args=[post.pk])), reverse("social:feed"))
        self.assertFalse(Post.objects.filter(pk=post.pk).exists())
        self.assertFalse(Comment.objects.filter(post_id=post.pk).exists())
        self.assertFalse(PostLike.objects.filter(post_id=post.pk).exists())
        self.assertNotContains(self.client.get(reverse("social:feed")), 'data-post-title')

    @case("TC-S2-US31106-edicao")
    def test_edit_and_fallback(self):
        self.client.force_login(self.casa)
        post = self.post_fixture()
        identity = (post.pk, post.author_id, post.created_at)
        self.assertEqual(self.json_request("get", "social:edit_post", post.pk).json(), {"id":post.pk, "title":post.title, "content":post.content})
        self.clock.return_value += timedelta(hours=1)
        response = self.json_request("patch", "social:edit_post", post.pk, {"title":" Atualizado ", "content":" Novo conteúdo "})
        self.assertEqual(response.status_code, 200)
        post.refresh_from_db()
        self.assertEqual((post.title, post.content), ("Atualizado", "Novo conteúdo"))
        self.assertEqual((post.pk, post.author_id, post.created_at), identity)
        self.assertEqual(post.updated_at, self.clock.return_value)
        self.assertContains(self.client.get(reverse("social:feed")), "Novo conteúdo")
        self.assertContains(self.client.get(reverse("social:edit_post", args=[post.pk])), "Atualizado")
        response = self.client.post(reverse("social:edit_post", args=[post.pk]), {"title":"Alternativo", "content":"Salvo pelo formulário"})
        self.assertRedirects(response, reverse("social:post_detail", args=[post.pk]))
        post.refresh_from_db()
        self.assertEqual(post.content, "Salvo pelo formulário")

    @case("TC-S2-US31107-arquivar-restaurar")
    def test_archive_and_restore_relations(self):
        post = self.post_fixture()
        comment = self.comment_fixture(post)
        like = PostLike.objects.create(post=post, user=self.clara)
        original = self.snapshot(post)
        self.client.force_login(self.casa)
        response = self.client.post(reverse("social:archive_post", args=[post.pk]), {"action":"archive"}, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["archived"])
        post.refresh_from_db()
        self.assertEqual(post.archived_at, self.clock.return_value)
        self.assertNotContains(self.client.get(reverse("social:feed")), f'id="post-{post.pk}"')
        self.assertNotContains(self.client.get(reverse("social:my_posts")), f'id="post-{post.pk}"')
        self.assertContains(self.client.get(reverse("social:archived_posts")), post.title)
        self.assertEqual(self.client.get(reverse("social:post_detail", args=[post.pk])).status_code, 200)
        self.client.force_login(self.clara)
        self.assertNotContains(self.client.get(reverse("social:user_posts", args=[self.casa.pk])), post.title)
        self.assertEqual(self.client.get(reverse("social:post_detail", args=[post.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("social:archive_post", args=[post.pk]), {"action":"restore"}).status_code, 403)
        self.client.force_login(self.casa)
        self.assertRedirects(self.client.post(reverse("social:archive_post", args=[post.pk]), {"action":"restore"}), reverse("social:my_posts"))
        self.assert_post_unchanged(post, original)
        self.assertTrue(Comment.objects.filter(pk=comment.pk, content=comment.content).exists())
        self.assertTrue(PostLike.objects.filter(pk=like.pk).exists())
        self.assertContains(self.client.get(reverse("social:feed")), post.title)

    @case("TC-S2-US31105-isolamento-ordem")
    def test_user_posts_scope(self):
        old = self.post_fixture(title="Antigo", days=-1)
        new = self.post_fixture(title="Novo")
        self.post_fixture(title="Arquivado", archived=True)
        self.post_fixture(self.joao, "Alheio")
        own = self.post_fixture(self.clara, "Próprio")
        response = self.client.get(reverse("social:user_posts", args=[self.casa.pk]))
        self.assertEqual(list(response.context["posts"]), [new, old])
        self.assertContains(response, self.casa.name)
        self.assertEqual(list(self.client.get(reverse("social:my_posts")).context["posts"]), [own])

    @case("TC-S2-US31110-listagem")
    def test_comments_scope_escaping_count(self):
        post = self.post_fixture()
        a = self.comment_fixture(post, content="A")
        self.clock.return_value += timedelta(minutes=1)
        b = self.comment_fixture(post, self.joao, "<script>alert(1)</script>")
        removed = self.comment_fixture(post, content="Texto retirado")
        Comment.objects.filter(pk=removed.pk).update(deleted_at=self.clock.return_value)
        self.comment_fixture(self.post_fixture(title="Outro"), content="Alheio")
        PostLike.objects.create(post=post, user=self.casa)
        PostLike.objects.create(post=post, user=self.joao)
        response = self.client.get(reverse("social:add_comment", args=[post.pk]), HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["count"], 2)
        self.assertEqual([row["id"] for row in data["results"]], [a.pk, b.pk])
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", data["html"])
        self.assertNotIn("<script>alert(1)</script>", data["html"])
        self.assertNotIn("Texto retirado", data["html"])
        self.assertNotIn("Alheio", data["html"])
        self.assertIn(self.joao.name, data["html"])

    @case("TC-S2-US31115-comentar-responder")
    def test_comment_nested_identity(self):
        post = self.post_fixture()
        response = self.json_request("post", "social:add_comment", post.pk, {"content":" Apoio confirmado ", "author":self.casa.pk, "post":999})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["count"], 1)
        root = Comment.objects.get(pk=response.json()["id"])
        self.assertEqual((root.author, root.post, root.parent_id, root.content), (self.clara, post, None, "Apoio confirmado"))
        self.client.force_login(self.casa)
        response = self.json_request("post", "social:add_comment", post.pk, {"content":"Resposta", "parent_id":root.pk})
        child = Comment.objects.get(pk=response.json()["id"])
        self.assertEqual((child.author, child.parent, child.post), (self.casa, root, post))
        self.client.force_login(self.clara)
        response = self.client.post(reverse("social:add_comment", args=[post.pk]), {"content":"Resposta da resposta", "parent":child.pk})
        last = Comment.objects.get(content="Resposta da resposta")
        self.assertEqual(last.parent, child)
        self.assertEqual(last.author, self.clara)
        self.assertEqual(post.comments.count(), 3)
        self.assertRedirects(response, reverse("social:post_detail", args=[post.pk])+f"?page=1#comment-{last.pk}")

    @case("TC-S2-US32634-CA32643")
    def test_like(self):
        post = self.post_fixture()
        response = self.client.post(reverse("social:like_post", args=[post.pk]), {"action":"like", "user":self.joao.pk}, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"liked":True,"count":1})
        self.assertEqual(PostLike.objects.get().user, self.clara)
        self.assertContains(self.client.get(reverse("social:feed")), 'aria-pressed="true"')

    @case("TC-S2-US32634-CA32644")
    def test_unlike(self):
        post = self.post_fixture()
        PostLike.objects.create(post=post,user=self.clara)
        other = PostLike.objects.create(post=post,user=self.joao)
        response = self.client.post(reverse("social:like_post", args=[post.pk]), {"action":"unlike"}, HTTP_ACCEPT="application/json")
        self.assertEqual(response.json(), {"liked":False,"count":1})
        self.assertFalse(PostLike.objects.filter(post=post,user=self.clara).exists())
        self.assertTrue(PostLike.objects.filter(pk=other.pk).exists())
        self.assertContains(self.client.get(reverse("social:post_detail", args=[post.pk])), 'aria-pressed="false"')

    @case("TC-S2-US32634-CA32645")
    def test_like_idempotence(self):
        post = self.post_fixture()
        for action, count in (("like",1),("like",1),("unlike",0),("unlike",0)):
            with self.subTest(action=action,count=count):
                response = self.client.post(reverse("social:like_post",args=[post.pk]),{"action":action},HTTP_ACCEPT="application/json")
                self.assertEqual(response.json(),{"liked":action=="like","count":count})
                self.assertEqual(post.likes.filter(user=self.clara).count(),count)

    @case("TC-REF-US32648-identidade")
    def test_likes_identity_privacy(self):
        post = self.post_fixture()
        self.casa.photo_url = "https://example.test/photo.png"
        self.casa.save(update_fields=["photo_url"])
        PostLike.objects.create(post=post,user=self.casa)
        self.clock.return_value += timedelta(minutes=1)
        PostLike.objects.create(post=post,user=self.joao)
        response = self.client.get(reverse("social:post_likes",args=[post.pk]),HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(response.status_code,200)
        self.assertEqual([row["id"] for row in data["results"]],[self.joao.pk,self.casa.pk])
        self.assertEqual(set(data["results"][0]),{"id","name","photo_url","url"})
        self.assertEqual(data["results"][1]["photo_url"],self.casa.photo_url)
        self.assertEqual(data["results"][1]["url"],reverse("social:user_posts",args=[self.casa.pk]))
        self.assertNotIn(self.casa.email,response.content.decode())
        html=self.client.get(reverse("social:post_likes",args=[post.pk]))
        self.assertContains(html,self.casa.name)
        self.assertContains(html,self.joao.name)


def publish_variation(identifier, variation, title, content, invalid=None):
    @case(identifier,variation=variation)
    def test(self):
        response=self.client.post(reverse("social:feed"),{"title":title,"content":content})
        if invalid:
            self.assertEqual(response.status_code,200)
            self.assertIn(invalid,response.context["form"].errors)
            self.assertEqual(Post.objects.count(),0)
        else:
            self.assertRedirects(response,reverse("social:feed"))
            post=Post.objects.get()
            self.assertEqual((post.title,post.content,post.author),(title,content,self.clara))
    return test

for variation,content in (("V01",""),("V02","   ")):
    setattr(SocialHTTP,f"test_create_empty_{variation}",publish_variation("SPEC-S1-US31102-CA32125",variation,"Ação solidária",content,"content"))
for variation,title,content,invalid in (("V01","a"*150,"b"*1000,None),("V02","a"*151,"ok","title"),("V03","ok","b"*1001,"content"),("V04","   ","ok","title")):
    setattr(SocialHTTP,f"test_create_limits_{variation}",publish_variation("SPEC-S1-US31102-limites-post",variation,title,content,invalid))


def delete_method(method,status):
    @case("SPEC-S1-US31108-CA32402",variation="V01" if method=="get" else "V02")
    def test(self):
        post=self.post_fixture(self.clara)
        response=getattr(self.client,method)(reverse("social:delete_post",args=[post.pk]))
        self.assertEqual(response.status_code,status)
        self.assertEqual(Post.objects.filter(pk=post.pk).exists(),method=="get")
    return test
SocialHTTP.test_delete_get=delete_method("get",405)
SocialHTTP.test_delete_post=delete_method("post",302)


def edit_validation(variation,data,field,method="patch",raw=False):
    @case("SPEC-S2-US31106-validacao",variation=variation)
    def test(self):
        post=self.post_fixture(self.casa)
        before=self.snapshot(post)
        self.client.force_login(self.casa)
        if raw:
            response=getattr(self.client,method)(reverse("social:edit_post",args=[post.pk]),data=data,content_type="application/json",HTTP_ACCEPT="application/json")
        else:
            response=self.json_request(method,"social:edit_post",post.pk,data)
        self.assertEqual(response.status_code,400)
        self.assertIn(field,response.json()["errors"] if field!="error" else response.json())
        self.assert_post_unchanged(post,before)
        positive=self.json_request("patch","social:edit_post",post.pk,{"title":"Válido","content":"Permitido"})
        self.assertEqual(positive.status_code,200)
    return test
for variation,data,field,method in (("V01",{"title":"   "},"title","patch"),("V02",{"content":"   "},"content","patch"),("V03",{"title":"a"*151},"title","patch"),("V04",{"content":"a"*1001},"content","patch"),("V05",{"content":"ok"},"title","put"),("V06",{"title":"ok"},"content","put")):
    setattr(SocialHTTP,f"test_edit_invalid_{variation}",edit_validation(variation,data,field,method))
for suffix,body in (("truncado",'{"title":'),("lista","[]"),("null","null")):
    setattr(SocialHTTP,f"test_edit_invalid_json_{suffix}",edit_validation(f"V07-{suffix}",body,"error",raw=True))


def edit_transport(variation):
    @case("SPEC-S2-US31106-transporte",variation=variation)
    def test(self):
        post=self.post_fixture()
        self.client.force_login(self.casa)
        identity=(post.pk,post.author_id,post.created_at)
        url=reverse("social:edit_post",args=[post.pk])
        if variation=="V01":
            response=self.json_request("put","social:edit_post",post.pk,{"title":"Novo","content":"Novo texto","author":self.clara.pk})
            expected=("Novo","Novo texto")
        elif variation=="V02":
            response=self.json_request("patch","social:edit_post",post.pk,{"title":"Novo","author":self.clara.pk})
            expected=("Novo",post.content)
        elif variation=="V03":
            response=self.client.patch(url,data=urlencode({"content":"Novo texto","author":self.clara.pk}),content_type="application/x-www-form-urlencoded")
            expected=(post.title,"Novo texto")
        else:
            response=self.client.post(url,{"_method":"PATCH","title":"Novo","author":self.clara.pk})
            expected=("Novo",post.content)
        self.assertEqual(response.status_code,200)
        post.refresh_from_db()
        self.assertEqual((post.title,post.content),expected)
        self.assertEqual((post.pk,post.author_id,post.created_at),identity)
    return test
for variation in ("V01","V02","V03","V04"):
    setattr(SocialHTTP,f"test_edit_transport_{variation}",edit_transport(variation))


def edit_authorization(variation,method="patch",actor="clara",archived=False,csrf=False):
    @case("SPEC-S2-US31106-autorizacao",variation=variation)
    def test(self):
        post=self.post_fixture(archived=archived)
        before=self.snapshot(post)
        if actor=="anonymous": self.client.logout()
        else: self.client.force_login(getattr(self,actor))
        if csrf:
            client,token=self.csrf_client()
            response=self.json_request("patch","social:edit_post",post.pk,{"title":"Novo"},client)
        elif method=="get":
            response=self.client.get(reverse("social:edit_post",args=[post.pk]),HTTP_ACCEPT="application/json")
        elif method=="post":
            response=self.client.post(reverse("social:edit_post",args=[post.pk]),{"title":"Novo","content":"Novo conteúdo"})
        else:
            response=self.json_request(method,"social:edit_post",post.pk,{"title":"Novo","content":"Novo conteúdo"})
        self.assertEqual(response.status_code,302 if actor=="anonymous" else 404 if archived else 403)
        if method=="get": self.assertIn("permissão",response.json()["error"])
        if actor=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        self.assert_post_unchanged(post,before)
        if csrf:
            good = client.patch(reverse("social:edit_post", args=[post.pk]), data=json.dumps({"title":"CSRF válido"}), content_type="application/json", HTTP_X_CSRFTOKEN=token)
            self.assertEqual(good.status_code, 200)
        self.client.force_login(self.casa)
        if archived: Post.objects.filter(pk=post.pk).update(archived_at=None)
        self.assertEqual(self.json_request("patch","social:edit_post",post.pk,{"title":"Permitido"}).status_code,200)
    return test
for var,method,actor,archived,csrf in (("V01","get","clara",False,False),("V02","post","clara",False,False),("V03","put","clara",False,False),("V04","patch","clara",False,False),("V05","patch","casa",True,False),("V06","patch","anonymous",False,False),("V07","patch","casa",False,True)):
    setattr(SocialHTTP,f"test_edit_auth_{var}",edit_authorization(var,method,actor,archived,csrf))


def archive_protection(variation,action="archive",actor="casa",method="post",csrf=False):
    @case("SPEC-S2-US31107-protecao",variation=variation)
    def test(self):
        post=self.post_fixture()
        comment=self.comment_fixture(post)
        like=PostLike.objects.create(post=post,user=self.clara)
        before=self.snapshot(post)
        self.client.force_login(getattr(self,actor)) if actor!="anonymous" else self.client.logout()
        client, token = self.csrf_client() if csrf else (self.client, None)
        response=getattr(client,method)(reverse("social:archive_post",args=[post.pk]),{} if action is None else {"action":action})
        expected=302 if actor=="anonymous" else 403 if actor=="clara" or csrf else 405 if method=="get" else 400
        self.assertEqual(response.status_code,expected)
        if actor=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        self.assert_post_unchanged(post,before)
        self.assertTrue(Comment.objects.filter(pk=comment.pk,content=comment.content).exists())
        self.assertTrue(PostLike.objects.filter(pk=like.pk).exists())
        if csrf:
            self.assertEqual(client.post(reverse("social:archive_post", args=[post.pk]), {"action":"archive"}, HTTP_X_CSRFTOKEN=token).status_code,302)
        self.client.force_login(self.casa)
        self.assertEqual(self.client.post(reverse("social:archive_post",args=[post.pk]),{"action":"archive"}).status_code,302)
    return test
for var,action,actor,method,csrf in (("V01-archive","archive","clara","post",False),("V01-restore","restore","clara","post",False),("V02","archive","casa","get",False),("V03-ausente",None,"casa","post",False),("V03-invalida","invalid","casa","post",False),("V04","archive","anonymous","post",False),("V05","archive","casa","post",True)):
    setattr(SocialHTTP,"test_archive_protection_"+var.replace("-","_"),archive_protection(var,action,actor,method,csrf))


def archived_interaction(variation,kind):
    @case("SPEC-S2-US31107-interacoes",variation=variation)
    def test(self):
        post=self.post_fixture(archived=True)
        comment=self.comment_fixture(post)
        like=PostLike.objects.create(post=post,user=self.casa)
        before=self.snapshot(post)
        self.client.force_login(self.casa)
        def request():
            if kind=="edit": return self.json_request("patch","social:edit_post",post.pk,{"title":"Novo"})
            if kind=="comment": return self.json_request("post","social:add_comment",post.pk,{"content":"Novo"})
            if kind=="delete": return self.client.delete(reverse("social:delete_comment",args=[comment.pk]))
            return self.client.post(reverse("social:like_post",args=[post.pk]),{"action":kind})
        self.assertEqual(request().status_code,404)
        self.assert_post_unchanged(post,before)
        self.assertTrue(Comment.objects.filter(pk=comment.pk,content=comment.content,deleted_at=None).exists())
        self.assertTrue(PostLike.objects.filter(pk=like.pk).exists())
        Post.objects.filter(pk=post.pk).update(archived_at=None)
        self.assertIn(request().status_code,(200,201,302))
    return test
for variation,kind in (("V01","edit"),("V02-like","like"),("V02-unlike","unlike"),("V03","comment"),("V04","delete")):
    setattr(SocialHTTP,"test_archived_"+kind,archived_interaction(variation,kind))


def user_page(variation,page):
    @case("SPEC-S2-US31105-paginacao",variation=variation)
    def test(self):
        posts=[self.post_fixture(title=f"Publicação {n:02}",days=n) for n in range(1,23)]
        self.post_fixture(self.joao,"Alheio")
        self.post_fixture(archived=True)
        response=self.client.get(reverse("social:user_posts",args=[self.casa.pk]),{"page":page})
        expected=list(reversed(posts))[20*(page-1):20*page]
        self.assertEqual(list(response.context["posts"]),expected)
        self.assertEqual(response.context["page_obj"].paginator.count,22)
        self.assertEqual(response.context["page_obj"].paginator.num_pages,2)
        self.assertContains(response,self.casa.name)
        self.assertNotContains(response,"Alheio")
    return test
SocialHTTP.test_user_page_1=user_page("V01",1)
SocialHTTP.test_user_page_2=user_page("V02",2)


def read_access(identifier,variation,route,condition,status,kind):
    @case(identifier,variation=variation)
    def test(self):
        post=self.post_fixture()
        pk=self.casa.pk if kind=="user" else post.pk
        if kind == "user" and condition == "empty":
            Post.objects.filter(pk=post.pk).update(archived_at=self.clock.return_value)
        if condition=="missing": pk=999999
        elif condition=="inactive":
            self.casa.is_active=False
            self.casa.save(update_fields=["is_active"])
        elif condition=="archived": Post.objects.filter(pk=post.pk).update(archived_at=self.clock.return_value)
        elif condition=="anonymous": self.client.logout()
        method="post" if condition=="method" else "get"
        response=getattr(self.client,method)(reverse(route,args=[pk]),HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code,status)
        if condition=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        if status==200:
            if kind=="user":
                self.assertContains(response,self.casa.name)
                self.assertContains(response,"Nenhum post ainda")
            else:
                self.assertEqual(response.json()["count"],0)
                self.assertEqual(response.json()["results"],[])
                self.assertIn("comentários" if kind=="comments" else "curtidas",response.json()["html"])
        self.assertEqual(Comment.objects.count(),0)
        self.assertEqual(PostLike.objects.count(),0)
        if status!=200:
            self.client.force_login(self.clara)
            Post.objects.filter(pk=post.pk).update(archived_at=None)
            self.casa.is_active=True
            self.casa.save(update_fields=["is_active"])
            goodpk=self.casa.pk if kind=="user" else post.pk
            self.assertEqual(self.client.get(reverse(route,args=[goodpk])).status_code,200)
    return test
for kind,identifier,route,states in (
("user","SPEC-S2-US31105-vazio-acesso","social:user_posts",(("V01","empty",200),("V02","missing",404),("V03","inactive",404),("V04","anonymous",302))),
("comments","SPEC-S2-US31110-acesso-vazio","social:add_comment",(("V01","empty",200),("V02","anonymous",302),("V03","missing",404),("V04","archived",404))),
("likes","SPEC-REF-US32648-acesso-vazio","social:post_likes",(("V01","empty",200),("V02","anonymous",302),("V03","missing",404),("V04","archived",404),("V05","method",405)))):
    for variation,condition,status in states:
        setattr(SocialHTTP,f"test_{kind}_read_{variation}",read_access(identifier,variation,route,condition,status,kind))


def comments_page(variation,page,deleted=False):
    @case("SPEC-S2-US31110-paginacao-contexto",variation=variation)
    def test(self):
        post=self.post_fixture()
        comments=[]
        for n in range(22):
            self.clock.return_value += timedelta(minutes=1)
            comments.append(self.comment_fixture(post,content=f"Comentário {n:02}",parent=comments[0] if n==21 else None))
        separate=self.comment_fixture(post,content="Separado excluído")
        Comment.objects.filter(pk=separate.pk).update(deleted_at=self.clock.return_value)
        if deleted:
            self.assertEqual(self.client.delete(reverse("social:delete_comment",args=[comments[0].pk])).status_code,200)
        response=self.client.get(reverse("social:add_comment",args=[post.pk]),{"page":page},HTTP_ACCEPT="application/json")
        data=response.json()
        active=comments[1:] if deleted else comments
        self.assertEqual(data["count"],len(active))
        self.assertEqual(data["num_pages"],2)
        self.assertEqual([r["id"] for r in data["results"]],[c.pk for c in active[20*(page-1):20*page]])
        self.assertNotIn("Separado excluído",data["html"])
        if page==2:
            self.assertIn(f'id="comment-{comments[0].pk}"',data["html"])
            self.assertIn("data-comment-context",data["html"])
        if deleted:
            self.assertIn("Comentário excluído",data["html"])
            self.assertNotIn("Comentário 00",data["html"])
    return test
SocialHTTP.test_comments_page1=comments_page("V01",1)
SocialHTTP.test_comments_page2=comments_page("V02",2)
SocialHTTP.test_comments_deleted_context=comments_page("V03",2,True)


def comment_validation(variation,content="Válido",parent_kind="valid",parent_value=None,field=None):
    @case("SPEC-S2-US31115-validacao",variation=variation)
    def test(self):
        post=self.post_fixture()
        parent=self.comment_fixture(post)
        target=parent
        if parent_kind=="foreign": target=self.comment_fixture(self.post_fixture(title="Outro"))
        elif parent_kind=="deleted": Comment.objects.filter(pk=parent.pk).update(deleted_at=self.clock.return_value)
        count=Comment.objects.count()
        payload={"content":content,"parent_id":parent_value if parent_kind=="invalid" else target.pk}
        response=self.json_request("post","social:add_comment",post.pk,payload)
        self.assertEqual(response.status_code,400 if field or parent_kind=="invalid" else 404)
        if field: self.assertIn(field,response.json()["errors"])
        self.assertEqual(Comment.objects.count(),count)
        if parent_kind=="deleted": Comment.objects.filter(pk=parent.pk).update(deleted_at=None)
        positive=self.json_request("post","social:add_comment",post.pk,{"content":"Permitido","parent_id":parent.pk})
        self.assertEqual(positive.status_code,201)
        self.assertEqual(Comment.objects.count(),count+1)
    return test
for variation,content in (("V01",""),("V02","   "),("V03","x"*1001)):
    setattr(SocialHTTP,"test_comment_invalid_content_"+variation,comment_validation(variation,content,field="content"))
SocialHTTP.test_comment_foreign_parent=comment_validation("V04",parent_kind="foreign")
SocialHTTP.test_comment_deleted_parent=comment_validation("V05",parent_kind="deleted")
for suffix,value in (("texto","abc"),("negativo","-1"),("unicode","١")):
    setattr(SocialHTTP,"test_comment_parent_"+suffix,comment_validation("V06-"+suffix,parent_kind="invalid",parent_value=value))


def comment_limit(variation,content):
    @case("SPEC-S2-US31115-acesso-limites",variation=variation)
    def test(self):
        post=self.post_fixture()
        response=self.json_request("post","social:add_comment",post.pk,{"content":content})
        self.assertEqual(response.status_code,201)
        self.assertEqual(response.json()["count"],1)
        self.assertEqual(Comment.objects.get().content,content)
    return test
SocialHTTP.test_comment_min=comment_limit("V01","x")
SocialHTTP.test_comment_max=comment_limit("V02","x"*1000)


def comment_access(variation,condition):
    @case("SPEC-S2-US31115-acesso-limites",variation=variation)
    def test(self):
        post=self.post_fixture()
        pk=post.pk
        if condition=="anonymous": self.client.logout()
        elif condition=="archived": Post.objects.filter(pk=post.pk).update(archived_at=self.clock.return_value)
        elif condition=="missing": pk=999999
        client, token = self.csrf_client(self.clara) if condition.startswith("csrf") else (self.client, None)
        extra={"HTTP_X_CSRFTOKEN":"wrong"} if condition=="csrf-invalid" else {}
        response=client.post(reverse("social:add_comment",args=[pk]),{"content":"Permitido"},HTTP_ACCEPT="application/json",**extra)
        self.assertEqual(response.status_code,302 if condition=="anonymous" else 403 if condition.startswith("csrf") else 404)
        if condition=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        self.assertEqual(Comment.objects.count(),0)
        if condition.startswith("csrf"):
            good=client.post(reverse("social:add_comment",args=[post.pk]), {"content":"Controle CSRF"}, HTTP_X_CSRFTOKEN=token, HTTP_ACCEPT="application/json")
            self.assertEqual(good.status_code,201)
        self.client.force_login(self.clara)
        Post.objects.filter(pk=post.pk).update(archived_at=None)
        self.assertEqual(self.json_request("post","social:add_comment",post.pk,{"content":"Permitido"}).status_code,201)
    return test
for var,condition in (("V03","anonymous"),("V04","archived"),("V05","missing"),("V06-ausente","csrf-missing"),("V06-invalido","csrf-invalid")):
    setattr(SocialHTTP,"test_comment_access_"+condition.replace("-","_"),comment_access(var,condition))


def comment_delete(variation,actor):
    @case("SPEC-S2-US31112-exclusao",variation=variation)
    def test(self):
        post=self.post_fixture()
        parent=self.comment_fixture(post)
        reply=self.comment_fixture(post,self.joao,"Resposta preservada",parent)
        self.client.force_login(getattr(self,actor))
        response=self.client.delete(reverse("social:delete_comment",args=[parent.pk]))
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.json(),{"id":parent.pk,"count":1})
        parent.refresh_from_db()
        self.assertEqual(parent.content,"")
        self.assertEqual(parent.deleted_at,self.clock.return_value)
        reply.refresh_from_db()
        self.assertEqual(reply.parent_id,parent.pk)
        self.assertEqual(reply.content,"Resposta preservada")
        response=self.client.post(reverse("social:delete_comment",args=[parent.pk]),HTTP_ACCEPT="application/json")
        self.assertEqual(response.json()["count"],1)
        detail=self.client.get(reverse("social:post_detail",args=[post.pk]))
        self.assertContains(detail,"Comentário excluído")
        self.assertContains(detail,reply.content)
        self.assertNotContains(detail,"Comentário original")
    return test
SocialHTTP.test_comment_delete_author=comment_delete("V01","clara")
SocialHTTP.test_comment_delete_post_author=comment_delete("V02","casa")


def delete_comment_protection(variation,condition,method="delete"):
    @case("SPEC-S2-US31112-protecao",variation=variation)
    def test(self):
        post=self.post_fixture()
        comment=self.comment_fixture(post)
        reply=self.comment_fixture(post,self.joao,"Resposta preservada",comment)
        pk=comment.pk
        if condition=="third": self.client.force_login(self.joao)
        elif condition=="anonymous": self.client.logout()
        elif condition=="archived": Post.objects.filter(pk=post.pk).update(archived_at=self.clock.return_value)
        elif condition=="missing": pk=999999
        client, token = self.csrf_client(self.clara) if condition=="csrf" else (self.client, None)
        response=getattr(client,method)(reverse("social:delete_comment",args=[pk]))
        self.assertEqual(response.status_code,403 if condition in {"third","csrf"} else 302 if condition=="anonymous" else 405 if method=="get" else 404)
        if condition=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        comment.refresh_from_db()
        self.assertEqual(comment.content,"Comentário original")
        self.assertIsNone(comment.deleted_at)
        self.assertEqual(post.comments.filter(deleted_at=None).count(),2)
        self.assertTrue(Comment.objects.filter(pk=reply.pk,parent=comment).exists())
        if condition=="csrf":
            self.assertEqual(client.delete(reverse("social:delete_comment",args=[comment.pk]), HTTP_X_CSRFTOKEN=token).status_code,200)
        if condition=="third":
            self.assertNotContains(self.client.get(reverse("social:post_detail",args=[post.pk])),reverse("social:delete_comment",args=[comment.pk]))
        self.client.force_login(self.clara)
        Post.objects.filter(pk=post.pk).update(archived_at=None)
        self.assertEqual(self.client.delete(reverse("social:delete_comment",args=[comment.pk])).status_code,200)
    return test
for var,condition,method in (("V01","third","delete"),("V02","method","get"),("V03-post","anonymous","post"),("V03-delete","anonymous","delete"),("V04","archived","delete"),("V05","missing","delete"),("V06","csrf","delete")):
    setattr(SocialHTTP,"test_delete_comment_protection_"+var.replace("-","_"),delete_comment_protection(var,condition,method))


def like_counts(variation,already,action,count):
    @case("SPEC-S2-US32634-CA32646",variation=variation)
    def test(self):
        post=self.post_fixture()
        PostLike.objects.create(post=post,user=self.casa)
        PostLike.objects.create(post=post,user=self.joao)
        if already: PostLike.objects.create(post=post,user=self.clara)
        response=self.client.post(reverse("social:like_post",args=[post.pk]),{"action":action},HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.json(),{"liked":action=="like","count":count})
        self.assertEqual(post.likes.count(),count)
        response=self.client.get(reverse("social:post_detail",args=[post.pk]))
        self.assertContains(response,f"{count} curtidas")
        self.assertContains(response,'aria-pressed="'+str(action=="like").lower()+'"')
    return test
SocialHTTP.test_like_count_add=like_counts("V01",False,"like",3)
SocialHTTP.test_like_count_remove=like_counts("V02",True,"unlike",2)


def like_access(variation,condition,action="like"):
    @case("SPEC-S2-US32634-acesso-curtida",variation=variation)
    def test(self):
        post=self.post_fixture()
        other=PostLike.objects.create(post=post,user=self.joao)
        pk=post.pk
        if condition=="anonymous": self.client.logout()
        elif condition=="missing": pk=999999
        elif condition=="archived": Post.objects.filter(pk=post.pk).update(archived_at=self.clock.return_value)
        client, token = self.csrf_client(self.clara) if condition.startswith("csrf") else (self.client, None)
        data={} if action is None else {"action":action}
        kwargs={"HTTP_X_CSRFTOKEN":"wrong"} if condition=="csrf-invalid" else {}
        method="get" if condition=="method" else "post"
        response=getattr(client,method)(reverse("social:like_post",args=[pk]),data,HTTP_ACCEPT="application/json",**kwargs)
        self.assertEqual(response.status_code,302 if condition=="anonymous" else 405 if condition=="method" else 403 if condition.startswith("csrf") else 400 if condition=="action" else 404)
        if condition=="anonymous":
            self.assertTrue(response.url.startswith(reverse("user:login")+"?next="))
        self.assertEqual(post.likes.count(),1)
        self.assertTrue(PostLike.objects.filter(pk=other.pk).exists())
        self.assertFalse(post.likes.filter(user=self.clara).exists())
        if condition.startswith("csrf"):
            good=client.post(reverse("social:like_post",args=[post.pk]), {"action":"like"}, HTTP_X_CSRFTOKEN=token)
            self.assertEqual(good.status_code,302)
        self.client.force_login(self.clara)
        Post.objects.filter(pk=post.pk).update(archived_at=None)
        self.assertEqual(self.client.post(reverse("social:like_post",args=[post.pk]),{"action":"like"}).status_code,302)
        self.assertEqual(post.likes.count(),2)
    return test
for var,condition,action in (("V01","anonymous","like"),("V02","method","like"),("V03","missing","like"),("V04-ausente","csrf-missing","like"),("V04-invalido","csrf-invalid","like"),("V05-ausente","action",None),("V05-invalida","action","toggle"),("V06","archived","like")):
    setattr(SocialHTTP,"test_like_access_"+var.replace("-","_"),like_access(var,condition,action))


def likes_page(variation,page):
    @case("SPEC-REF-US32648-paginacao",variation=variation)
    def test(self):
        post=self.post_fixture()
        users=[]
        for n in range(22):
            user=User.objects.create_user(username=f"curtidor{n}",email=f"curtidor{n}@example.com",name=f"Curtidor {n:02}",password=None)
            self.clock.return_value += timedelta(minutes=1)
            PostLike.objects.create(post=post,user=user)
            users.append(user)
        PostLike.objects.create(post=self.post_fixture(title="Outro"),user=self.clara)
        response=self.client.get(reverse("social:post_likes",args=[post.pk]),{"page":page},HTTP_ACCEPT="application/json")
        data=response.json()
        self.assertEqual(data["count"],22)
        self.assertEqual(data["num_pages"],2)
        self.assertEqual([u["id"] for u in data["results"]],[u.pk for u in list(reversed(users))[20*(page-1):20*page]])
        self.assertNotIn(self.clara.pk,[u["id"] for u in data["results"]])
    return test
SocialHTTP.test_likes_page1=likes_page("V01",1)
SocialHTTP.test_likes_page2=likes_page("V02",2)


# Regressões existentes da aplicação social.
from django.test import TestCase
from django.urls import reverse

from apps.organization.models import Organization
from apps.user.models import User
from apps.volunteer.models import Volunteer

from apps.social.models import Post


@tag("functional")
class FeedTests(TestCase):
    def setUp(self):
        self.volunteer = User.objects.create_user(
            email="maria@example.com", username="maria", name="Maria", password="senha-forte-123"
        )
        Volunteer.objects.create(user=self.volunteer, cpf="529.982.247-25")

        self.organization = User.objects.create_user(
            email="casa@example.com", username="casa", name="Casa Amiga", password="senha-forte-123"
        )
        Organization.objects.create(user=self.organization, cnpj="11.222.333/0001-81")

    def test_feed_requires_login(self):
        response = self.client.get(reverse("social:feed"))
        self.assertRedirects(
            response,
            f"{reverse('user:login')}?next={reverse('social:feed')}",
        )

    def test_create_post_sets_logged_user_as_author(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "Olá!", "content": "Primeiro post!"}
        )

        self.assertRedirects(response, reverse("social:feed"))
        post = Post.objects.get()
        self.assertEqual(post.author, self.volunteer)
        self.assertEqual(post.title, "Olá!")
        self.assertEqual(post.content, "Primeiro post!")

    def test_blank_post_is_rejected(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "Olá!", "content": "   "}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.exists())

    def test_post_without_title_is_rejected(self):
        self.client.force_login(self.volunteer)
        response = self.client.post(
            reverse("social:feed"), {"title": "   ", "content": "Conteúdo"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Post.objects.exists())

    def test_feed_lists_posts_with_author_type(self):
        Post.objects.create(author=self.volunteer, title="Primeiro dia", content="Post da Maria")
        Post.objects.create(author=self.organization, title="Mutirão na praia", content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("social:feed"))

        self.assertContains(response, "Primeiro dia")
        self.assertContains(response, "Mutirão na praia")
        self.assertContains(response, "Post da Maria")
        self.assertContains(response, "Post da ONG")
        self.assertContains(response, ">ONG</span>", html=False)
        self.assertContains(response, ">Voluntário</span>", html=False)

    def test_author_can_delete_own_post(self):
        post = Post.objects.create(author=self.volunteer, content="Vou apagar")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("social:delete_post", args=[post.pk]))

        self.assertRedirects(response, reverse("social:feed"))
        self.assertFalse(Post.objects.exists())

    def test_user_cannot_delete_someone_elses_post(self):
        post = Post.objects.create(author=self.organization, content="Post da ONG")
        self.client.force_login(self.volunteer)

        response = self.client.post(reverse("social:delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())

    def test_delete_requires_post_method(self):
        post = Post.objects.create(author=self.volunteer, content="Fica")
        self.client.force_login(self.volunteer)

        response = self.client.get(reverse("social:delete_post", args=[post.pk]))

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())


@tag("functional")
class SocialInteractionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user(email="owner@example.com", username="owner", name="Autora", password="senha-forte-123")
        cls.other = User.objects.create_user(email="other@example.com", username="other", name="Leitora", password="senha-forte-123")
        cls.post = Post.objects.create(author=cls.owner, title="Mutirão", content="Vamos ajudar!")

    def setUp(self):
        self.client.force_login(self.owner)

    def url(self, name, pk=None):
        return reverse(f"social:{name}", args=[self.post.pk if pk is None else pk])

    def test_like_state_and_count_follow_all_acceptance_criteria(self):
        from apps.social.models import PostLike
        self.client.force_login(self.other)
        for action, liked, count in [("like", True, 1), ("like", True, 1), ("unlike", False, 0), ("unlike", False, 0)]:
            response = self.client.post(self.url("like_post"), {"action": action}, HTTP_ACCEPT="application/json")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), {"liked": liked, "count": count})
            self.assertEqual(PostLike.objects.count(), count)
            feed = self.client.get(reverse("social:feed"))
            self.assertContains(feed, 'aria-pressed="true"' if liked else 'aria-pressed="false"')
        self.assertEqual(self.client.get(self.url("like_post")).status_code, 405)
        self.assertEqual(self.client.post(self.url("like_post"), {"action": "invalid"}).status_code, 400)

    def test_like_uniqueness_is_enforced_by_database(self):
        from django.db import IntegrityError, transaction
        from apps.social.models import PostLike
        PostLike.objects.create(post=self.post, user=self.owner)
        with self.assertRaises(IntegrityError), transaction.atomic():
            PostLike.objects.create(post=self.post, user=self.owner)

    def test_anonymous_cannot_mutate(self):
        from apps.social.models import Comment, PostLike
        self.client.logout()
        for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Oi"}), ("archive_post", {"action": "archive"}), ("edit_post", {"title": "X", "content": "Y"})]:
            self.assertEqual(self.client.post(self.url(name), data).status_code, 302)
        self.assertFalse(PostLike.objects.exists())
        self.assertFalse(Comment.objects.exists())
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Mutirão")
        self.assertIsNone(self.post.archived_at)

    def test_only_owner_can_edit_archive_restore(self):
        self.client.force_login(self.other)
        for name, data in [("edit_post", {"title": "Mudou", "content": "X"}), ("archive_post", {"action": "archive"}), ("archive_post", {"action": "restore"})]:
            self.assertEqual(self.client.post(self.url(name), data).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("edit_post")).status_code, 200)
        self.client.post(self.url("edit_post"), {"title": "Atualizado", "content": "Novo texto", "author": self.other.pk})
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Atualizado")
        self.assertEqual(self.post.author, self.owner)
        for content in ["   ", "a" * 1001]:
            self.client.post(self.url("edit_post"), {"title": "Falha", "content": content})
            self.post.refresh_from_db()
            self.assertEqual(self.post.title, "Atualizado")

    def test_archive_is_private_reversible_and_blocks_interactions(self):
        from apps.social.models import Comment, PostLike
        comment = Comment.objects.create(post=self.post, author=self.owner, content="Preservar")
        PostLike.objects.create(post=self.post, user=self.other)
        self.client.post(self.url("archive_post"), {"action": "archive"})
        self.assertNotContains(self.client.get(reverse("social:feed")), "Vamos ajudar!")
        self.assertContains(self.client.get(reverse("social:archived_posts")), "Vamos ajudar!")
        self.assertEqual(self.client.get(self.url("post_detail")).status_code, 200)
        for user in [self.owner, self.other]:
            self.client.force_login(user)
            for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Bloqueado"})]:
                self.assertEqual(self.client.post(self.url(name), data).status_code, 404)
        self.assertEqual(self.client.get(self.url("post_detail")).status_code, 404)
        self.assertEqual(self.client.get(self.url("post_likes")).status_code, 404)
        self.assertNotContains(self.client.get(self.url("user_posts", self.owner.pk)), "Vamos ajudar!")
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("archive_post")).status_code, 405)
        self.client.post(self.url("archive_post"), {"action": "restore"})
        self.assertContains(self.client.get(reverse("social:feed")), "Vamos ajudar!")
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertEqual(PostLike.objects.count(), 1)

    def test_user_lists_are_filtered_and_paginated(self):
        Post.objects.create(author=self.other, title="Outro autor", content="Outro")
        Post.objects.bulk_create([Post(author=self.owner, title=f"Post {i}", content="Texto") for i in range(21)])
        response = self.client.get(reverse("social:my_posts"))
        self.assertNotContains(response, "Outro autor")
        self.assertEqual(len(response.context["posts"]), 20)
        response = self.client.get(self.url("user_posts", self.owner.pk), {"page": 2})
        self.assertEqual(len(response.context["posts"]), 2)

    def test_create_reply_and_nested_reply_with_authenticated_author(self):
        from apps.social.models import Comment
        self.client.post(self.url("add_comment"), {"content": "Primeiro", "author": self.other.pk})
        root = Comment.objects.get()
        self.assertEqual(root.author, self.owner)
        self.client.force_login(self.other)
        self.client.post(self.url("add_comment"), {"content": "Resposta", "parent": root.pk})
        reply = Comment.objects.get(parent=root)
        self.client.post(self.url("add_comment"), {"content": "Outra resposta", "parent": reply.pk})
        response = self.client.get(self.url("post_detail"))
        self.assertContains(response, "Primeiro")
        self.assertContains(response, "Outra resposta")
        self.assertEqual([c.content for c in response.context["comments"]], ["Primeiro", "Resposta", "Outra resposta"])
        self.assertEqual(response.context["post"].comment_count, 3)

    def test_invalid_comments_and_cross_post_replies_are_rejected(self):
        from apps.social.models import Comment
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        foreign = Comment.objects.create(post=other_post, author=self.other, content="Fora")
        for content in ["   ", "a" * 1001]:
            response = self.client.post(self.url("add_comment"), {"content": content})
            self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "X", "parent": foreign.pk}).status_code, 404)
        self.assertFalse(self.post.comments.exists())
        self.assertEqual(self.client.get(self.url("add_comment")).status_code, 200)

    def test_comment_deletion_removes_text_preserves_replies_and_checks_author(self):
        from apps.social.models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Remover texto")
        reply = Comment.objects.create(post=self.post, author=self.other, content="Manter resposta", parent=root)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.url("delete_comment", root.pk)).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("delete_comment", root.pk)).status_code, 405)
        self.client.post(self.url("delete_comment", root.pk))
        root.refresh_from_db()
        self.assertEqual(root.content, "")
        self.assertIsNotNone(root.deleted_at)
        self.assertTrue(Comment.objects.filter(pk=reply.pk).exists())
        response = self.client.get(self.url("post_detail"))
        self.assertContains(response, "Comentário excluído")
        self.assertContains(response, "Manter resposta")
        self.assertEqual(response.context["post"].comment_count, 1)
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "Nova", "parent": root.pk}).status_code, 404)

    def test_likes_consultation_has_identity_order_pagination_and_empty_state(self):
        from apps.social.models import PostLike
        response = self.client.get(self.url("post_likes"))
        self.assertContains(response, "ainda não recebeu curtidas")
        PostLike.objects.create(post=self.post, user=self.owner)
        PostLike.objects.create(post=self.post, user=self.other)
        response = self.client.get(self.url("post_likes"))
        self.assertContains(response, "Autora")
        self.assertContains(response, "Leitora")
        self.assertEqual([like.user for like in response.context["page_obj"]], [self.other, self.owner])
        self.assertEqual(self.client.post(self.url("post_likes")).status_code, 405)

    def test_mutations_require_csrf(self):
        from django.test import Client
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        for name, data in [("like_post", {"action": "like"}), ("add_comment", {"content": "Oi"}), ("archive_post", {"action": "archive"})]:
            self.assertEqual(client.post(self.url(name), data).status_code, 403)

    def test_counts_are_not_multiplied_by_comments_and_likes_and_text_is_escaped(self):
        from apps.social.models import Comment, PostLike
        PostLike.objects.create(post=self.post, user=self.owner)
        PostLike.objects.create(post=self.post, user=self.other)
        Comment.objects.create(post=self.post, author=self.owner, content='<script>alert(1)</script>')
        Comment.objects.create(post=self.post, author=self.other, content='Segundo')
        response = self.client.get(self.url('post_detail'))
        self.assertEqual(response.context['post'].like_count, 2)
        self.assertEqual(response.context['post'].comment_count, 2)
        self.assertContains(response, '&lt;script&gt;alert(1)&lt;/script&gt;')
        self.assertNotContains(response, '<script>alert(1)</script>')

    def test_reply_target_must_be_a_valid_identifier(self):
        self.assertEqual(self.client.get(self.url('post_detail'), {'reply_to': 'invalid'}).status_code, 400)
        self.assertEqual(self.client.post(self.url('add_comment'), {'content': 'Texto', 'parent': 'invalid'}).status_code, 400)

    def test_put_replaces_fields_and_patch_preserves_omitted_fields(self):
        response = self.client.put(self.url("edit_post"), {
            "title": "Título novo", "content": "Conteúdo novo", "author": self.other.pk,
        }, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["content"], "Conteúdo novo")
        response = self.client.patch(self.url("edit_post"), {"title": "Só o título"}, content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Só o título")
        self.assertEqual(self.post.content, "Conteúdo novo")
        self.assertEqual(self.post.author, self.owner)
        self.assertContains(self.client.get(self.url("post_detail")), "Só o título")
        self.assertContains(self.client.get(reverse("social:feed")), "Conteúdo novo")

    def test_edit_validates_required_fields_lengths_and_malformed_bodies(self):
        for method, data in [
            ("put", {"title": "Falta texto"}),
            ("put", {"content": "Falta título"}),
            ("patch", {"content": "  "}),
            ("patch", {"title": "  "}),
            ("patch", {"title": "a" * 151}),
            ("patch", {"content": "a" * 1001}),
        ]:
            with self.subTest(method=method, data=data):
                response = getattr(self.client, method)(self.url("edit_post"), data, content_type="application/json")
                self.assertEqual(response.status_code, 400)
                self.assertIn("errors", response.json())
        for body in ['{"title":', '[]', 'null']:
            self.assertEqual(self.client.patch(self.url("edit_post"), body, content_type="application/json").status_code, 400)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Mutirão")
        self.assertEqual(self.post.content, "Vamos ajudar!")

    def test_edit_permission_errors_are_explicit_for_every_method(self):
        self.client.force_login(self.other)
        for method in ("get", "put", "patch", "post"):
            response = getattr(self.client, method)(self.url("edit_post"), HTTP_ACCEPT="application/json")
            self.assertEqual(response.status_code, 403)
            self.assertIn("permissão", response.json()["error"])
        self.assertContains(self.client.get(self.url("edit_post")), "permissão", status_code=403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Vamos ajudar!")

    def test_edit_accepts_urlencoded_patch_and_existing_form_method_override(self):
        response = self.client.patch(self.url("edit_post"), "content=Texto+alterado", content_type="application/x-www-form-urlencoded")
        self.assertEqual(response.status_code, 200)
        response = self.client.post(self.url("edit_post"), {"_method": "PATCH", "title": "Via formulário"})
        self.assertEqual(response.status_code, 200)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Texto alterado")
        self.assertEqual(self.post.title, "Via formulário")

    def test_user_profile_shows_only_active_posts_in_reverse_chronological_order(self):
        from django.utils import timezone
        older = Post.objects.create(author=self.owner, title="Mais antigo", content="Primeiro")
        Post.objects.filter(pk=older.pk).update(created_at=self.post.created_at - timezone.timedelta(days=1))
        Post.objects.create(author=self.other, title="Não pertence", content="Fora")
        Post.objects.create(author=self.owner, title="Arquivo privado", content="Fora", archived_at=timezone.now())
        self.client.force_login(self.other)
        response = self.client.get(self.url("user_posts", self.owner.pk))
        self.assertEqual([p.pk for p in response.context["posts"]], [self.post.pk, older.pk])
        self.assertEqual(response.context["profile_user"], self.owner)
        self.assertContains(response, 'aria-label="Perfil do usuário"')
        self.assertContains(response, "Carregando publicações")
        self.assertNotContains(response, "Não pertence")
        self.assertNotContains(response, "Arquivo privado")
        Post.objects.filter(author=self.other).delete()
        self.assertContains(self.client.get(self.url("user_posts", self.other.pk)), "Nenhum post ainda")
        self.other.is_active = False
        self.other.save()
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.url("user_posts", self.other.pk)).status_code, 404)

    def test_archive_json_preserves_data_and_requires_author(self):
        from apps.social.models import Comment, PostLike
        comment = Comment.objects.create(post=self.post, author=self.other, content="Preservado")
        PostLike.objects.create(post=self.post, user=self.other)
        self.assertContains(self.client.get(reverse("social:feed")), 'data-archive-post')
        self.assertContains(self.client.get(reverse("social:feed")), 'id="social-confirm-dialog"')
        response = self.client.post(self.url("archive_post"), {"action": "archive"}, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["archived"])
        self.post.refresh_from_db()
        self.assertIsNotNone(self.post.archived_at)
        self.assertEqual(self.post.content, "Vamos ajudar!")
        self.assertTrue(Comment.objects.filter(pk=comment.pk).exists())
        self.assertEqual(self.post.likes.count(), 1)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(self.url("archive_post"), {"action": "archive"}, HTTP_ACCEPT="application/json").status_code, 403)
        self.assertEqual(self.client.get(self.url("add_comment")).status_code, 404)

    def test_comment_endpoint_is_post_scoped_chronological_and_paginated(self):
        from apps.social.models import Comment
        records = [Comment.objects.create(post=self.post, author=self.owner, content=f"Mensagem {i}") for i in range(22)]
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        Comment.objects.create(post=other_post, author=self.other, content="Comentário de fora")
        deleted = Comment.objects.create(post=self.post, author=self.other, content="Excluído")
        self.client.delete(self.url("delete_comment", deleted.pk), HTTP_ACCEPT="application/json")
        response = self.client.get(self.url("add_comment"), HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(data["count"], 22)
        self.assertEqual(data["num_pages"], 2)
        self.assertEqual([c["id"] for c in data["results"]], [c.pk for c in records[:20]])
        self.assertTrue(all(c["post_id"] == self.post.pk for c in data["results"]))
        self.assertNotIn("Comentário de fora", data["html"])
        response = self.client.get(self.url("add_comment"), {"page": 2}, HTTP_ACCEPT="application/json")
        self.assertEqual([c["id"] for c in response.json()["results"]], [c.pk for c in records[20:]])
        self.assertContains(self.client.get(self.url("post_detail")), 'data-toggle-comments')
        self.assertContains(self.client.get(self.url("post_detail")), 'data-comment-page="2"')

    def test_comment_pages_keep_ancestor_context_without_counting_it_twice(self):
        from apps.social.models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Comentário principal")
        for i in range(19):
            Comment.objects.create(post=self.post, author=self.other, content=f"Outra conversa {i}")
        reply = Comment.objects.create(post=self.post, author=self.other, parent=root, content="Resposta em outra página")
        response = self.client.get(self.url("add_comment"), {"page": 2}, HTTP_ACCEPT="application/json")
        data = response.json()
        self.assertEqual(data["count"], 21)
        self.assertEqual([c["id"] for c in data["results"]], [reply.pk])
        self.assertIn("Contexto da resposta", data["html"])
        self.assertIn("Comentário principal", data["html"])
        self.assertIn("margin-left: 16px", data["html"])

    def test_json_parent_id_replies_update_count_and_reject_invalid_parents(self):
        from apps.social.models import Comment
        root = Comment.objects.create(post=self.post, author=self.owner, content="Principal")
        self.client.force_login(self.other)
        response = self.client.post(self.url("add_comment"), {"content": "Resposta", "parent_id": root.pk}, content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["count"], 2)
        reply = Comment.objects.get(pk=response.json()["id"])
        self.assertEqual(reply.parent, root)
        self.assertEqual(reply.author, self.other)
        for content in ("", " ", "a" * 1001):
            response = self.client.post(self.url("add_comment"), {"content": content, "parent_id": root.pk}, content_type="application/json")
            self.assertEqual(response.status_code, 400)
            self.assertIn("content", response.json()["errors"])
        other_post = Post.objects.create(author=self.owner, title="Outro", content="Outro")
        foreign = Comment.objects.create(post=other_post, author=self.owner, content="Fora")
        self.assertEqual(self.client.post(self.url("add_comment"), {"content": "Falha", "parent_id": foreign.pk}, content_type="application/json").status_code, 404)
        self.assertEqual(self.post.comments.count(), 2)

    def test_delete_comment_allows_post_owner_and_comment_author_but_hides_button_for_others(self):
        from apps.social.models import Comment
        third = User.objects.create_user(email="third@example.com", username="third", name="Terceira")
        comment = Comment.objects.create(post=self.post, author=self.other, content="Remover")
        reply = Comment.objects.create(post=self.post, author=third, content="Preservar", parent=comment)
        self.client.force_login(third)
        response = self.client.get(self.url("post_detail"))
        self.assertNotContains(response, self.url("delete_comment", comment.pk))
        self.assertEqual(self.client.delete(self.url("delete_comment", comment.pk), HTTP_ACCEPT="application/json").status_code, 403)
        for user in (self.other, self.owner):
            self.client.force_login(user)
            self.assertContains(self.client.get(self.url("post_detail")), self.url("delete_comment", comment.pk))
        response = self.client.delete(self.url("delete_comment", comment.pk), HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["count"], 1)
        comment.refresh_from_db()
        self.assertEqual(comment.content, "")
        self.assertIsNotNone(comment.deleted_at)
        self.assertTrue(Comment.objects.filter(pk=reply.pk).exists())
        # A retry cannot decrement the total a second time.
        self.assertEqual(self.client.delete(self.url("delete_comment", comment.pk)).json()["count"], 1)
        self.client.force_login(third)
        self.assertEqual(self.client.delete(self.url("delete_comment", reply.pk)).json()["count"], 0)
        self.assertContains(self.client.get(self.url("post_detail")), "Ainda não há comentários")

    def test_likes_json_exposes_paginated_profile_summaries_only_for_selected_post(self):
        from apps.social.models import PostLike
        response = self.client.get(self.url("post_likes"), HTTP_ACCEPT="application/json")
        self.assertEqual(response.json()["results"], [])
        self.assertIn("ainda não recebeu curtidas", response.json()["html"])
        for i in range(22):
            user = User.objects.create_user(email=f"liker{i}@example.com", username=f"liker{i}", name=f"Pessoa {i}", photo_url=f"https://example.com/avatar{i}.png")
            PostLike.objects.create(post=self.post, user=user)
        self.client.force_login(self.other)
        response = self.client.get(self.url("post_likes"), HTTP_ACCEPT="text/html, application/json")
        data = response.json()
        self.assertEqual(data["count"], 22)
        self.assertEqual(len(data["results"]), 20)
        self.assertEqual(data["results"][0]["name"], "Pessoa 21")
        self.assertEqual(data["results"][0]["photo_url"], "https://example.com/avatar21.png")
        self.assertNotIn("email", data["results"][0])
        self.assertEqual(len(self.client.get(self.url("post_likes"), {"page": 2}, HTTP_ACCEPT="application/json").json()["results"]), 2)
        other_post = Post.objects.create(author=self.other, title="Outro", content="Outro")
        self.assertEqual(self.client.get(self.url("post_likes", other_post.pk), HTTP_ACCEPT="application/json").json()["count"], 0)

    def test_new_http_methods_require_authentication_and_csrf(self):
        from django.test import Client
        from apps.social.models import Comment
        comment = Comment.objects.create(post=self.post, author=self.owner, content="Mensagem")
        self.client.logout()
        for method, url in [("patch", self.url("edit_post")), ("put", self.url("edit_post")), ("delete", self.url("delete_comment", comment.pk))]:
            self.assertEqual(getattr(self.client, method)(url).status_code, 302)
        for url in (self.url("add_comment"), self.url("post_likes"), self.url("user_posts", self.owner.pk)):
            self.assertEqual(self.client.get(url).status_code, 302)
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        self.assertEqual(client.patch(self.url("edit_post"), {"title": "Falha"}, content_type="application/json").status_code, 403)
        self.assertEqual(client.delete(self.url("delete_comment", comment.pk)).status_code, 403)
        client.get(self.url("post_detail"))
        token = client.cookies["csrftoken"].value
        self.assertEqual(client.patch(self.url("edit_post"), {"title": "Com CSRF"}, content_type="application/json", HTTP_X_CSRFTOKEN=token).status_code, 200)
        self.assertEqual(client.delete(self.url("delete_comment", comment.pk), HTTP_X_CSRFTOKEN=token).status_code, 200)

    def test_feed_loads_shared_interactions_and_owner_actions_remain_private(self):
        response = self.client.get(reverse("social:feed"))
        self.assertContains(response, reverse("user:profile", args=[self.owner.pk]))
        self.assertContains(self.client.get(reverse("user:profile", args=[self.owner.pk])), self.url("user_posts", self.owner.pk))
        self.assertContains(response, 'src="/static/social/interactions.js"')
        self.assertContains(response, 'data-edit-post')
        self.assertContains(response, 'id="post-likes-dialog"')
        self.client.force_login(self.other)
        response = self.client.get(reverse("social:feed"))
        self.assertNotContains(response, 'data-edit-post')
        self.assertNotContains(response, 'data-archive-post')
        self.assertContains(response, 'data-post-likes')


from apps.core.tests import T0


@tag("functional")
class PostPersistenciaTests(ScenarioMixin, TestCase):
    """Data automática do modelo no banco real."""

    @case("TC-S1-US31102-CA32126")
    def test_data_automatica_post(self):
        post = Post.objects.create(author=self.clara, title="Título", content="Texto")
        post.refresh_from_db()
        self.assertEqual(post.created_at, T0)
        self.assertEqual(post.author, self.clara)
