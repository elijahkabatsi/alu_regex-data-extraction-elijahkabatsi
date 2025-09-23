import re

# Sample text to test my regexs 
sample_text = """
Contact us at user@example.com or firstname.lastname@company.co.uk.
Visit https://www.example.com or https://subdomain.example.org/page.
Call us at (123) 456-7890 or 123-456-7890.
Your credit card: 1234 5678 9012 3456 or 1234-5678-9012-3456.
Time examples: 14:30, 2:30 PM.
HTML: <p>, <div class="example">, <img src="image.jpg" alt="description">
Hashtags: #example, #ThisIsAHashtag
Currency: $19.99, $1,234.56
"""

# --- 1. Emails ---
email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
emails = [email.rstrip(".,") for email in re.findall(email_pattern, sample_text)]
print("Emails found:", emails)

# --- 2. URLs ---
url_pattern = r'https?://[^\s]+'
urls = [url.rstrip(".,") for url in re.findall(url_pattern, sample_text)]
print("URLs found:", urls)

# --- 3. Phone Numbers ---
phone_pattern = r'(\(\d{3}\)\s\d{3}[-.]\d{4}|\d{3}[-.]\d{3}[-.]\d{4})'
phones = re.findall(phone_pattern, sample_text)
print("Phone numbers found:", phones)

# --- 4. Credit Card Numbers ---
cc_pattern = r'\b\d{4}[- ]\d{4}[- ]\d{4}[- ]\d{4}\b'
credit_cards = re.findall(cc_pattern, sample_text)
print("Credit card numbers found:", credit_cards)

# --- 5. Time (24-hour and 12-hour formats) ---
time_pattern = r'\b(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[APap][Mm])?\b'
times = re.findall(time_pattern, sample_text)
print("Times found:", times)

# --- 6. HTML Tags ---
html_pattern = r'<[^>]+>'
html_tags = re.findall(html_pattern, sample_text)
print("HTML tags found:", html_tags)

# --- 7. Hashtags ---
hashtag_pattern = r'#\w+'
hashtags = re.findall(hashtag_pattern, sample_text)
print("Hashtags found:", hashtags)

# --- 8. Currency Amounts ---
currency_pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
currencies = re.findall(currency_pattern, sample_text)
print("Currency amounts found:", currencies)
