import requests
from bs4 import BeautifulSoup
url="https://www.google.com"
headers={
    "User-Agent":"Mozilla/5.0"
}
response=requests.get(url,headers=headers)
soup=BeautifulSoup(response.text,"html.parser")
print("Page Title:")
print(soup.title.text)
