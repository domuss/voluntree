from datetime import timedelta

from django.db import IntegrityError, transaction
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from apps.core.tests import WithoutExampleDataMixin
from apps.organization.models import Event
from apps.user.models import User
from apps.volunteer.models import EventInterest, Subscription, Volunteer


class EventInterestTests(WithoutExampleDataMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='interesse', email='interesse@example.com', password='Senha-teste-2026', name='Mariana')
        cls.volunteer = Volunteer.objects.create(user=cls.user, cpf='529.982.247-25')
        cls.other = User.objects.create_user(username='outra', email='outra@example.com', name='Outra')
        cls.other_volunteer = Volunteer.objects.create(user=cls.other, cpf='111.444.777-35')
        cls.non_volunteer = User.objects.create_user(username='semperfil',email='semperfil@example.com',name='Sem perfil')
        cls.event = Event.objects.create(title='Encontro de voluntários', event_date=timezone.now()+timedelta(days=3), duration=2, spots=10, local='Praça', description='Evento de teste')

    def setUp(self):
        self.client.force_login(self.user)
        self.url = reverse('volunteer:set_interest',args=[self.event.slug])
        self.list_url = reverse('volunteer:my_interests')
        self.details = reverse('event:event_details',args=[self.event.slug])

    def test_mark_remove_update_details_and_personal_list(self):
        self.assertContains(self.client.get(self.details),'Tenho interesse')
        self.assertRedirects(self.client.post(self.url, {'action':'mark'}),self.details)
        self.assertContains(self.client.get(self.details),'Interesse marcado')
        self.assertContains(self.client.get(self.details),'aria-pressed="true"')
        self.assertContains(self.client.get(self.list_url),self.event.title)
        self.assertContains(self.client.get(self.list_url),self.details)
        self.assertRedirects(self.client.post(self.url, {'action':'remove','source':'interests'}),self.list_url)
        self.assertContains(self.client.get(self.list_url),'Nenhum evento de interesse ainda')
        self.assertContains(self.client.get(self.details),'Tenho interesse')

    def test_session_changes_keep_interests_saved(self):
        self.client.post(self.url, {'action':'mark'})
        self.client.logout()
        self.assertTrue(self.client.login(username=self.user.email,password='Senha-teste-2026'))
        self.assertContains(self.client.get(self.list_url),self.event.title)

    def test_duplicate_requests_and_database_constraint(self):
        for _ in range(2):
            self.assertEqual(self.client.post(self.url,{'action':'mark'},HTTP_ACCEPT='application/json').json(),{'interested':True})
        self.assertEqual(EventInterest.objects.count(),1)
        with self.assertRaises(IntegrityError), transaction.atomic():
            EventInterest.objects.create(volunteer=self.volunteer,event=self.event)
        for _ in range(2):
            self.assertEqual(self.client.post(self.url,{'action':'remove'},HTTP_ACCEPT='application/json').json(),{'interested':False})
        self.assertFalse(EventInterest.objects.exists())

    def test_actor_always_comes_from_session_and_list_is_private(self):
        EventInterest.objects.create(volunteer=self.other_volunteer,event=self.event)
        self.assertNotContains(self.client.get(self.list_url),self.event.title)
        self.client.post(self.url, {'action':'mark','volunteer':self.other_volunteer.pk})
        self.assertTrue(EventInterest.objects.filter(volunteer=self.volunteer).exists())
        self.client.post(self.url, {'action':'remove','volunteer':self.other_volunteer.pk})
        self.assertTrue(EventInterest.objects.filter(volunteer=self.other_volunteer).exists())

    def test_anonymous_and_non_volunteer_cannot_use_interests(self):
        self.client.logout()
        self.assertEqual(self.client.post(self.url,{'action':'mark'}).status_code,302)
        self.assertEqual(self.client.get(self.list_url).status_code,302)
        self.client.force_login(self.non_volunteer)
        self.assertEqual(self.client.post(self.url,{'action':'mark'}).status_code,403)
        self.assertEqual(self.client.get(self.list_url).status_code,403)
        self.assertNotContains(self.client.get(self.details),'Tenho interesse')
        self.assertFalse(EventInterest.objects.exists())

    def test_interest_and_subscription_remain_independent(self):
        self.client.post(self.url,{'action':'mark'})
        self.assertFalse(Subscription.objects.exists())
        self.assertEqual(self.event.remaining_spots,10)
        self.client.post(reverse('volunteer:subscribe',args=[self.event.slug]))
        self.assertTrue(Subscription.objects.filter(volunteer=self.volunteer,event=self.event).exists())
        self.client.post(self.url,{'action':'remove'})
        self.assertEqual(self.event.remaining_spots,9)
        self.assertEqual(Subscription.objects.count(),1)
        self.client.post(self.url,{'action':'mark'})
        self.client.post(reverse('volunteer:unsubscribe',args=[self.event.slug]))
        self.assertTrue(EventInterest.objects.filter(volunteer=self.volunteer,event=self.event).exists())
        self.assertEqual(self.event.remaining_spots,10)

    def test_no_spots_does_not_prevent_interest(self):
        self.event.spots=0
        self.event.save()
        self.client.post(self.url,{'action':'mark'})
        self.assertEqual(EventInterest.objects.count(),1)
        self.assertFalse(Subscription.objects.exists())

    def test_only_post_valid_actions_and_csrf(self):
        self.assertEqual(self.client.get(self.url).status_code,405)
        for action in ['', 'invalid']:
            self.assertEqual(self.client.post(self.url,{'action':action}).status_code,400)
        self.assertEqual(self.client.post(reverse('volunteer:set_interest',args=['missing']),{'action':'mark'}).status_code,404)
        client=Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        self.assertEqual(client.post(self.url,{'action':'mark'}).status_code,403)
        self.assertFalse(EventInterest.objects.exists())

    def test_list_is_paginated_and_menu_is_available(self):
        for i in range(11):
            event=Event.objects.create(title=f'Evento {i}',event_date=timezone.now(),duration=1,spots=0,local='Praça',description='Teste')
            EventInterest.objects.create(volunteer=self.volunteer,event=event)
        response=self.client.get(self.list_url)
        self.assertEqual(len(response.context['interests']),10)
        self.assertContains(response,'title="Meus interesses"')
        self.assertEqual(len(self.client.get(self.list_url,{'page':2}).context['interests']),1)
