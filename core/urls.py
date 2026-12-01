from django.urls import path

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('esiem/', views.event_info, name='event'),
    path('carta/', views.letter, name='letter'),
    path('empresas/', views.directory, name='directory'),
    path('mesas-redondas/', views.round_tables, name='round_tables'),
    path('expositores/', views.exhibitors, name='exhibitors'),
    path('etsi/', views.etsi, name='etsi'),
    path('oferta-academica/', views.studies, name='studies'),
    path('catedras/', views.chairs, name='chairs'),
    path('ediciones/', views.past_editions, name='past_editions'),
    path('organizadores/', views.organizers, name='organizers'),
    path('colaboradores/', views.volunteers, name='volunteers'),
    path('contacto/', views.contact, name='contact'),
    path('legal/<slug:page>/', views.legal, name='legal'),
]
