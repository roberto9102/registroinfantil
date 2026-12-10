from calendar import monthrange
from django.utils import timezone
from ..models import TipoVacuna, Vacuna


def calcular_edad_meses(fecha_nacimiento, fecha_referencia=None):
    hoy = fecha_referencia or timezone.localdate()
    meses = ((hoy.year - fecha_nacimiento.year) * 12 + hoy.month - fecha_nacimiento.month)
    dia_aniversario = min(fecha_nacimiento.day, monthrange(hoy.year, hoy.month)[1])
    if hoy.day < dia_aniversario:
        meses -= 1

    return max(meses, 0)

def esquema_al_dia(nino, fecha_referencia=None):
    edad = calcular_edad_meses(nino.fecha_nacimiento, fecha_referencia)

    vacunas_disponibles = list(TipoVacuna.objects.filter(edad_recomendada_meses__lte=edad).order_by(
            'edad_recomendada_meses',
            'id'
        )
    )

    ids_requeridos = [vacuna.id for vacuna in vacunas_disponibles]

    ids_aplicados = list(Vacuna.objects.filter(
        nino_id = nino.id,
        tipo_vacuna_id__in=ids_requeridos).values_list(
            'tipo_vacuna_id',
            flat=True
        )
    )

    vacunas_pendientes = [vacuna for vacuna in vacunas_disponibles if vacuna.id not in ids_aplicados]
    vacunas_pendientes_json = [{'id': vacuna.id, 'nombre': vacuna.nombre, 'edad_recomendada_meses': vacuna.edad_recomendada_meses} for vacuna in vacunas_pendientes]
    return {
        'edad_meses': edad,
        'esquema_completo': len(vacunas_pendientes) == 0,
        'vacunas_pendientes': vacunas_pendientes_json
    }
