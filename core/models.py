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


def default_general_deadline():
    return month_before(month_before(timezone.localtime(default_event_date()).date()))


def default_attendees_deadline():
    return month_before(timezone.localtime(default_event_date()).date())


def default_diffusion_deadline():
    return month_before(timezone.localtime(default_event_date()).date())


def default_stand_deadline():
    return timezone.localtime(default_event_date()).date() - datetime.timedelta(days=15)


def default_dossier_deadline():
    return timezone.localtime(default_event_date()).date() - datetime.timedelta(days=15)


# Kept for migration 0008 (the field is now `dossier_deadline`).
default_materials_deadline = default_dossier_deadline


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
        help_text='Una actividad por línea con el formato «HH:MM | Actividad», opcionalmente «| Descripción».',
    )
    participation_fee = models.CharField('coste de participación', max_length=120, default='1.500 € + IVA')
    # One per section of the private area, shown in its status bar (Resumen, Stand, Difusión, Dossier,
    # Personas). If the event date changes they move with it (unless edited in the same save).
    general_deadline = models.DateField(
        'fecha límite de datos generales', default=default_general_deadline,
        help_text='Hasta cuándo deben las empresas completar y confirmar sus datos generales.')
    stand_deadline = models.DateField(
        'fecha límite del stand', default=default_stand_deadline,
        help_text='Hasta cuándo pueden las empresas subir la platabanda del stand.')
    diffusion_deadline = models.DateField(
        'fecha límite de difusión', default=default_diffusion_deadline,
        help_text='Hasta cuándo deben las empresas firmar la autorización de difusión e indicar su web y redes.')
    dossier_deadline = models.DateField(
        'fecha límite del dossier', default=default_dossier_deadline,
        help_text='Hasta cuándo pueden las empresas subir el logotipo, el dossier y el anuncio del catálogo.')
    attendees_deadline = models.DateField(
        'fecha límite de personas asistentes', default=default_attendees_deadline,
        help_text='Hasta cuándo pueden las empresas registrar las personas que asistirán al evento.')

    class Meta:
        verbose_name = 'configuración del evento'
        verbose_name_plural = 'configuración del evento'

    def __str__(self):
        return self.edition_name

    DEADLINE_FIELDS = ('general_deadline', 'stand_deadline', 'diffusion_deadline', 'dossier_deadline', 'attendees_deadline')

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
            parts = line.split('|')  # «HH:MM | Actividad» with an optional «| Descripción» (not part of the item)
            items.append((parts[0].strip(), parts[1].strip()) if len(parts) > 1 else ('', line.strip()))
        return items


class ContactMessage(models.Model):
    """Message sent from the public «Contacto» page; the organization reads them in the Django admin."""

    class Kind(models.TextChoices):
        COMPANY = 'empresa', 'Empresa / Entidad'
        STUDENT = 'estudiante', 'Estudiante / Visitante'

    kind = models.CharField('motivo', max_length=12, choices=Kind.choices, default=Kind.COMPANY)
    name = models.CharField('nombre y apellidos', max_length=150)
    email = models.EmailField('correo electrónico')
    company = models.CharField('empresa / entidad', max_length=200, blank=True)
    phone = models.CharField('teléfono', max_length=40, blank=True)
    message = models.TextField('mensaje')
    created_at = models.DateTimeField('recibido', auto_now_add=True)
    handled = models.BooleanField('atendido', default=False)

    class Meta:
        verbose_name = 'mensaje de contacto'
        verbose_name_plural = 'mensajes de contacto'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} · {self.get_kind_display()}'


class StudentVolunteer(models.Model):
    """Sign-up of a student who wants to help as «alumno colaborador» (public page /colaboradores/, reached
    from the home student card and «Contacto», not from the header menu). Read in the Django admin."""

    class Course(models.TextChoices):
        FIRST = '1', '1.º de grado'
        SECOND = '2', '2.º de grado'
        THIRD = '3', '3.º de grado'
        FOURTH = '4', '4.º de grado'
        MASTER = 'master', 'Máster'

    class Availability(models.TextChoices):
        FULL = 'completa', 'Toda la jornada'
        MORNING = 'manana', 'Solo mañana'
        AFTERNOON = 'tarde', 'Solo tarde'

    edition = models.PositiveIntegerField('edición', default=current_edition, db_index=True)
    name = models.CharField('nombre y apellidos', max_length=150)
    email = models.EmailField('correo electrónico')
    phone = models.CharField('teléfono', max_length=40)
    degree = models.CharField('titulación', max_length=200)
    course = models.CharField('curso', max_length=8, choices=Course.choices)
    availability = models.CharField('disponibilidad el día del evento', max_length=10, choices=Availability.choices,
                                    default=Availability.FULL)
    previous_editions = models.BooleanField('ha colaborado en ediciones anteriores', default=False)
    comments = models.TextField('comentarios', blank=True)
    created_at = models.DateTimeField('recibido', auto_now_add=True)
    handled = models.BooleanField('contactado', default=False)

    class Meta:
        verbose_name = 'alumno colaborador'
        verbose_name_plural = 'alumnos colaboradores'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} · {self.edition}'
