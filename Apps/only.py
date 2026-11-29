
import requests
import json

# ==================================
#       YUNIX CO API EXPLORER
#              v1.0
# ==================================

GITHUB_API = "https://api.github.com"
KICK_API = "https://api.kick.com"

GITHUB_HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "YUNIX-CO-API-Explorer"
}


# ==================================
#         GENEL API FONKSIYONU
# ==================================

def api_get(url, headers=None, params=None):
    try:
        response = requests.get(
            url,
            headers=headers,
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


def show_json(data):
    print(json.dumps(
        data,
        indent=4,
        ensure_ascii=False
    ))


# ==================================
#             GITHUB API
# ==================================

def github_user():
    username = input("\nGitHub kullanıcı adı: ").strip()

    if not username:
        return

    data = api_get(
        f"{GITHUB_API}/users/{username}",
        headers=GITHUB_HEADERS
    )

    if data:
        print("\n--- GITHUB KULLANICI ---")
        print("İsim:", data.get("name") or "Belirtilmemiş")
        print("Kullanıcı:", data.get("login"))
        print("ID:", data.get("id"))
        print("Repo:", data.get("public_repos"))
        print("Takipçi:", data.get("followers"))
        print("Takip:", data.get("following"))
        print("Profil:", data.get("html_url"))
        print("Açıklama:", data.get("bio") or "Yok")


def github_search():
    query = input("\nRepo arama: ").strip()

    if not query:
        return

    data = api_get(
        f"{GITHUB_API}/search/repositories",
        headers=GITHUB_HEADERS,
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
            print("Stars:", repo["stargazers_count"])
            print("Forks:", repo["forks_count"])
            print("Dil:", repo.get("language") or "Yok")
            print("URL:", repo["html_url"])


def github_repos():
    username = input("\nKullanıcı adı: ").strip()

    if not username:
        return

    data = api_get(
        f"{GITHUB_API}/users/{username}/repos",
        headers=GITHUB_HEADERS,
        params={
            "sort": "updated",
            "per_page": 10
        }
    )

    if data:
        print("\n--- KULLANICI REPOLARI ---")

        for repo in data:
            print("\nRepo:", repo["name"])
            print("Stars:", repo["stargazers_count"])
            print("Dil:", repo.get("language") or "Yok")
            print("URL:", repo["html_url"])


def github_repo_info():
    owner = input("\nRepo sahibi: ").strip()
    name = input("Repo adı: ").strip()

    if not owner or not name:
        return

    data = api_get(
        f"{GITHUB_API}/repos/{owner}/{name}",
        headers=GITHUB_HEADERS
    )

    if data:
        print("\n--- REPO BİLGİLERİ ---")
        print("Ad:", data["full_name"])
        print("Açıklama:", data.get("description") or "Yok")
        print("Stars:", data["stargazers_count"])
        print("Forks:", data["forks_count"])
        print("Watchers:", data["watchers_count"])
        print("Issues:", data["open_issues_count"])
        print("Dil:", data.get("language") or "Yok")
        print("Boyut:", data["size"], "KB")
        print("URL:", data["html_url"])


def github_test():
    print("\nGitHub API test ediliyor...")

    data = api_get(
        f"{GITHUB_API}/rate_limit",
        headers=GITHUB_HEADERS
    )

    if data:
        core = data.get("resources", {}).get("core", {})

        print("\nBağlantı başarılı!")
        print("Limit:", core.get("limit"))
        print("Kalan:", core.get("remaining"))


def github_menu():
    while True:
        print("""
================================
          GITHUB API
================================

1 - Kullanıcı ara
2 - Repo ara
3 - Kullanıcı repoları
4 - Repo bilgisi
5 - API bağlantı testi
0 - Ana menü
""")

        choice = input("GitHub > ").strip()

        if choice == "1":
            github_user()

        elif choice == "2":
            github_search()

        elif choice == "3":
            github_repos()

        elif choice == "4":
            github_repo_info()

        elif choice == "5":
            github_test()

        elif choice == "0":
            break

        else:
            print("Geçersiz seçim!")

        input("\nDevam etmek için ENTER...")


# ==================================
#              KICK API
# ==================================

def kick_request(endpoint, token, params=None):

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json"
    }

    print("\nKick API isteği gönderiliyor...")

    data = api_get(
        KICK_API + endpoint,
        headers=headers,
        params=params
    )

    if data is not None:
        print("\n--- KICK API SONUCU ---")
        show_json(data)


def kick_menu():

    token = input("\nKick OAuth Token: ").strip()

    if not token:
        print("Token girilmedi!")
        return

    user_id = ""

    while True:
        print("""
================================
           KICK API
================================

1 - Kanal bilgileri
2 - Kullanıcı bilgileri
3 - Canlı yayın bilgileri
4 - Canlı yayınlar (V2)
5 - Kategoriler (V2)
0 - Ana menü
""")

        choice = input("Kick > ").strip()

        if choice in ("1", "2", "3"):
            user_id = input("Broadcaster User ID: ").strip()

            if not user_id:
                print("User ID gerekli!")
                continue

        if choice == "1":
            kick_request(
                "/public/v1/channels",
                token,
                {"broadcaster_user_id": user_id}
            )

        elif choice == "2":
            kick_request(
                "/public/v1/users",
                token,
                {"id": user_id}
            )

        elif choice == "3":
            kick_request(
                "/public/v1/users/livestreams",
                token,
                {"broadcaster_user_id": user_id}
            )

        elif choice == "4":
            kick_request(
                "/public/v2/livestreams",
                token,
                {"limit": 20}
            )

        elif choice == "5":
            kick_request(
                "/public/v2/categories",
                token,
                {"limit": 20}
            )

        elif choice == "0":
            break

        else:
            print("Geçersiz seçim!")

        input("\nDevam etmek için ENTER...")


# ==================================
#             ANA MENÜ
# ==================================

def main():

    while True:

        print("""
========================================
              YUNIX CO
           API EXPLORER v1.0
========================================

1 - GitHub API
2 - Kick API
0 - Çıkış

========================================
""")

        choice = input("YUNIX API > ").strip()

        if choice == "1":
            github_menu()

        elif choice == "2":
            kick_menu()

        elif choice == "0":
            print("\nYUNIX CO API Explorer kapatılıyor...")
            break

        else:
            print("Geçersiz seçim!")


if __name__ == "__main__":
    main()
          
