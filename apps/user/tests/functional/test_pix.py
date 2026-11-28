from django.db import IntegrityError, transaction
from django.test import Client, TestCase, tag
from django.urls import reverse
from django.utils.html import json_script

from apps.core.tests import ScenarioMixin
from apps.organization.models import OrganizationPix


@tag("functional")
class OrganizationPixTests(ScenarioMixin, TestCase):
    key = "  +5583987654321  "
    beneficiary = "Associação Casa Amiga"

    def setUp(self):
        super().setUp()
        self.profile_url = reverse("user:profile", args=[self.casa.pk])
        self.manage_url = reverse("user:manage_pix", args=[self.casa.pk])
        self.remove_url = reverse("user:remove_pix", args=[self.casa.pk])
        self.donate_url = f"{self.profile_url}?doar=1"

    def save_pix(self, **changes):
        return self.client.post(
            self.manage_url, {"key": self.key, "beneficiary": self.beneficiary, **changes}
        )

    def test_dados_persistem_apos_sair_e_entrar_e_a_edicao_atualiza_o_mesmo_registro(self):
        self.client.force_login(self.casa)
        self.assertContains(self.client.get(reverse("social:feed")), f'href="{self.manage_url}"')
        self.assertContains(self.client.get(self.profile_url), f'href="{self.manage_url}"')
        self.assertRedirects(self.save_pix(), self.profile_url)
        donation = OrganizationPix.objects.get(organization=self.org)
        self.assertEqual((donation.key, donation.beneficiary), (self.key, self.beneficiary))

        self.client.post(reverse("user:logout"))
        self.assertTrue(self.client.login(email=self.casa.email, password=self.password))
        form = self.client.get(self.manage_url).context["form"]
        self.assertEqual(form["key"].value(), self.key)
        self.assertEqual(form["beneficiary"].value(), self.beneficiary)

        self.assertRedirects(self.save_pix(key="nova-chave@example.com"), self.profile_url)
        donation.refresh_from_db()
        self.assertEqual(donation.key, "nova-chave@example.com")
        self.assertEqual(OrganizationPix.objects.filter(organization=self.org).count(), 1)

    def test_uma_configuracao_por_ong_e_garantida_pelo_banco(self):
        OrganizationPix.objects.create(organization=self.org, key=self.key, beneficiary=self.beneficiary)
        with self.assertRaises(IntegrityError), transaction.atomic():
            OrganizationPix.objects.create(organization=self.org, key="outra", beneficiary=self.beneficiary)

    def test_salvar_exige_chave_e_beneficiario_preenchidos(self):
        self.client.force_login(self.casa)
        for field in ("key", "beneficiary"):
            with self.subTest(field=field):
                response = self.save_pix(**{field: "  "})
                self.assertTrue(response.context["form"].has_error(field))
                self.assertFalse(OrganizationPix.objects.filter(organization=self.org).exists())

    def test_doar_so_aparece_quando_os_dois_campos_estao_preenchidos(self):
        self.client.force_login(self.clara)
        self.assertNotContains(self.client.get(self.profile_url), 'href="?doar=1#dados-pix"')
        for key, beneficiary in ((self.key, ""), ("", self.beneficiary), (" ", self.beneficiary)):
            with self.subTest(key=key, beneficiary=beneficiary):
                OrganizationPix.objects.update_or_create(
                    organization=self.org, defaults={"key": key, "beneficiary": beneficiary}
                )
                response = self.client.get(self.donate_url)
                self.assertNotContains(response, 'href="?doar=1#dados-pix"')
                self.assertNotContains(response, 'id="dados-pix"')

    def test_doador_consulta_valores_atuais_e_instrucoes(self):
        self.client.force_login(self.casa)
        self.save_pix()
        self.client.force_login(self.clara)
        profile = self.client.get(self.profile_url)
        self.assertContains(profile, 'href="?doar=1#dados-pix"')
        self.assertNotContains(profile, f'href="{self.manage_url}"')
        self.assertNotContains(profile, 'id="dados-pix"')

        response = self.client.get(self.donate_url)
        self.assertContains(response, self.key)
        self.assertContains(response, self.beneficiary)
        self.assertContains(response, "Copiar chave")
        self.assertContains(response, json_script(self.key, "chave-pix"))
        self.assertContains(response, "Escolha o valor e faça a transferência Pix no aplicativo do seu banco.")
        self.assertContains(response, "Confira o beneficiário antes de confirmar.")
        self.assertContains(response, "O Voluntree não verifica automaticamente a titularidade da chave nem confirma o recebimento da doação.")

        self.client.force_login(self.casa)
        current_key = "Doacoes+Pix@EXAMPLE.com"
        current_beneficiary = "Novo beneficiário"
        self.assertRedirects(self.save_pix(key=current_key, beneficiary=current_beneficiary), self.profile_url)
        self.client.force_login(self.clara)
        response = self.client.get(self.donate_url)
        self.assertContains(response, json_script(current_key, "chave-pix"))
        self.assertContains(response, current_beneficiary)
        self.assertNotContains(response, json_script(self.key, "chave-pix"))
        self.assertNotContains(response, self.beneficiary)

    def test_remover_limpa_os_dados_e_oculta_doar_inclusive_pelo_link_antigo(self):
        self.client.force_login(self.casa)
        self.save_pix()
        self.assertContains(self.client.get(self.manage_url), f'action="{self.remove_url}"')
        self.assertEqual(self.client.get(self.remove_url).status_code, 405)
        self.assertTrue(OrganizationPix.objects.filter(organization=self.org).exists())
        self.assertRedirects(self.client.post(self.remove_url), self.profile_url)
        self.assertFalse(OrganizationPix.objects.filter(organization=self.org).exists())

        self.client.force_login(self.clara)
        response = self.client.get(self.donate_url)
        self.assertNotContains(response, 'href="?doar=1#dados-pix"')
        self.assertNotContains(response, 'id="dados-pix"')
        self.assertNotContains(response, self.key)

    def test_requisicoes_diretas_de_outra_ong_nao_cadastram_editam_ou_removem(self):
        self.client.force_login(self.vizinha)
        self.assertEqual(self.client.get(self.manage_url).status_code, 403)
        self.assertEqual(self.save_pix().status_code, 403)
        self.assertFalse(OrganizationPix.objects.filter(organization=self.org).exists())

        donation = OrganizationPix.objects.create(
            organization=self.org, key=self.key, beneficiary=self.beneficiary
        )
        self.assertEqual(self.save_pix(key="outra-chave@example.com").status_code, 403)
        self.assertEqual(self.client.post(self.remove_url).status_code, 403)
        donation.refresh_from_db()
        self.assertEqual((donation.key, donation.beneficiary), (self.key, self.beneficiary))

    def test_gestao_exige_conta_da_ong_e_token_csrf_para_alterar(self):
        self.assertEqual(self.client.get(self.donate_url).status_code, 302)
        self.assertEqual(self.save_pix().status_code, 302)
        self.assertEqual(self.client.post(self.remove_url).status_code, 302)

        self.client.force_login(self.clara)
        volunteer_url = reverse("user:manage_pix", args=[self.clara.pk])
        self.assertEqual(self.client.get(volunteer_url).status_code, 403)
        self.assertEqual(self.client.post(volunteer_url, {"key": self.key}).status_code, 403)
        volunteer_remove_url = reverse("user:remove_pix", args=[self.clara.pk])
        self.assertEqual(self.client.post(volunteer_remove_url).status_code, 403)

        client = Client(enforce_csrf_checks=True)
        client.force_login(self.casa)
        self.assertEqual(client.post(self.manage_url, {"key": self.key, "beneficiary": self.beneficiary}).status_code, 403)
        self.assertEqual(client.post(self.remove_url).status_code, 403)
