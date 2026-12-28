import requests
from datetime import datetime
from Display.avatar import download_avatar
from ascii.ascii_converter import image_to_ascii

username = input("Enter the username of user: ")
url = f"https://api.github.com/users/{username}"


try:
    # Send a GET request to the API
    response = requests.get(url, timeout=10)

    # Raise an exception if the request returned an HTTP error (e.g., 404, 500)
    response.raise_for_status()

    # Parse the JSON response into a Python dictionary
    data = response.json()

    avatar_path = download_avatar(data["avatar_url"])
    art = image_to_ascii(avatar_path, new_width=40)

    # print(data)
    print("===================================\n")
    print("           Github profile           \n")
    print("===================================\n")
    print(art+"\n")
    print("Username: " + username)
    print(f"Name: {data.get('name') or 'Not available'}")
    print("Bio: " + data.get("bio", "Not available"))
    print(f"Followers: {data["followers"]}")
    print(f"Following: {data["following"]}")
    print(f"Repositories: {data["public_repos"]}")
    created_at = datetime.strptime(data["created_at"], "%Y-%m-%dT%H:%M:%SZ")
    print(created_at.strftime("%d %B %Y, %I:%M %p"))   
    print("\n===================================")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
