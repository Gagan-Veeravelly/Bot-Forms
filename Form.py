from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import random

# Define all possible answers for each question
question_options = {
    1: ["Yes", "Maybe", "No"],
    2: ["Family/Tradition", "Friends/People", "Movies/Media", "Internet/Social Media", "Personal experience"],
    3: ["Yes", "No", "Maybe"],
    4: ["Nightmares or strange feelings", "Sudden bad luck", "Personal experience", "Not applicable"],
    5: ["Yes", "Maybe", "No"],
    6: ["Psychological reasons", "Supernatural causes", "Coincidence", "Cultural beliefs", "Not sure"],
    7: ["Yes", "No", "Unsure"],
    8: ["Very negative", "Somewhat negative", "Neutral", "No impact"],
    9: ["Yes", "No", "Maybe", "Yes (medical/psychological help)", "Yes (spiritual/religious help)"],
}

# Number of radio options per question (based on your form)
radios_per_question = [3, 5, 3, 4, 3, 5, 3, 4, 5]

def run_form_bot():
    print("\n" + "="*60)
    print("  MICROSOFT FORMS BOT - OPTIMIZED VERSION")
    print("="*60)

    # Initialize Firefox driver
    print("\n🚀 Starting Firefox...")
    # 💡 TIP: Keep browser VISIBLE for demos. 
    # To run headless later, uncomment these 3 lines:
    # options = webdriver.FirefoxOptions()
    # options.add_argument("--headless")
    # driver = webdriver.Firefox(options=options)
    driver = webdriver.Firefox()

    form_url = input("\n📋 Enter your form URL: ").strip()
    try:
        num_submissions = int(input("🔢 How many submissions? "))
    except ValueError:
        print("❌ Invalid number. Exiting.")
        driver.quit()
        return

    print("\n" + "="*60)
    print(f"Starting {num_submissions} submission(s)...")
    print("="*60)

    successful = 0
    # Track unique responses per question for the final summary
    response_summary = {q: set() for q in range(1, 10)}

    for sub_num in range(1, num_submissions + 1):
        print(f"\n📝 SUBMISSION {sub_num}/{num_submissions}")

        # Generate random responses for this submission
        responses = {q: random.choice(question_options[q]) for q in range(1, 10)}

        print("  Random answers: ")
        for q in range(1, 10):
            print(f"    Q{q}: {responses[q]}")
            response_summary[q].add(responses[q])

        try:
            driver.get(form_url)
            time.sleep(4)

            # Find ALL radio spans (proven selector)
            all_radios = driver.find_elements(By.XPATH, "//span[@data-automation-id='radio']")
            print(f"  Found {len(all_radios)} total radio options")

            if len(all_radios) != 35:
                print(f"  ⚠️ Warning: Expected 35 radios, found {len(all_radios)}")

            # Group radios by question using the known counts
            radio_groups = []
            start = 0
            for count in radios_per_question:
                radio_groups.append(all_radios[start:start + count])
                start += count

            # For each question, click the radio that matches our chosen answer
            for q_num in range(1, 10):
                chosen_answer = responses[q_num]
                radios_in_group = radio_groups[q_num - 1]

                clicked = False
                for idx, radio in enumerate(radios_in_group):
                    try:
                        # Try to get the text of this radio option
                        text_span = radio.find_element(By.XPATH, ".//span[contains(@class, 'format-content')]")
                        option_text = text_span.text.strip()
                    except Exception:
                        # Fallback: use the option list by index
                        option_text = question_options[q_num][idx].strip() if idx < len(question_options[q_num]) else "Unknown"

                    if option_text == chosen_answer:
                        radio.click()
                        print(f"  ✓ Q{q_num}: Selected '{chosen_answer}'")
                        clicked = True
                        break

                if not clicked:
                    # Fallback: click a random radio in this group
                    random_radio = random.choice(radios_in_group)
                    random_radio.click()
                    print(f"  ⚠️ Q{q_num}: Fallback - clicked random option")

                time.sleep(0.2)

            # Find and click submit button
            print("  🔘 Submitting...")
            submit_found = False
            submit_selectors = [
                "//button[contains(text(), 'Submit')]",
                "//button[contains(text(), 'Send')]",
                "//button[@type='submit']"
            ]
            for selector in submit_selectors:
                try:
                    submit = driver.find_element(By.XPATH, selector)
                    submit.click()
                    submit_found = True
                    print("  ✅ Submitted successfully!")
                    break
                except Exception:
                    continue

            if submit_found:
                successful += 1
            else:
                print("  ⚠️ Could not find submit button")

            # Wait before next submission
            if sub_num < num_submissions:
                wait_time = random.randint(3, 6)
                print(f"  ⏳ Waiting {wait_time} seconds...")
                time.sleep(wait_time)

        except Exception as e:
            print(f"  ❌ Error during submission: {e}")
            driver.refresh()
            time.sleep(5)

    # Final Summary
    print("\n" + "="*60)
    print("  COMPLETE!")
    print(f"  ✅ Successful: {successful}/{num_submissions}")
    print("\n  📊 Unique responses used across all submissions:")
    for q in range(1, 10):
        used_answers = ", ".join(sorted(response_summary[q]))
        print(f"    Q{q}: {used_answers}")
    print("="*60)

    driver.quit()
    print("\n🎉 Done! Check your Microsoft Forms results.")

if __name__ == "__main__":
    run_form_bot()
