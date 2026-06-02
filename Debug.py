from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Starting Firefox...")
driver = webdriver.Firefox()

form_url = input("Enter your form URL: ")
driver.get(form_url)
time.sleep(5)

print("\n" + "="*60)
print("SEARCHING FOR QUESTIONS")
print("="*60)

# Try different ways to find questions
methods = [
    ("By text containing numbers", "//*[contains(text(), '1.')]"),
    ("By class with question", "//div[contains(@class, 'question')]"),
    ("By role heading", "//div[@role='heading']"),
    ("All divs with numbers", "//div[contains(text(), 'Do you believe')]")
]

for method_name, xpath in methods:
    print(f"\nMethod: {method_name}")
    try:
        elements = driver.find_elements(By.XPATH, xpath)
        print(f"  Found: {len(elements)} elements")
        for i, elem in enumerate(elements[:3]):
            text = elem.text[:80] if elem.text else "[No text]"
            print(f"    {i+1}. {text}")
    except Exception as e:
        print(f"  Error: {e}")

print("\n" + "="*60)
print("FINDING CLICKABLE OPTIONS")
print("="*60)

# Look for the actual radio/option elements
selectors = [
    "//span[@data-automation-id='radio']",
    "//label[contains(@class, 'choice')]",
    "//div[@role='radio']"
]

for selector in selectors:
    elements = driver.find_elements(By.XPATH, selector)
    print(f"\nSelector: {selector}")
    print(f"Found: {len(elements)} elements")
    for i, elem in enumerate(elements[:5]):
        text = elem.text or elem.get_attribute("aria-label") or "[No text]"
        print(f"  {i+1}. {text}")

print("\n" + "="*60)
print("MANUAL INSPECTION")
print("="*60)
print("Browser will stay open for 60 seconds.")
print("In the Firefox window:")
print("1. Right-click on the first question (Do you believe in black magic?)")
print("2. Select 'Inspect Element'")
print("3. Look at the HTML and find the number '1.'")
print("4. Tell me what the HTML tag is (like <div>, <span>, etc.)")
print("="*60)

time.sleep(60)
driver.quit()