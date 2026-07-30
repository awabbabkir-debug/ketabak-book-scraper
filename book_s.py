import requests
from bs4 import BeautifulSoup
import csv
import time

def get_books(max_items):
    data = []
    page = 1
    headers = {"User-Agent": "Mozilla/5.0"}
    
    while len(data) < max_items:
        res = requests.get(f"https://ketabakbook.ps/?app=product.all&page={page}", headers=headers)
        if res.status_code != 200:
            break
            
        soup = BeautifulSoup(res.text, "html.parser")
        items = soup.find_all("div", class_="product-brief-content")
        
        if not items:
            break
            
        for item in items:
            if len(data) >= max_items:
                break
                
            t_box = item.find(class_="title")
            title = t_box.text.strip() if t_box else "Null"
            
            a_tag = item.find("a")
            link = a_tag.get("href", "Null") if a_tag else "Null"
            if link != "Null" and not link.startswith("http"):
                link = "https://ketabakbook.ps/" + link.lstrip("/")
                
            p_box = item.find(class_="price")
            price = p_box.text.strip() if p_box else "Null"
            
            c_box = item.find(class_="cat-title")
            author = c_box.text.strip() if c_box else "Null"
            
            data.append({
                "Title": title,
                "Link": link,
                "Author": author,
                "Price": price,
                "Rating": "Null"
            })
            
        page += 1
        time.sleep(2)
        
    fieldnames = ["Title", "Link", "Author", "Price", "Rating"]
    with open("books_dataset.csv", mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

get_books(200)
