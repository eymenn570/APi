
import requests
import json

API = "https://api.kick.com"

token = input("Kick OAuth Token: ").strip()
user_id = input("Kick Broadcaster User ID: ").strip()

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json"
}

def kick_api(endpoint):
    url = API + endpoint

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        print("HTTP:", response.status_code)
        response.raise_for_status()

        data = response.json()
        print(json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        ))

    except requests.RequestException as error:
        print("API Hatası:", error)


print("\n1 - Kanal bilgileri")
print("2 - Kullanıcı bilgileri")
print("3 - Canlı yayın bilgileri")

choice = input("\nSeçim: ")

if choice == "1":
    kick_api(
        f"/public/v1/channels?broadcaster_user_id={user_id}"
    )

elif choice == "2":
    kick_api(
        f"/public/v1/users?id={user_id}"
    )

elif choice == "3":
    kick_api(
        f"/public/v1/users/livestreams?broadcaster_user_id={user_id}"
    )

else:
    print("Geçersiz seçim!")
  
