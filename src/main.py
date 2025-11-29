import os
import requests
from tools.cargar_issues import cargar_issues
from config.config import config

GITHUB_TOKEN = config['github']['token']
GITHUB_REPO = config['github']['repo']
EXCEL_PATH = config['excel']['path']

HEADERS = {
    'Authorization': f'token {GITHUB_TOKEN}',
    'Accept': 'application/vnd.github+json'
}

def crear_issue_github(issue):
    url = f'https://api.github.com/repos/{GITHUB_REPO}/issues'
    # Solo incluir campos válidos para la API
    data = {k: v for k, v in issue.items() if k in ['title', 'body', 'assignees', 'milestone', 'labels'] and v}
    # Convertir campos de texto a listas si es necesario
    if 'assignees' in data and isinstance(data['assignees'], str):
        data['assignees'] = [a.strip() for a in data['assignees'].split(',') if a.strip()]
    if 'labels' in data and isinstance(data['labels'], str):
        data['labels'] = [l.strip() for l in data['labels'].split(',') if l.strip()]
    response = requests.post(url, json=data, headers=HEADERS)
    return response.status_code, response.json()

def main():
    issues = cargar_issues(EXCEL_PATH)
    for issue in issues:
        status, resp = crear_issue_github(issue)
        print(f"Issue '{issue.get('title')}' -> Status: {status}")

if __name__ == "__main__":
    main()
