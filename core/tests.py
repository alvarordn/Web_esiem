from django.test import TestCase
from django.urls import reverse

from crm.models import Company

from .models import ContactMessage


class PublicPagesTests(TestCase):
    def test_public_pages_render(self):
        for name in ('core:home', 'core:event', 'core:letter', 'core:directory', 'core:round_tables', 'core:exhibitors',
                     'core:etsi', 'core:chairs', 'core:past_editions', 'core:organizers', 'core:contact',
                     'accounts:register', 'accounts:login'):
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        self.assertEqual(self.client.get('/siguenos/').status_code, 404)

    def test_header_sections_and_tabs(self):
        response = self.client.get(reverse('core:letter'))
        for label in ('La Escuela (ETSi)', 'Ediciones Anteriores', 'Organizadores', 'Contacto'):
            self.assertContains(response, label)
        # Sub-tabs of the edition section, with the current page marked.
        self.assertContains(response, 'Mesas redondas')
        self.assertContains(response, f'href="{reverse("core:exhibitors")}" class="subnav-item"')
        self.assertContains(response, f'href="{reverse("accounts:login")}" class="hidden sm:inline-flex')
        self.assertContains(response, f'href="{reverse("core:letter")}" class="subnav-item active"')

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
            'interest': 'stand', 'message': 'Queremos un stand.', 'accept_privacy': 'on',
        })
        self.assertRedirects(response, f'{self.url}?enviado=1#formulario', fetch_redirect_response=False)
        message = ContactMessage.objects.get()
        self.assertEqual((message.company, message.interest), ('Empresa SA', 'stand'))
        self.assertContains(self.client.get(f'{self.url}?enviado=1'), '¡Mensaje enviado correctamente!')

    def test_company_name_required_for_companies_only(self):
        data = {'kind': 'empresa', 'name': 'Laura', 'email': 'laura@empresa.test', 'message': 'Hola', 'accept_privacy': 'on'}
        self.assertContains(self.client.post(self.url, data), 'Indica el nombre de la empresa o entidad.')
        self.assertFalse(ContactMessage.objects.exists())

        data.update(kind='estudiante', company='Se ignora', interest='stand')
        self.client.post(self.url, data)
        message = ContactMessage.objects.get()
        self.assertEqual((message.kind, message.company, message.interest), ('estudiante', '', ''))

    def test_privacy_must_be_accepted(self):
        data = {'kind': 'estudiante', 'name': 'Laura', 'email': 'laura@empresa.test', 'message': 'Hola'}
        self.assertEqual(self.client.post(self.url, data).status_code, 200)
        self.assertFalse(ContactMessage.objects.exists())

    def test_reason_preselected_from_query_string(self):
        self.assertEqual(self.client.get(f'{self.url}?tipo=estudiante').context['form']['kind'].value(), 'estudiante')
        self.assertEqual(self.client.get(f'{self.url}?tipo=otro').context['form']['kind'].value(), 'empresa')
