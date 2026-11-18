import urllib.parse, urllib.request, sys
from bs4 import BeautifulSoup
sys.stdout.reconfigure(encoding='utf-8')

q = '24시 청담우리 동물병원 강남구'
url = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
soup = BeautifulSoup(html, 'html.parser')

print('Filtered non-naver links:')
for a in soup.select('a[href]'):
    href = a['href']
    if 'naver.com' not in href and href.startswith('http'):
        print(' -', href, '| Text:', a.get_text(strip=True)[:30])
