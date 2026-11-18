import urllib.request, urllib.parse, sys
from bs4 import BeautifulSoup
sys.stdout.reconfigure(encoding='utf-8')

q = '청담우리동물병원 팩스'
url = f'https://search.daum.net/search?w=tot&q={urllib.parse.quote(q)}'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
soup = BeautifulSoup(html, 'html.parser')
print('Daum snippets:')
for text in soup.stripped_strings:
    if any(k in text for k in ['팩스', 'FAX', '7518', '7515', '청담']):
        print(' -', text[:80])

print('\nNaver snippets:')
url_nv = f'https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={urllib.parse.quote(q)}'
req_nv = urllib.request.Request(url_nv, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
html_nv = urllib.request.urlopen(req_nv).read().decode('utf-8', errors='ignore')
soup_nv = BeautifulSoup(html_nv, 'html.parser')
for text in soup_nv.stripped_strings:
    if any(k in text for k in ['팩스', 'FAX', '7518', '7515', '청담']):
        print(' -', text[:80])
