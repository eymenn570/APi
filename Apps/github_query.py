
import requests

BASE_URL = "https://api.github.com"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "YUNIX-CO-GitHub-API"
}

def api_get(url, params=None):
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            params=params,
            timeout=15
        )

        if response.status_code == 403:
            print("\nAPI limiti dolmuş olabilir.")
            return None

        if response.status_code == 404:
            print("\nSonuç bulunamadı.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("\nBağlantı zaman aşımına uğradı.")

    except requests.exceptions.ConnectionError:
        print("\nİnternet bağlantısı kurulamadı.")

    except requests.exceptions.RequestException as error:
        print("\nAPI hatası:", error)

    return None


def kullanici_ara():
    username = input("\nGitHub kullanıcı adı: ").strip()

    if not username:
        return

    data = api_get(f"{BASE_URL}/users/{username}")

    if data:
        print("\n--- KULLANICI ---")
        print("İsim:", data.get("name") or "Belirtilmemiş")
        print("Kullanıcı:", data.get("login"))
        print("ID:", data.get("id"))
        print("Repo:", data.get("public_repos"))
        print("Takipçi:", data.get("followers"))
        print("Takip:", data.get("following"))
        print("Profil:", data.get("html_url"))
        print("Açıklama:", data.get("bio") or "Yok")


def repo_ara():
    query = input("\nRepo arama: ").strip()

    if not query:
        return

    data = api_get(
        f"{BASE_URL}/search/repositories",
        params={
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": 10
        }
    )

    if data:
        print("\n--- REPO SONUÇLARI ---")

        for repo in data.get("items", []):
            print("\nRepo:", repo["full_name"])
            print("Açıklama:", repo.get("description") or "Yok")
            print("⭐ Stars:", repo["stargazers_count"])
            print("🍴 Forks:", repo["forks_count"])
            print("Dil:", repo.get("language") or "Belirtilmemiş")
            print("URL:", repo["html_url"])


def kullanici_repolari():
    username = input("\nKullanıcı adı: ").strip()

    if not username:
        return

    data = api_get(
        f"{BASE_URL}/users/{username}/repos",
        params={
            "sort": "updated",
            "per_page": 10
        }
    )

    if data:
        print("\n--- REPOLAR ---")

        for repo in data:
            print("\n📦", repo["name"])
            print("⭐ Stars:", repo["stargazers_count"])
            print("Dil:", repo.get("language") or "Yok")
            print("URL:", repo["html_url"])


def repo_bilgisi():
    owner = input("\nRepo sahibi: ").strip()
    name = input("Repo adı: ").strip()

    if not owner or not name:
        return

    data = api_get(f"{BASE_URL}/repos/{owner}/{name}")

    if data:
        print("\n--- REPO BİLGİLERİ ---")
        print("Ad:", data["full_name"])
        print("Açıklama:", data.get("description") or "Yok")
        print("⭐ Stars:", data["stargazers_count"])
        print("🍴 Forks:", data["forks_count"])
        print("👁 Watchers:", data["watchers_count"])
        print("Issues:", data["open_issues_count"])
        print("Dil:", data.get("language") or "Yok")
        print("Boyut:", data["size"], "KB")
        print("URL:", data["html_url"])


def api_test():
    print("\nGitHub API test ediliyor...")

    data = api_get(f"{BASE_URL}/rate_limit")

    if data:
        core = data.get("resources", {}).get("core", {})

        print("\nBağlantı başarılı!")
        print("Limit:", core.get("limit"))
        print("Kalan:", core.get("remaining"))
        print("Sıfırlanma:", core.get("reset"))


def menu():
    while True:
        print("""
================================
       YUNIX CO
    GITHUB API TERMINAL
           v0.1
================================

1 - Kullanıcı ara
2 - Repo ara
3 - Kullanıcının repoları
4 - Repo bilgisi
5 - API bağlantı testi
0 - Çıkış
""")

        secim = input("Seçim > ").strip()

        if secim == "1":
            kullanici_ara()

        elif secim == "2":
            repo_ara()

        elif secim == "3":
            kullanici_repolari()

        elif secim == "4":
            repo_bilgisi()

        elif secim == "5":
            api_test()

        elif secim == "0":
            print("YUNIX CO kapatılıyor...")
            break

        else:
            print("Geçersiz seçim!")

        input("\nDevam etmek için ENTER...")


if __name__ == "__main__":
    menu()
