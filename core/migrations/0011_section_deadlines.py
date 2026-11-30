import datetime

from django.db import migrations, models
from django.utils import timezone

import core.models


def fill_new_deadlines(apps, schema_editor):
    """The new deadlines are measured from the actual event date (the defaults use the 2027 one);
    the stand keeps the old «dossier y material del stand» deadline."""
    EventSettings = apps.get_model('core', 'EventSettings')
    for event in EventSettings.objects.all():
        day = timezone.localtime(event.event_date).date()
        event.stand_deadline = event.dossier_deadline
        event.diffusion_deadline = core.models.month_before(day)
        event.general_deadline = core.models.month_before(core.models.month_before(day))
        event.save(update_fields=['stand_deadline', 'diffusion_deadline', 'general_deadline'])


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0010_student_volunteer'),
    ]

    operations = [
        migrations.RenameField('eventsettings', 'materials_deadline', 'dossier_deadline'),
        migrations.AlterField(
            model_name='eventsettings',
            name='dossier_deadline',
            field=models.DateField(default=core.models.default_dossier_deadline, help_text='Hasta cuándo pueden las empresas subir el logotipo, el dossier y el anuncio del catálogo.', verbose_name='fecha límite del dossier'),
        ),
        migrations.AlterField(
            model_name='eventsettings',
            name='attendees_deadline',
            field=models.DateField(default=core.models.default_attendees_deadline, help_text='Hasta cuándo pueden las empresas registrar las personas que asistirán al evento.', verbose_name='fecha límite de personas asistentes'),
        ),
        migrations.AddField(
            model_name='eventsettings',
            name='general_deadline',
            field=models.DateField(default=core.models.default_general_deadline, help_text='Hasta cuándo deben las empresas completar y confirmar sus datos generales.', verbose_name='fecha límite de datos generales'),
        ),
        migrations.AddField(
            model_name='eventsettings',
            name='stand_deadline',
            field=models.DateField(default=core.models.default_stand_deadline, help_text='Hasta cuándo pueden las empresas subir la platabanda del stand.', verbose_name='fecha límite del stand'),
        ),
        migrations.AddField(
            model_name='eventsettings',
            name='diffusion_deadline',
            field=models.DateField(default=core.models.default_diffusion_deadline, help_text='Hasta cuándo deben las empresas firmar la autorización de difusión e indicar su web y redes.', verbose_name='fecha límite de difusión'),
        ),
        migrations.RunPython(fill_new_deadlines, migrations.RunPython.noop),
    ]
