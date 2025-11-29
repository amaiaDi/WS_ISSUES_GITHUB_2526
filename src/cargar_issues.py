import os
import csv
import openpyxl

def cargar_issues_desde_excel(path_excel):
    wb = openpyxl.load_workbook(path_excel)
    ws = wb.active
    issues = []
    headers = [cell.value for cell in ws[1]]
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not any(row):
            continue
        issue = dict(zip(headers, row))
        issues.append(issue)
    return issues

def cargar_issues_desde_csv(path_csv):
    issues = []
    with open(path_csv, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            issues.append(row)
    return issues

def cargar_issues(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == '.xlsx':
        return cargar_issues_desde_excel(path)
    elif ext == '.csv':
        return cargar_issues_desde_csv(path)
    else:
        raise ValueError('Formato de archivo no soportado: ' + ext)

# Ejemplo de uso:
if __name__ == "__main__":
    path = "data/IssuesRepository2526.xlsx"  # O "data/IssuesRepository2526.csv"
    issues = cargar_issues(path)
    for issue in issues:
        print(issue)
