"""Excel exports for the organizers (CRM overview)."""
from io import BytesIO

from django.utils import timezone
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from .models import EventAttendee

ATTENDEE_COLUMNS = [
    ('Empresa', 28), ('Estado de la empresa', 14), ('Stand', 8), ('Lista confirmada por la empresa', 18),
    ('Nombre', 16), ('Apellidos', 22), ('DNI', 12), ('Cargo', 20), ('Email', 28), ('Teléfono', 14),
    ('Participación', 16), ('Come en el evento', 12), ('Alergias', 30),
]


def attendees_workbook(event_name):
    """Every attendee of the current edition, one row each, sorted by company. Returns a BytesIO."""
    attendees = (EventAttendee.objects.current().select_related('company')
                 .order_by('company__name', 'last_name', 'first_name'))
    wb = Workbook()
    ws = wb.active
    ws.title = 'Asistentes'
    ws.append([title for title, _ in ATTENDEE_COLUMNS])
    header_fill = PatternFill('solid', fgColor='0B236B')
    for cell in ws[1]:
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = header_fill
    for index, (_, width) in enumerate(ATTENDEE_COLUMNS, start=1):
        ws.column_dimensions[get_column_letter(index)].width = width
    ws.freeze_panes = 'A2'

    for person in attendees:
        company = person.company
        confirmed = company.attendees_confirmed_at
        if person.has_allergies:
            allergies = person.allergies
        else:
            allergies = 'No' if person.eats_at_event else ''
        ws.append([
            company.name, company.get_status_display(), company.stand_number,
            timezone.localtime(confirmed).strftime('%d/%m/%Y %H:%M') if confirmed else 'No',
            person.first_name, person.last_name, person.dni, person.position, person.email, person.phone,
            person.get_role_display(), 'Sí' if person.eats_at_event else 'No', allergies,
        ])
    if ws.max_row > 1:
        ws.auto_filter.ref = ws.dimensions
    ws.oddFooter.center.text = event_name

    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    return buffer
