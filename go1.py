from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Your form link
form_url = "https://docs.google.com/forms/d/1D7QA35ll2Cpw5OnXa3b_inBD63k3OBx_2IkZKMx-4t0/edit"

# Data you want to fill (in order of fields)
form_data = [
    "Review",
    "John Doe",                      # Name
    "johndoe@example.com",           # Email
    "This is a test feedback form"   # Feedback
]

# Chrome setup
options = webdriver.ChromeOptions()
options.add_argument("--disable-gpu")  # avoid GPU errors
options.add_argument("--disable-software-rasterizer")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open form
driver.get(form_url)
time.sleep(4)  # wait for form to load fully

# Find input fields (Google Forms uses specific classes)
fields = driver.find_elements(
    By.CSS_SELECTOR,
    'input.whsOnd, textarea.KHxj8b, div[role="textbox"]'
)

print(f"Found {len(fields)} fields")

# Fill fields one by one
for i, field in enumerate(fields):
    if i < len(form_data):
        try:
            field.click()
            field.send_keys(form_data[i])
            print(f"Filled field {i+1} with: {form_data[i]}")
        except Exception as e:
            print(f"⚠️ Skipping field {i+1}: {e}")

# Look for submit button (Google Forms usually has 'Submit')
button_texts = ["Submit", "Send", "Next", "சமர்ப்பிக்கவும்"]  # added Tamil just in case
submit_button = None

for text in button_texts:
    try:
        submit_button = driver.find_element(By.XPATH, f'//*[text()="{text}"]')
        break
    except:
        continue

if submit_button:
    driver.execute_script("arguments[0].click();", submit_button)  # safer than .click()
    print("✅ Form submitted successfully!")
else:
    print("⚠️ Could not find Submit/Send button")

time.sleep(3)
driver.quit()
