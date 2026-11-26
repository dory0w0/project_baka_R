import requests

valid_types = ["ANIME", "MANGA"]
while True:
    media_name = input("enter anime/manga name ").strip()
    if media_name:
        break
    else:print('inccorect input ')
while True:
    media_type =input("enter media type ANIME or MANGA ").upper()
    if media_type in valid_types:
       break
    else:print('invalid media type ')


url = "https://graphql.anilist.co"
ja = f'''
query {{
  Media(search: "{media_name}", type: {media_type}) {{
    id
    title {{romaji}}
    description
    episodes
    chapters
    status
    genres
    averageScore

  }}
}}
'''
response = requests.post(url, json={'query': ja})
data = response.json()
media = data["data"]["Media"]
title = media['title']['romaji']
genres = media['genres']
description = media['description']
status = media["status"]
averageScore = media['averageScore']

if media_type == 'ANIME':
    count = media["episodes"]
    label = 'episodes'
elif media_type == 'MANGA':
    count = media["chapters"]
    label = "chapters"
else:
    count = None
    label = 'Unknown'
    exit()

print("====================")
print(f"Title: {title}")
print("====================")
print(description)
print("====================")
print(f"Score: {averageScore}")
print("Genres:", ", ".join(genres))
print(f"{label}: {count}")
print(f"Status: {status}")
print("====================")
