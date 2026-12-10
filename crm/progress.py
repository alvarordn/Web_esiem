"""The five sections a company completes in its private area, in the order of the panel's status bar.

Each section has a deadline (EventSettings, editable in the Django admin), a confirmation date on
Company (the company confirms it as final and can no longer change it) and the list of what is
still missing. `Company.progress` in the API is `company_progress(company)`.
"""
from core.models import EventSettings

# key, label in the status bar, Company field with the confirmation date, EventSettings deadline field,
# how the Bitácora / confirmation popup names it.
SECTIONS = [
    ('general', 'Resumen', 'general_confirmed_at', 'general_deadline', 'los datos generales de la empresa'),
    ('stand', 'Stand', 'stand_confirmed_at', 'stand_deadline', 'el material del stand'),
    ('diffusion', 'Difusión', 'diffusion_confirmed_at', 'diffusion_deadline', 'los datos de difusión'),
    ('dossier', 'Dossier', 'dossier_confirmed_at', 'dossier_deadline', 'el material del catálogo (logotipo, dossier y anuncio)'),
    ('attendees', 'Personas que asistirán', 'attendees_confirmed_at', 'attendees_deadline', 'las personas que asistirán al evento'),
]
SECTION_KEYS = [key for key, *_ in SECTIONS]
CONFIRM_FIELDS = {key: field for key, _, field, _, _ in SECTIONS}
SECTION_NAMES = {key: name for key, _, _, _, name in SECTIONS}

# Company fields each section owns: a company can't change them once it confirmed the section.
# (contact_* are the designated contact, written through CompanyPortalSerializer.)
GENERAL_FIELDS = {
    'name', 'cif', 'sector', 'sector_other', 'specialties', 'founded_year', 'address', 'city', 'postal_code',
    'phone', 'fax', 'signer_name', 'signer_capacity', 'hr_contact_name', 'hr_contact_email',
    'contact_name', 'contact_email', 'contact_phone',
}
SOCIAL_FIELDS = ['linkedin', 'instagram', 'twitter', 'facebook', 'youtube', 'other_social']
DIFFUSION_FIELDS = {
    'website', 'diffusion_authorized', 'diffusion_authorized_name', 'diffusion_authorized_position',
    'extra_diffusion', *SOCIAL_FIELDS,
}
# Company fields of the «Stand» tab (the rest of the stand lives in CompanyDocumentation).
STAND_FIELDS = {'custom_stand'}
# CompanyDocumentation fields per section.
DOSSIER_FILES = ['logo', 'dossier', 'advert']
STAND_FILES = ['banner']
DOCUMENTATION_SECTIONS = {
    **{name: 'dossier' for name in DOSSIER_FILES},
    **{f'{name}_confirmed': 'dossier' for name in DOSSIER_FILES},
    **{name: 'stand' for name in STAND_FILES},
    **{f'{name}_confirmed': 'stand' for name in STAND_FILES},
    'power_outlets': 'stand', 'chairs': 'stand', 'needs_wifi': 'stand', 'stand_notes': 'stand',
}

GENERAL_REQUIRED = [
    ('cif', 'CIF'), ('founded_year', 'año de fundación'), ('address', 'domicilio'), ('city', 'población'),
    ('postal_code', 'código postal'), ('phone', 'teléfono'), ('signer_name', 'firmante del contrato'),
    ('signer_capacity', 'calidad en la que firma'), ('hr_contact_name', 'contacto de recursos humanos'),
    ('hr_contact_email', 'email de recursos humanos'),
]
FILE_LABELS = {'logo': 'logotipo', 'dossier': 'dossier', 'advert': 'anuncio', 'banner': 'platabanda'}


def _file_missing(doc, name):
    if not doc or not getattr(doc, name):
        return FILE_LABELS[name]
    if getattr(doc, f'{name}_by_organizer') and not getattr(doc, f'{name}_confirmed_at'):
        return f'confirmar el {FILE_LABELS[name]} que subió la organización'
    return None


def missing_items(company, key):
    """What the company still has to fill in for a section (empty list = complete)."""
    if key == 'general':
        missing = [label for name, label in GENERAL_REQUIRED if not getattr(company, name)]
        if company.sector == 'otros' and not company.sector_other.strip():
            missing.insert(0, 'sector de la empresa')
        if not company.specialties:
            missing.append('especialidades de interés')
        contact = company.primary_contact
        if not contact or not contact.name or not contact.email:
            missing.append('persona de contacto')
        return missing
    if key == 'diffusion':
        # Only the authorization is required: a company may have no website or social networks
        # (see optional_items).
        return [] if company.diffusion_authorized else ['firmar la autorización de difusión']
    if key in ('dossier', 'stand'):
        doc = getattr(company, 'documentation', None)
        names = DOSSIER_FILES if key == 'dossier' else STAND_FILES
        return [item for item in (_file_missing(doc, name) for name in names) if item]
    if key == 'attendees':
        count = getattr(company, 'attendee_count', None)
        if count is None:
            count = company.attendees.count()
        return [] if count else ['al menos una persona']
    raise KeyError(key)


def optional_items(company, key):
    """What a section asks for but doesn't require to confirm it (the panel warns before confirming)."""
    if key != 'diffusion':
        return []
    empty = [] if company.website else ['página web']
    if not any(getattr(company, name) for name in SOCIAL_FIELDS):
        empty.append('redes sociales')
    return empty


def company_progress(company, event=None):
    event = event or EventSettings.load()
    result = []
    for key, label, confirm_field, deadline_field, _ in SECTIONS:
        missing = missing_items(company, key)
        result.append({
            'key': key, 'label': label, 'deadline': getattr(event, deadline_field),
            'complete': not missing, 'missing': missing, 'optional_missing': optional_items(company, key),
            'confirmed_at': getattr(company, confirm_field),
        })
    return result
