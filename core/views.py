import datetime
import logging
from urllib.parse import quote, urlencode
from zoneinfo import ZoneInfo

from django.conf import settings
from django.core.mail import EmailMessage
from django.contrib.staticfiles import finders
from django.http import Http404
from django.shortcuts import redirect, render
from django.templatetags.static import static
from django.urls import reverse

from crm.models import Company, Sector, Specialty

from . import content
from .forms import ContactForm, StudentVolunteerForm
from .models import ContactMessage, EventSettings

logger = logging.getLogger(__name__)

IMAGE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg')


def _public_companies():
    companies = Company.objects.current().filter(status=Company.Status.CONFIRMED).select_related('documentation')
    result = []
    for company in companies:
        doc = getattr(company, 'documentation', None)
        advert = doc.advert if doc and doc.advert else None
        result.append({
            'name': company.name,
            'sector': company.sector,
            'sectorLabel': company.sector_label,
            'specialties': company.specialties or [],
            'specialtyLabels': company.specialty_labels,
            'summary': company.summary,
            'website': company.website,
            'logo': doc.logo.url if doc and doc.logo else '',
            # The advert is catalogue material: shown as «Convocatoria destacada» in the company card.
            'advert': advert.url if advert else '',
            'advertIsImage': bool(advert) and advert.name.lower().endswith(IMAGE_EXTENSIONS),
        })
    return result


def _gallery(photos=content.GALLERY):
    return [{'src': path, 'title': title} for path, title in photos]


def _programme(event):
    """Programme lines for the «Información» timeline (look of the structure mockup). A line may add a description
    after a second «|»; round tables without one say they're still to be confirmed. `kind` colours the dot."""
    items = []
    lines = [line for line in event.programme.splitlines() if line.strip()]
    for index, line in enumerate(lines):
        parts = [part.strip() for part in line.split('|')]
        time, title, text = (parts + ['', ''])[:3] if len(parts) > 1 else ('', parts[0], '')
        lower = title.lower()
        if 'mesa redonda' in lower:
            kind = 'table'
        elif any(word in lower for word in ('comida', 'almuerzo', 'pausa', 'café')):
            kind = 'break'
        else:
            kind = 'main'
        pending = kind == 'table' and not text
        items.append({'time': time, 'title': title, 'kind': kind, 'pending': pending,
                      'text': 'Temáticas y empresas participantes por confirmar.' if pending else text})
    return items


def _calendar_links(event):
    """Google Calendar URL and .ics data URI for the event day (programme times, 09:30–18:00 without them)."""
    if not event.event_date:
        return None
    tz = ZoneInfo(settings.TIME_ZONE)
    first, last = event.schedule or ('09:30', '18:00')

    def utc(hhmm):
        hour, minute = (int(part) for part in hhmm.split(':'))
        local = datetime.datetime.combine(event.event_day, datetime.time(hour, minute), tz)
        return local.astimezone(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')

    start, end = utc(first), utc(last)
    title = f'{event.edition_name} · Encuentro Sobre Ingeniería y Empleo'
    details = 'Encuentro Sobre Ingeniería y Empleo en la ETSi (Universidad de Sevilla).'
    location = 'Escuela Técnica Superior de Ingeniería, ' + ', '.join(content.ADDRESS_LINES)
    google = 'https://calendar.google.com/calendar/render?' + urlencode({
        'action': 'TEMPLATE', 'text': title, 'dates': f'{start}/{end}', 'details': details, 'location': location,
    })
    ics = '\r\n'.join([
        'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//ESIEM//ES', 'BEGIN:VEVENT',
        f'UID:esiem-{event.year}@esiem', f'DTSTAMP:{start}', f'DTSTART:{start}', f'DTEND:{end}',
        f'SUMMARY:{title}', f'DESCRIPTION:{details}', 'LOCATION:' + location.replace(',', '\\,'),
        'END:VEVENT', 'END:VCALENDAR',
    ])
    return {'google': google, 'ics': 'data:text/calendar;charset=utf-8,' + quote(ics),
            'ics_name': f'esiem-{event.year}.ics'}


def home(request):
    return render(request, 'core/home.html', {
        'calendar': _calendar_links(EventSettings.load()),
        'home_figures': content.HOME_FIGURES,
        'organizers': content.ORGANIZERS,
        'carousel': content.HOME_CAROUSEL,
        'carousel_urls': [{'src': static(path), 'alt': alt} for path, alt in content.HOME_CAROUSEL],
    })


def event_info(request):
    return render(request, 'core/event.html', {
        'gallery': _gallery(),
        'programme': _programme(EventSettings.load()),
        'documents': content.EVENT_DOCUMENTS,
        'organizers': content.ORGANIZERS,
        'map_url': content.MAP_EMBED_URL,
        'transport': content.TRANSPORT,
    })


def letter(request):
    return render(request, 'core/letter.html')


def directory(request):
    return render(request, 'core/directory.html', {
        'companies': _public_companies(),
        'sectors': Sector.choices,
        'specialties': Specialty.choices,
    })


def round_tables(request):
    event = EventSettings.load()
    times = [time for time, activity in event.programme_items if time and 'mesa redonda' in activity.lower()]
    return render(request, 'core/round_tables.html', {
        'table_times': times, 'gallery': _gallery(content.ROUND_TABLE_GALLERY),
    })


def exhibitors(request):
    """Exhibitor information, copied from the old esiem.es/infoexp.php."""
    return render(request, 'core/exhibitors.html', {
        'sections': [('stand', 'Stand'), ('presentacion', 'Presentación'), ('catering', 'Catering'),
                     ('coste', 'Coste'), ('contacto', 'Contacto')],
        'furniture': [('1', 'Repisa de melamina horizontal de 1 × 0,30 m'), ('1', 'Taburete'), ('2', 'Sillas'),
                      ('1', 'Mostrador vitrina de 1 m de ancho con puertas y cerradura')],
        # Photos cropped from ESIEM 2025/2026 pictures in recursos_graficos.
        'gallery': [('img/expositores/stand-hall.jpg', 'Stands en el hall de la Escuela'),
                    ('img/expositores/stand-medidas.svg', 'Medidas del stand'),
                    ('img/expositores/mostrador-vitrina.jpg', 'Mostrador vitrina'),
                    ('img/expositores/repisa-taburete.jpg', 'Repisa y taburete')],
    })


def etsi(request):
    return render(request, 'core/etsi.html', {
        'figures': content.ETSI_FIGURES, 'map_url': content.MAP_EMBED_URL, 'transport': content.TRANSPORT,
    })


def studies(request):
    """«Oferta académica» of the ETSi (its own tab under «La Escuela»)."""
    return render(request, 'core/studies.html', {
        'pars': content.ETSI_PARS,
        'pars_url': content.ETSI_PARS_URL,
        'studies_url': content.ETSI_STUDIES_URL,
        'degrees': content.ETSI_DEGREES,
        # Másteres outside the PARS (the habilitating ones are listed with their programme).
        'masters': [m for m in content.ETSI_MASTERS if m[0] not in {p['master'][0] for p in content.ETSI_PARS}],
        'double_masters': content.ETSI_DOUBLE_MASTERS,
        'doctorates': content.ETSI_DOCTORATES,
    })


def chairs(request):
    return render(request, 'core/chairs.html', {'chairs': content.CHAIRS, 'chairs_url': content.CHAIRS_URL})


def past_editions(request):
    return render(request, 'core/past_editions.html', {
        'figures': content.PAST_FIGURES,
        'editions': content.PAST_EDITIONS,
        'gallery': _gallery(),
        'past_companies': sorted(content.PAST_COMPANIES, key=lambda company: company[0].casefold()),
        # Canal Sur report (compressed copy of recursos_graficos/vid); the block is hidden until the file exists.
        'tv_video': finders.find('video/canalsur.mp4') is not None,
    })


def organizers(request):
    return render(request, 'core/organizers.html', {'organizers': content.ORGANIZERS})


def _notify_contact_message(message):
    """Email the general mailbox about a new «Contacto» message, from the notifications account
    (settings.MAILERS['notifications']). «Responder» answers the sender. The message is already
    stored, so a mail failure is only logged."""
    lines = [
        f'Motivo: {message.get_kind_display()}',
        f'Nombre: {message.name}',
        f'Email: {message.email}',
    ]
    if message.company:
        lines.append(f'Empresa / entidad: {message.company}')
    if message.phone:
        lines.append(f'Teléfono: {message.phone}')
    body = '\n'.join(lines) + f'\n\nMensaje:\n{message.message}\n'
    subject = f'[Web ESIEM] Nuevo mensaje de contacto: {message.name}'
    if message.company:
        subject += f' ({message.company})'
    try:
        EmailMessage(subject=subject, body=body, from_email=settings.NOTIFY_FROM_EMAIL,
                     to=[content.GENERAL_EMAIL], reply_to=[message.email]).send(using='notifications')
    except Exception:
        logger.exception('No se pudo enviar el aviso del mensaje de contacto %s', message.pk)


def contact(request):
    """«Contacto»: the message is stored as a ContactMessage (Django admin). ?tipo=empresa|estudiante preselects
    the reason; after sending, the page shows the confirmation (?enviado=1)."""
    if request.method == 'POST' and not getattr(settings, 'STATIC_EXPORT', False):
        form = ContactForm(request.POST)
        if form.is_valid():
            _notify_contact_message(form.save())
            return redirect(f"{reverse('core:contact')}?enviado=1#formulario")
    else:
        kind = request.GET.get('tipo')
        form = ContactForm(initial={'kind': kind if kind in ContactMessage.Kind.values else ContactMessage.Kind.COMPANY})
    return render(request, 'core/contact.html', {
        'form': form,
        'sent': request.GET.get('enviado') == '1',
        'people': content.CONTACT_PEOPLE,
    })


def volunteers(request):
    """«Alumnos colaboradores»: sign-up form stored as a StudentVolunteer (Django admin). Not in the header menu;
    reached from the home student card and «Contacto». After sending, ?enviado=1 shows the confirmation."""
    if request.method == 'POST' and not getattr(settings, 'STATIC_EXPORT', False):
        form = StudentVolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(f"{reverse('core:volunteers')}?enviado=1#formulario")
    else:
        form = StudentVolunteerForm()
    return render(request, 'core/volunteers.html', {'form': form, 'sent': request.GET.get('enviado') == '1'})


LEGAL_PAGES = {
    'aviso-legal': ('Aviso legal', 'core/legal/aviso_legal.html'),
    'privacidad': ('Política de privacidad', 'core/legal/privacidad.html'),
    'cookies': ('Política de cookies', 'core/legal/cookies.html'),
}


def legal(request, page):
    if page not in LEGAL_PAGES:
        raise Http404
    title, template = LEGAL_PAGES[page]
    return render(request, template, {'title': title})
