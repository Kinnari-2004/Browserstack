from core.driver_factory import create_local_driver
from core.scraper import scrape_articles
from core.translator import translate_title
from core.analyzer import analyze_words

def run_local():
    print("\n" + "-"*70)
    print("LOCAL EXECUTION")
    print("-"*70)
    
    driver = create_local_driver()
    
    try:
        articles = scrape_articles(driver, save_images=True, silent=False)
        titles = [a["title"] for a in articles]
        print("\n" + "-"*70)
        print("TRANSLATED TITLES")
        print("-"*70)
        translated = []
        for title in titles:
            try:
                translated_title = translate_title(title)
                translated.append(translated_title)
                print(f"{translated_title}")
            except:
                translated.append(title)
                print(f"{title} (translation failed)")

        print("\n" + "-"*70)
        print("WORD ANALYSIS")
        print("-"*70)
        analyze_words(translated)
        
        print("\n" + "-"*70)
        print("LOCAL EXECUTION COMPLETE")
        print("-"*70)
        
    finally:
        driver.quit()
