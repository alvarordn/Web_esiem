import os

from django.conf import settings as django_settings
from django.contrib.staticfiles import finders
from django.urls import reverse

from .content import ADDRESS_LINES, CHAIRS, CONTACT_EMAILS, GENERAL_EMAIL, ORGANIZERS, SOCIAL_LINKS
from .models import EventSettings


def event(request):
    settings = EventSettings.load()
    static_export = getattr(django_settings, 'STATIC_EXPORT', False)  # set by manage.py export_static
    # Header menu (structure of the client's mockup): one entry per section. `tabs` are the sub-tabs under the
    # page banner; `extra` pages also belong to the section (menu entry highlighted) but have no tab.
    groups = [
        ('inicio', 'Inicio', [('core:home', 'Inicio')], []),
        ('edicion', settings.edition_name, [
            ('core:event', 'Información'),
            ('core:letter', 'Carta del Director'),
            ('core:directory', 'Empresas confirmadas'),
            ('core:round_tables', 'Mesas redondas'),
        ], ['accounts:register']),
        ('escuela', 'La Escuela', [
            ('core:etsi', 'Sobre la ETSi'),
            ('core:studies', 'Oferta Académica'),
            ('core:chairs', f'Cátedras de Empresa ({len(CHAIRS)})'),
        ], []),
        ('anteriores', 'Ediciones Anteriores', [('core:past_editions', 'Ediciones Anteriores')], []),
        ('organizadores', 'Organizadores', [('core:organizers', 'Organizadores')], []),
    ]
    nav_groups = []
    for key, label, tabs, extra in groups:
        children = [{'url': reverse(name), 'label': text} for name, text in tabs]
        for child in children:
            child['active'] = request.path == child['url']
        extra_urls = [reverse(name) for name in extra if not (static_export and name.startswith('accounts:'))]
        nav_groups.append({
            'key': key, 'label': label, 'url': children[0]['url'], 'children': children,
            'active': any(child['active'] for child in children) or request.path in extra_urls,
        })
    return {
        'event': settings, 'static_export': static_export,
        'nav_groups': nav_groups, 'nav_group': next((g for g in nav_groups if g['active']), None),
        'social_links': SOCIAL_LINKS, 'contact_emails': CONTACT_EMAILS, 'general_email': GENERAL_EMAIL,
        'footer_organizers': ORGANIZERS, 'address_lines': ADDRESS_LINES,
        # «Información para expositores» isn't in the menu: it hangs from «Contacto» (companies wanting to take part).
        'contact_active': request.path in (reverse('core:contact'), reverse('core:exhibitors')),
        # Cache-busting for the stylesheet: browsers would otherwise keep an outdated esiem.css.
        'css_version': _static_version('css/esiem.css'),
    }


def _static_version(path):
    """Modification time of a static file, used as a ?v= query string."""
    found = finders.find(path)
    return int(os.path.getmtime(found)) if found else ''
