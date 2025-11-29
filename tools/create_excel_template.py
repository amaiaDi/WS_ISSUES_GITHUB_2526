from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Issues"

# Cabeceras recomendadas según la API de GitHub
ws.append([
    "title",           # Título del issue (obligatorio)
    "body",            # Descripción del issue (opcional)
    "assignees",       # Usuarios asignados (opcional, separados por coma)
    "milestone",       # Número de milestone (opcional)
    "labels"           # Etiquetas (opcional, separadas por coma)
])

# Ejemplo de fila vacía para rellenar
ws.append(["", "", "", "", ""])

wb.save("data/IssuesRepository2526.xlsx")
