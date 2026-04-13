import csv
import sys
from bs4 import BeautifulSoup
from requests_ratelimiter import LimiterSession

REQUESTS_PER_MINUTE=100
items = []
session = LimiterSession(per_minute=REQUESTS_PER_MINUTE)

for line in sys.stdin:
  # Get the sitemap url
  sitemap_url=line.strip()

  web_page = session.get(sitemap_url)
  soup = BeautifulSoup(web_page.text, 'html.parser')

  attributes_to_extract = ['citation_title', 'citation_publication_date', 'citation_pdf_url']

  item_attributes = {'sitemap_url': sitemap_url}
  for tag in soup.find_all("meta"):
    if tag.get('name') in attributes_to_extract:
          item_attributes[tag.get('name')] = tag.get('content')
  items.append(item_attributes)

fieldnames = ['sitemap_url', 'citation_title', 'citation_publication_date', 'citation_pdf_url']
writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames, quoting=csv.QUOTE_NOTNULL)
writer.writeheader()
writer.writerows(items)
