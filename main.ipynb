import tkinter as tk
from tkinter import ttk, messagebox
from bs4 import BeautifulSoup
import requests
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import re
import threading
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from serpapi import GoogleSearch

all_data = []


def to_float(x):
    nums = re.findall(r"[\d,.]+", str(x))
    if nums:
        clean = nums[0].replace(",", "")
        try:
            return float(clean)
        except:
            return None
    return None


def log(message):
    root.after(0, lambda: (
        output_box.insert(tk.END, message + "\n"),
        output_box.see(tk.END)
    ))


def update_counter():
    root.after(0, lambda: counter_label.config(
        text=f"Total Products Found: {len(all_data)}"
    ))


# -----------------------------
# jumia scraping code
# -----------------------------
def scrape_jumia(product_name):
    log("Scraping Jumia...")

    try:
        url = f"https://www.jumia.com.eg/catalog/?q={product_name}"
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, "html.parser")

        products = soup.find_all("article", class_="prd")

        for product in products[:10]:
            try:
                name = product.find("h3", class_="name").text.strip()
                price = product.find("div", class_="prc").text.strip()

                all_data.append({
                    "name": name,
                    "price": to_float(price),
                    "rating": 4
                })

                log(f"Jumia → {name} | {price}")

            except:
                continue

    except Exception as e:
        log(f"Jumia Error: {e}")


# -----------------------------
# API code 
# -----------------------------
def scrape_google_api(product_name):
    log("Searching Google API...")

    try:
        params = {
            "engine": "google",
            "q": f"{product_name} site:jumia.com.eg",
            "api_key": "Your_API_KEY"
        }

        search = GoogleSearch(params)
        results = search.get_dict()

        for item in results.get("organic_results", [])[:5]:
            title = item.get("title", "N/A")
            link = item.get("link", "N/A")

            all_data.append({
                "name": title,
                "price": 0,
                "rating": 4
            })

            log(f"API → {title}")
            log(f"Link: {link}")

    except Exception as e:
        log(f"API Error: {e}")


# -----------------------------
# EBAY SELENIUM code
# -----------------------------
def scrape_ebay(product_name):
    log("Scraping eBay...")
    
    options = Options()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        driver.get("https://www.ebay.com")
        
        search_box = driver.find_element(By.ID, "gh-ac")
        search_box.send_keys(product_name)
        search_box.send_keys(Keys.RETURN)
        
        time.sleep(5)
        
        products = driver.find_elements(By.CSS_SELECTOR, "li.s-item")
        
        for product in products:
            try:
                name = product.find_element(By.CSS_SELECTOR, ".s-item__title").text
                price = product.find_element(By.CSS_SELECTOR, ".s-item__price").text

                if name and "shop on ebay" not in name.lower():
                    all_data.append({
                        "name": name,
                        "price": to_float(price)
                    })
            except:
                continue

    except Exception as e:
        log(f"Error: {e}")

    finally:
        driver.quit()

# -----------------------------
# CSV code
# -----------------------------
def export_csv():
    if not all_data:
        messagebox.showwarning("Warning", "No data found!")
        return

    df = pd.DataFrame(all_data)
    df.to_csv("products_gui.csv", index=False)

    messagebox.showinfo(
        "Success",
        "CSV Exported Successfully"
    )


# -----------------------------
# NETWORKx code
# -----------------------------
def show_graph():
    if not all_data:
        messagebox.showwarning("Warning", "No data available!")
        return

    g = nx.Graph()

    for product in all_data:
        g.add_node(product["name"])

    for i in range(len(all_data)):
        for j in range(i + 1, len(all_data)):
            p1 = all_data[i]["price"]
            p2 = all_data[j]["price"]

            if p1 and p2 and abs(p1 - p2) < 500:
                g.add_edge(all_data[i]["name"], all_data[j]["name"])

    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(g)

    nx.draw(
        g,
        pos,
        with_labels=True,
        node_size=2000,
        node_color="lightblue",
        font_size=8
    )

    plt.title("Product Similarity Graph")
    plt.show(block=False)


# -----------------------------
# START SCRAPING code
# -----------------------------
def start_scraping():
    product_name = entry.get().strip()

    if not product_name:
        messagebox.showwarning(
            "Warning",
            "Enter product name first"
        )
        return

    output_box.delete("1.0", tk.END)
    all_data.clear()

    progress.start()

    def run_scraping():
        scrape_jumia(product_name)
        scrape_google_api(product_name)
        scrape_ebay(product_name)

        update_counter()
        progress.stop()

        log("Scraping Finished Successfully")

    threading.Thread(
        target=run_scraping,
        daemon=True
    ).start()


# -----------------------------
# GUI code
# -----------------------------
root = tk.Tk()
root.title("Advanced Product Scraper Dashboard")
root.geometry("850x650")


tk.Label(
    root,
    text="Enter Product Name:",
    font=("Arial", 16)
).pack(pady=10)

entry = tk.Entry(root, width=40, font=("Arial", 13))
entry.pack(pady=10)


tk.Button(root, text="Start Scraping", command=start_scraping).pack(pady=5)
tk.Button(root, text="Export CSV", command=export_csv).pack(pady=5)
tk.Button(root, text="Show Graph", command=show_graph).pack(pady=5)

progress = ttk.Progressbar(root, mode="indeterminate")
progress.pack(fill="x", padx=20, pady=10)

counter_label = tk.Label(
    root,
    text="Total Products Found: 0",
    font=("Arial", 12)
)
counter_label.pack()

output_box = tk.Text(root, height=25)
output_box.pack(fill="both", expand=True, padx=20, pady=20)

root.mainloop()
