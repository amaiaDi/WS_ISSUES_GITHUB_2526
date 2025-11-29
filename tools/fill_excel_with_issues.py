from openpyxl import load_workbook

wb = load_workbook('data/IssuesRepository2526.xlsx')
ws = wb.active

# Issues de ejemplo para completar el proyecto
issues = [
    [
        "Crear entorno virtual y .gitignore",
        "Configurar entorno virtual 'venvIssuesGithub' y añadir .gitignore para excluirlo.",
        "",
        "",
        "entorno, gitignore"
    ],
    [
        "Estructura inicial del proyecto",
        "Crear carpetas src, config, tests y data, y archivos base como README.md y requirements.txt.",
        "",
        "",
        "estructura, inicio"
    ],
    [
        "Script para cargar issues desde Excel",
        "Desarrollar el script principal que lea issues desde un Excel y los cree en GitHub usando la API.",
        "",
        "",
        "excel, github, api"
    ],
    [
        "Soporte para archivos CSV",
        "Permitir que el script acepte también archivos CSV como fuente de issues.",
        "",
        "",
        "csv, compatibilidad"
    ],
    [
        "Pruebas unitarias",
        "Crear pruebas unitarias para validar la carga y creación de issues.",
        "",
        "",
        "tests, calidad"
    ],
    [
        "Documentación de uso",
        "Completar el README con instrucciones claras para usuarios finales.",
        "",
        "",
        "documentacion, readme"
    ]
]

for issue in issues:
    ws.append(issue)

wb.save('data/IssuesRepository2526.xlsx')
