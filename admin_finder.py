import requests
from urllib.parse import urljoin

def find_admin_panels(base_url):
    admin_paths = [
        "admin", "admin/login", "adminarea", "admin_panel", "cpanel", "cms",
        "administrator", "admin1", "admin2", "admin3", "admin4", "admin5"
    ]
    found = []

    print(f"🔍 Iniciando varredura em: {base_url}\n")
    for path in admin_paths:
        url = urljoin(base_url, path)
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                print(f"✅ Encontrado: {url}")
                found.append(url)
            else:
                print(f"❌ {url} - Código: {r.status_code}")
        except requests.RequestException:
            print(f"⚠️ Erro ao acessar {url}")
    return found

if __name__ == "__main__":
    target = input("Digite a URL do site alvo (ex: https://site.com): ")
    find_admin_panels(target)
