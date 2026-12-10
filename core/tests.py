from unittest import mock

from django.core import mail
from django.test import TestCase
from django.urls import reverse

from crm.models import Company

from .models import ContactMessage, StudentVolunteer


class PublicPagesTests(TestCase):
    def test_public_pages_render(self):
        for name in ('core:home', 'core:event', 'core:letter', 'core:directory', 'core:round_tables', 'core:exhibitors',
                     'core:etsi', 'core:studies', 'core:chairs', 'core:past_editions', 'core:organizers', 'core:contact', 'core:volunteers',
                     'accounts:register', 'accounts:login'):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        self.assertEqual(self.client.get('/siguenos/').status_code, 404)

    def test_header_sections_and_tabs(self):
        response = self.client.get(reverse('core:letter'))
        for label in ('>La Escuela<', 'Ediciones Anteriores', 'Organizadores', 'Contacto'):
            self.assertContains(response, label)
        self.assertNotContains(response, 'La Escuela (ETSi)')
        # Sub-tabs of the edition section, with the current page marked; exhibitors info hangs from «Contacto».
        self.assertContains(response, 'Mesas redondas')
        self.assertNotContains(response, f'href="{reverse("core:exhibitors")}" class="subnav-item"')
        self.assertContains(response, f'href="{reverse("accounts:login")}" aria-label="Área privada"')
        self.assertContains(response, f'href="{reverse("core:letter")}" class="subnav-item active"')
        response = self.client.get(reverse('core:studies'))
        for label in ('Sobre la ETSi', 'Oferta Académica', 'Cátedras de Empresa'):
            self.assertContains(response, label)
        self.assertContains(response, 'Escuela Técnica Superior de Ingeniería de Sevilla</h1>')

    def test_event_page_notice_and_programme_descriptions(self):
        from .models import EventSettings
        event = EventSettings.load()
        event.programme = '09:30 | Apertura | Recepción de empresas\n10:45 | Mesa redonda A'
        event.save()
        response = self.client.get(reverse('core:event'))
        self.assertContains(response, 'quedará suspendida la docencia ordinaria para los cursos de 3º y 4º de Grado y para los estudiantes de Máster')
        self.assertContains(response, 'Recepción de empresas')
        self.assertContains(response, 'Temáticas y empresas participantes por confirmar.')
        self.assertEqual(event.programme_items, [('09:30', 'Apertura'), ('10:45', 'Mesa redonda A')])

    def test_event_page_shows_programme(self):
        response = self.client.get(reverse('core:event'))
        self.assertContains(response, 'Mesa redonda A')
        self.assertContains(response, '17:30')
        for page in ('aviso-legal', 'privacidad', 'cookies'):
            self.assertEqual(self.client.get(reverse('core:legal', args=[page])).status_code, 200)
        self.assertEqual(self.client.get('/legal/otra/').status_code, 404)

    def test_directory_lists_only_confirmed_companies(self):
        Company.objects.create(name='Confirmada SA', status=Company.Status.CONFIRMED)
        Company.objects.create(name='Interesada SA', status=Company.Status.INTERESTED)
        response = self.client.get(reverse('core:directory'))
        self.assertContains(response, 'Confirmada SA')
        self.assertNotContains(response, 'Interesada SA')

    def test_panel_requires_login(self):
        response = self.client.get(reverse('crm:panel'))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={reverse('crm:panel')}")


class ContactFormTests(TestCase):
    url = reverse('core:contact')

    def test_company_message_is_stored(self):
        response = self.client.post(self.url, {
            'kind': 'empresa', 'name': 'Laura Martínez', 'email': 'laura@empresa.test', 'company': 'Empresa SA',
            'message': 'Queremos un stand.', 'accept_privacy': 'on',
        })
        self.assertRedirects(response, f'{self.url}?enviado=1#formulario', fetch_redirect_response=False)
        message = ContactMessage.objects.get()
        self.assertEqual((message.company, message.kind), ('Empresa SA', 'empresa'))
        self.assertContains(self.client.get(f'{self.url}?enviado=1'), '¡Mensaje enviado correctamente!')
        # The general mailbox gets a notice; «Responder» answers the sender.
        self.assertEqual(len(mail.outbox), 1)
        notice = mail.outbox[0]
        self.assertEqual(notice.to, ['esiem-etsi@us.es'])
        self.assertEqual(notice.reply_to, ['laura@empresa.test'])
        self.assertIn('Empresa SA', notice.subject)
        self.assertIn('Queremos un stand.', notice.body)

    def test_mail_failure_keeps_the_message(self):
        with mock.patch('core.views.EmailMessage.send', side_effect=OSError('SMTP caído')), self.assertLogs('core.views', 'ERROR'):
            response = self.client.post(self.url, {
                'kind': 'estudiante', 'name': 'Pablo', 'email': 'pablo@alum.test', 'message': 'Hola', 'accept_privacy': 'on'})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(ContactMessage.objects.exists())

    def test_company_name_required_for_companies_only(self):
        data = {'kind': 'empresa', 'name': 'Laura', 'email': 'laura@empresa.test', 'message': 'Hola', 'accept_privacy': 'on'}
        self.assertContains(self.client.post(self.url, data), 'Indica el nombre de la empresa o entidad.')
        self.assertFalse(ContactMessage.objects.exists())

        data.update(kind='estudiante', company='Se ignora', phone='600000000')
        self.client.post(self.url, data)
        message = ContactMessage.objects.get()
        self.assertEqual((message.kind, message.company, message.phone), ('estudiante', '', ''))

    def test_privacy_must_be_accepted(self):
        data = {'kind': 'estudiante', 'name': 'Laura', 'email': 'laura@empresa.test', 'message': 'Hola'}
        self.assertEqual(self.client.post(self.url, data).status_code, 200)
        self.assertFalse(ContactMessage.objects.exists())

    def test_reason_preselected_from_query_string(self):
        self.assertEqual(self.client.get(f'{self.url}?tipo=estudiante').context['form']['kind'].value(), 'estudiante')
        self.assertEqual(self.client.get(f'{self.url}?tipo=otro').context['form']['kind'].value(), 'empresa')


class StudentVolunteerFormTests(TestCase):
    url = reverse('core:volunteers')
    data = {'name': 'Laura Martínez', 'email': 'Laura@alum.us.es', 'phone': '600000000', 'degree': 'GITI',
            'course': '3', 'availability': 'manana', 'accept_privacy': 'on'}

    def test_signup_is_stored_once_per_email(self):
        response = self.client.post(self.url, self.data)
        self.assertRedirects(response, f'{self.url}?enviado=1#formulario', fetch_redirect_response=False)
        volunteer = StudentVolunteer.objects.get()
        self.assertEqual((volunteer.email, volunteer.course), ('laura@alum.us.es', '3'))
        self.assertContains(self.client.get(f'{self.url}?enviado=1'), '¡Inscripción recibida!')

        self.assertContains(self.client.post(self.url, self.data), 'Ya hay una inscripción con este correo')
        self.assertEqual(StudentVolunteer.objects.count(), 1)

    def test_privacy_must_be_accepted(self):
        data = {k: v for k, v in self.data.items() if k != 'accept_privacy'}
        self.assertEqual(self.client.post(self.url, data).status_code, 200)
        self.assertFalse(StudentVolunteer.objects.exists())

    def test_linked_from_home_and_contact_not_from_menu(self):
        home = self.client.get(reverse('core:home')).content.decode()
        self.assertIn(f'href="{self.url}"', home)
        self.assertContains(self.client.get(reverse('core:contact')), f'href="{self.url}"')
        self.assertEqual(home.count(f'href="{self.url}"'), 1)
