import os
import requests
import threading
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException

print_lock = threading.Lock()

def scrape_articles(driver, save_images=True, silent=False):
    thread_name = threading.current_thread().name
    
    driver.get("https://elpais.com/opinion/")
    wait = WebDriverWait(driver, 20)

    try:
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Aceptar')]"))).click()
        time.sleep(1)
    except:
        pass

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "h2.c_t a")))
    time.sleep(2)

    title_elements = driver.find_elements(By.CSS_SELECTOR, "h2.c_t a")
    desc_elements = driver.find_elements(By.CSS_SELECTOR, "p.c_d")

    articles_meta = []
    for i in range(min(5, len(title_elements))):
        try:
            articles_meta.append({
                "listing_title": title_elements[i].text.strip(),
                "listing_desc": desc_elements[i].text.strip() if i < len(desc_elements) else "",
                "link": title_elements[i].get_attribute("href")
            })
        except:
            continue

    if save_images:
        os.makedirs("images", exist_ok=True)
    
    articles = []

    for i, meta in enumerate(articles_meta):
        driver.get(meta["link"])
        time.sleep(2)

        article_title = meta["listing_title"]
        try:
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
            article_title = driver.find_element(By.TAG_NAME, "h1").text
        except:
            pass

        content = ""
        for attempt in range(3):
            try:
                time.sleep(1)
                paragraphs = driver.find_elements(By.CSS_SELECTOR, "article p")

                if not paragraphs or len(paragraphs) == 0:
                    intro = driver.find_elements(By.CSS_SELECTOR, "div.a_c p, div.a_md p, p.a_st")
                    if intro:
                        paragraphs = intro
                
                if paragraphs:
                    content_parts = []
                    for p in paragraphs:
                        text = p.get_attribute("innerText")
                        if text and text.strip():
                            content_parts.append(text.strip())
                    content = " ".join(content_parts)
                    if content:
                        break
            except StaleElementReferenceException:
                if attempt < 2:
                    time.sleep(1)
                    continue
            except:
                break

        if not content:
            try:
                article_body = driver.find_element(By.CSS_SELECTOR, "article")
                content = article_body.text[:500] if article_body.text else ""
            except:
                pass

        image_saved = False
        if save_images:
            try:
                time.sleep(1)
                image = driver.find_element(By.CSS_SELECTOR, "figure img")
                img_url = image.get_attribute("src")
                if img_url:
                    img_data = requests.get(img_url, timeout=10).content
                    with open(f"images/article_{i}.jpg", "wb") as f:
                        f.write(img_data)
                    image_saved = True
            except:
                pass

        if not silent:
            with print_lock:
                session_label = f" [{thread_name}]" if thread_name != "MainThread" else ""
                print(f"\n{ "-"*70}")
                print(f"ARTICLE {i+1}/5{session_label}")
                print(f"{ "-"*70}")
                print(f"Title:   {article_title}")
                print(f"Content: {content[:200] if content else '(No content extracted)'}...")
                if save_images:
                    print(f"Image:   {'Saved' if image_saved else 'Not found'}")
                print(f"{ "-"*70}")

        articles.append({
            "title": article_title,
            "content": content[:200] if content else "(No content extracted)"
        })

    return articles