from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

print("Starting Firefox...")
driver = webdriver.Firefox()

form_url = input("Enter your form URL: ")
driver.get(form_url)
time.sleep(5)

# Find ALL clickable radio spans
print("\n" + "="*50)
print("Searching for radio options...")
print("="*50)

radios = driver.find_elements(By.XPATH, "//span[@data-automation-id='radio']")
print(f"Found {len(radios)} radio options")

if len(radios) > 0:
    print("\nRadio options found:")
    for i, radio in enumerate(radios[:10]):  # Show first 10
        text = radio.text or radio.get_attribute("aria-label") or "No text"
        print(f"  {i+1}. {text}")
    
    print("\n" + "="*50)
    print("Clicking random options...")
    print("="*50)
    
    # Click random radio buttons
    clicked = 0
    for radio in radios:
        try:
            radio.click()
            clicked += 1
            text = radio.text or radio.get_attribute("aria-label") or "Option"
            print(f"  ✓ Clicked: {text}")
            time.sleep(0.3)  # Small delay between clicks
        except Exception as e:
            print(f"  ✗ Failed to click: {e}")
    
    print(f"\nClicked {clicked} out of {len(radios)} options")
    
    print("\n" + "="*50)
    print("Now trying to submit...")
    print("="*50)
    
    # Try to find and click submit button
    try:
        submit = driver.find_element(By.XPATH, "//button[contains(text(), 'Submit')]")
        submit.click()
        print("✅ Submitted!")
    except:
        print("⚠️ Could not find Submit button")
else:
    print("\nNo radio options found with that selector.")
    print("Trying alternative selector...")
    
    # Try alternative
    radios2 = driver.find_elements(By.XPATH, "//div[@role='radio']")
    print(f"Found {len(radios2)} with role='radio'")

print("\n" + "="*50)
print("Browser will stay open for 20 seconds so you can see the result")
print("Look at the Firefox window - were options selected?")
print("="*50)
time.sleep(20)

driver.quit()
print("\nDone!")