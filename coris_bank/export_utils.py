import tablib
from django.http import HttpResponse


def export_queryset_to_xlsx(queryset, headers, row_builder, filename: str) -> HttpResponse:
    data = tablib.Dataset(headers=headers)
    for obj in queryset:
        data.append(row_builder(obj))
    xlsx = data.export('xlsx')
    response = HttpResponse(xlsx, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response