import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdFHQkyvW0hN3GmZPEejYeEKVzHNgpv3EMX0o1KfwQBt9cNlg/viewform"

names = [
    "Abhishek", "Rahul", "Aman", "Riya", "Neha",
    "Karan", "Sneha", "Aryan", "Pooja", "Dev",
    "Priya", "Rohan", "Ananya", "Vikram", "Simran",
    "Aditya", "Meera", "Raj", "Kavya", "Ishaan",
    "Tanvi", "Harsh", "Divya", "Nikhil", "Shreya",
    "Kunal", "Ankita", "Siddharth", "Nisha", "Varun",
    "Pallavi", "Mohit", "Deepika", "Arnav", "Swati",
    "Yash", "Kritika", "Rishabh", "Priyanka", "Gaurav",
    "Bhavna", "Sumit", "Komal", "Tarun", "Radha",
    "Vivek", "Sakshi", "Manish", "Ruhi", "Ajay"
]

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

for i in range(10):
    driver.get(FORM_URL)
    time.sleep(3)

    # Fill name
    driver.find_element(By.XPATH, '//input[@type="text"]').send_keys(random.choice(names))
    time.sleep(1)

    # Find all MCQ groups
    questions = driver.find_elements(By.XPATH, '//div[@role="radiogroup"]')

    for q in questions:
        options = q.find_elements(By.XPATH, './/div[@role="radio"]')
        random.choice(options).click()
        time.sleep(0.7)

    # Submit
    driver.find_element(By.XPATH, '//span[text()="Submit"]').click()
    time.sleep(2)

driver.quit()