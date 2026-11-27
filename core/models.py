import datetime
from zoneinfo import ZoneInfo

from django.conf import settings
from django.db import models
from django.utils import timezone

# Day schedule of ESIEM 2026 (esiem.es), used as the starting point for the new edition.
DEFAULT_PROGRAMME = """09:30 | Recepción de las empresas expositoras
10:15 | Apertura de la zona de stands
10:45 | Mesa redonda A
12:00 | Mesa redonda B
13:00 | Comida (tres turnos, hasta las 16:00)
15:00 | Continúan las visitas a stands y las presentaciones de empresa · Mesa redonda C
16:15 | Mesa redonda D
17:30 | Clausura de la jornada"""


def default_event_date():
    return datetime.datetime(2027, 3, 11, 10, 0, tzinfo=ZoneInfo(settings.TIME_ZONE))


def month_before(day):
    """Same day one month earlier (clamped to the end of the month: 31/03 → 28/02)."""
    first_of_month = day.replace(day=1)
    last_of_previous = first_of_month - datetime.timedelta(days=1)
    return last_of_previous.replace(day=min(day.day, last_of_previous.day))


def default_attendees_deadline():
    return month_before(timezone.localtime(default_event_date()).date())


def default_materials_deadline():
    return timezone.localtime(default_event_date()).date() - datetime.timedelta(days=15)


def current_edition():
    """Year of the current ESIEM edition: the year of EventSettings.event_date. Default for the
    `edition` field of every CRM record; changing the event date to another year starts a new
    edition (earlier records stay in the database but the site and the CRM stop showing them).
    Read-only on purpose: it also runs as a field default inside old migrations."""
    event_date = EventSettings.objects.filter(pk=1).values_list('event_date', flat=True).first()
    return timezone.localtime(event_date or default_event_date()).year


class EventSettings(models.Model):
    """Singleton with the current edition's configuration, editable from the Django admin."""

    event_date = models.DateTimeField(
        'fecha y hora del evento',
        default=default_event_date,
        help_text='Su año es la edición de ESIEM: al cambiarla a otro año empieza una edición nueva '
                  '(las empresas y registros de años anteriores se conservan, pero dejan de mostrarse) '
                  'y los objetivos se copian del año anterior con los mismos días de antelación.',
    )
    venue = models.CharField('lugar', max_length=200, default='ETSi, Universidad de Sevilla')
    invitation_key = models.CharField(
        'clave común de invitación',
        max_length=60,
        default='ESIEM-EXPOSITOR-2027',
        help_text='Clave que las empresas deben introducir para registrarse.',
    )
    director_letter = models.TextField('carta del director', blank=True)
    director_signature = models.CharField('firma de la carta', max_length=200, blank=True)
    programme = models.TextField(
        'programa de la jornada',
        default=DEFAULT_PROGRAMME,
        blank=True,
        help_text='Una actividad por línea con el formato «HH:MM | Actividad».',
    )
    participation_fee = models.CharField('coste de participación', max_length=120, default='1.500 € + IVA')
    # Shown to companies and organizers in the private area («Fechas límite», above the tabs).
    attendees_deadline = models.DateField(
        'fecha límite de personas asistentes', default=default_attendees_deadline,
        help_text='Hasta cuándo pueden las empresas registrar las personas que asistirán al evento. '
                  'Si se cambia la fecha del evento, se mueve con ella (salvo que la cambies a la vez).',
    )
    materials_deadline = models.DateField(
        'fecha límite de dossier y material del stand', default=default_materials_deadline,
        help_text='Hasta cuándo pueden las empresas subir el dossier, logotipo, anuncio y la platabanda. '
                  'Si se cambia la fecha del evento, se mueve con ella (salvo que la cambies a la vez).',
    )

    class Meta:
        verbose_name = 'configuración del evento'
        verbose_name_plural = 'configuración del evento'

    def __str__(self):
        return self.edition_name

    DEADLINE_FIELDS = ('attendees_deadline', 'materials_deadline')

    def save(self, *args, **kwargs):
        self.pk = 1
        # Moving the event date moves the deadlines by the same number of days, unless they were
        # edited in the same save (then the typed dates win).
        old = EventSettings.objects.filter(pk=1).values('event_date', *self.DEADLINE_FIELDS).first()
        if old and old['event_date'] != self.event_date:
            shift = self.event_day - timezone.localtime(old['event_date']).date()
            for name in self.DEADLINE_FIELDS:
                if getattr(self, name) == old[name]:
                    setattr(self, name, old[name] + shift)
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def event_day(self):
        """Local date of the event."""
        return timezone.localtime(self.event_date).date()

    @property
    def year(self):
        """The ESIEM edition, taken from the event date."""
        return self.event_day.year

    @property
    def edition_name(self):
        return f'ESIEM {self.year}'

    @property
    def edition_roman(self):
        """Ordinal of the edition in Roman numerals (ESIEM 2027 is the XXIV edition)."""
        number = self.year - 2003
        result = ''
        for value, letters in ((1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'),
                               (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
            while number >= value:
                result += letters
                number -= value
        return result

    @property
    def schedule(self):
        """(first, last) time of the programme, e.g. ('09:30', '17:30'); None without times."""
        times = [time for time, _ in self.programme_items if time]
        return (times[0], times[-1]) if times else None

    @property
    def programme_items(self):
        """[(time, activity)] parsed from the programme text."""
        items = []
        for line in self.programme.splitlines():
            if not line.strip():
                continue
            time, sep, activity = line.partition('|')
            items.append((time.strip(), activity.strip()) if sep else ('', line.strip()))
        return items


class ContactMessage(models.Model):
    """Message sent from the public «Contacto» page; the organization reads them in the Django admin."""

    class Kind(models.TextChoices):
        COMPANY = 'empresa', 'Empresa / Entidad'
        STUDENT = 'estudiante', 'Estudiante / Visitante'

    class Interest(models.TextChoices):
        STAND = 'stand', 'Stand corporativo en ESIEM'
        STAND_TABLE = 'stand_mesa', 'Stand + participación en mesa redonda temática'
        CHAIR = 'catedra', 'Información sobre Cátedra de Empresa / evento exclusivo en la ETSi'
        OTHER = 'otra', 'Otra consulta institucional'

    kind = models.CharField('motivo', max_length=12, choices=Kind.choices, default=Kind.COMPANY)
    name = models.CharField('nombre y apellidos', max_length=150)
    email = models.EmailField('correo electrónico')
    company = models.CharField('empresa / entidad', max_length=200, blank=True)
    phone = models.CharField('teléfono', max_length=40, blank=True)
    interest = models.CharField('modalidad de interés', max_length=12, choices=Interest.choices, blank=True)
    message = models.TextField('mensaje')
    created_at = models.DateTimeField('recibido', auto_now_add=True)
    handled = models.BooleanField('atendido', default=False)

    class Meta:
        verbose_name = 'mensaje de contacto'
        verbose_name_plural = 'mensajes de contacto'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} · {self.get_kind_display()}'
