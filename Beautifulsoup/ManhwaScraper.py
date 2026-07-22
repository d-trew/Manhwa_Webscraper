from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd

# Specify the path to your ChromeDriver executable
driver_path = 'C:/webdrivers/chromedriver.exe'

chrome_options = Options()

# Create a Service object with the specified path
chrome_service = Service(driver_path)

# Create a Chrome WebDriver instance using the Service object and options
driver = webdriver.Chrome(service=chrome_service, options=chrome_options)

# Load the webpage
url = 'https://asuratoon.com/'
driver.get(url)

# Wait for the page to load (adjust as needed based on the actual behavior of the website)
driver.implicitly_wait(10)

# Get the page source after dynamic content has loaded
html_content = driver.page_source

# Parse the HTML with BeautifulSoup
soup = BeautifulSoup(html_content, 'html.parser')

# Find all <div> tags with class "luf"
manhwa_divs = soup.find_all('div', class_='luf')

# Create an empty list to store the data
data = []

# Iterate through each <div> to extract chapter number and title
for manhwa_div in manhwa_divs:
    # Extract title from <a> with class "series"
    title_link = manhwa_div.find('a', class_='series')
    title = title_link.get('title')

    # Extract chapter numbers and corresponding links from <ul> with class "Manhwa"
    chapter_list = manhwa_div.select('ul.Manhwa li')

    for chapter_item in chapter_list:
        chapter_link = chapter_item.find('a')
        chapter_number = chapter_link.text
        chapter_url = chapter_link.get('href')
        chapter_date = chapter_item.find('span').text

        # Append the data to the list
        data.append({
            'Title': title,
            'Chapter': chapter_number,
            'Date': chapter_date,
            'URL': chapter_url
        })

# Create a DataFrame from the list of dictionaries
df = pd.DataFrame(data)

# Save the DataFrame to a spreadsheet (e.g., Excel file)
df.to_excel('manhwa_data.xlsx', index=False)

# Close the browser
driver.quit()
