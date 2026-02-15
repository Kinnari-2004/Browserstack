import threading
import time
from core.driver_factory import create_browserstack_driver
from core.scraper import scrape_articles
from core.translator import translate_title
from core.analyzer import analyze_words
from config import RAPID_API_KEY, RAPID_API_HOST

browser_configs = [
    {"os": "Windows", "osVersion": "11", "browserName": "Chrome", "browserVersion": "latest", "sessionName": "Win11-Chrome"},
    {"os": "Windows", "osVersion": "10", "browserName": "Firefox", "browserVersion": "latest", "sessionName": "Win10-Firefox"},
    {"os": "OS X", "osVersion": "Ventura", "browserName": "Safari", "browserVersion": "latest", "sessionName": "Mac-Safari"},
    {"deviceName": "Samsung Galaxy S23", "realMobile": "true", "osVersion": "13.0", "sessionName": "Android-S23"},
    {"deviceName": "iPhone 14", "realMobile": "true", "osVersion": "16", "sessionName": "iOS-iPhone14"}
]

results = {}
results_lock = threading.Lock()

def execute_test(caps):
    session = caps["sessionName"]
    driver = None
    
    try:
        print(f"Starting: {session}")
        driver = create_browserstack_driver(caps)
 
        articles = scrape_articles(driver, save_images=False, silent=True)

        titles = [a["title"] for a in articles]
        translated = []
        for title in titles:
            try:
                translated_title = translate_title(title)
                translated.append(translated_title)
            except:
                translated.append(title)
        
        with results_lock:
            results[session] = {
                "status": "passed",
                "articles": articles,
                "translated": translated,
                "count": len(articles)
            }
        
        driver.execute_script(
            'browserstack_executor: {"action": "setSessionStatus", "arguments": {"status":"passed","reason": "Success"}}'
        )
        print(f"Completed: {session}")
        
    except Exception as e:
        with results_lock:
            results[session] = {
                "status": "failed",
                "error": str(e)[:100]
            }
        print(f"Failed: {session}")
        if driver:
            try:
                driver.execute_script(
                    f'browserstack_executor: {{"action": "setSessionStatus", "arguments": {{"status":"failed","reason": "Error"}}}}'
                )
            except:
                pass
    finally:
        if driver:
            driver.quit()

def run_browserstack():
    print("\n" +  "-"*70)
    print("BROWSERSTACK: 5 Parallel Sessions")
    print( "-"*70)
    print("Running tests in parallel...\n")
    
    global results
    results = {}

    threads = []
    for caps in browser_configs:
        t = threading.Thread(target=execute_test, args=(caps,), name=caps["sessionName"])
        threads.append(t)
        t.start()
        time.sleep(1)

    for t in threads:
        t.join()

    print("\n" +  "-"*70)
    print("BROWSERSTACK RESULTS")
    print( "-"*70)

    word_analysis_done = False
    
    for config in browser_configs:
        session = config["sessionName"]
        result = results.get(session, {})
        
        print(f"\n{'─'*70}")
        print(f"{session}")
        print(f"{'─'*70}")
        
        if result.get("status") == "passed":
            articles = result.get("articles", [])
            translated = result.get("translated", [])
            
            print(f"Status: PASSED")
            print(f"Articles scraped: {len(articles)}\n")

            print("Spanish Titles:")
            for i, article in enumerate(articles, 1):
                print(f"  [{i}] {article['title']}")
                print(f"      {article['content']}...\n")
            
            print("Translated Titles (English):")
            for i, title in enumerate(translated, 1):
                print(f"  [{i}] {title}")

            if not word_analysis_done:
                print("\n" + "─"*70)
                print("WORD ANALYSIS (Translated Headers)")
                print("─"*70)
                analyze_words(translated)
                word_analysis_done = True
            
            print()
            
        else:
            print(f"Status: FAILED")
            print(f"Error: {result.get('error', 'Unknown error')}\n")
    
    print( "-"*70)
    passed = sum(1 for r in results.values() if r.get("status") == "passed")
    failed = sum(1 for r in results.values() if r.get("status") == "failed")
    print(f"Summary: {passed} passed, {failed} failed out of {len(browser_configs)} sessions")
    print( "-"*70)
