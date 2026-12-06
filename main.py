import requests


import bs4
from bs4 import BeautifulSoup
import smtplib
import email.mime 
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import datetime
now = datetime.datetime.now()
print(now)
print("it is  working")

# email content place holder
content = ''



#extracting Hacker News Stories
def extract_news(url):
    print('Extracting Hacker News Stories...')
    cnt = ''
    cnt += ('<b>HN Top Stories:</b>\n'+'<br>'+'-'*50+'<br>')
    response = requests.get(url)
    content = response.content
    soup = BeautifulSoup (content, 'html.parser')
    print(response.status_code)
    print(soup.title)
    for i, tag in enumerate (soup.find_all('td',attrs={'class': 'title', 'valign':''})):
        cnt += ((str(i+1)+':: '+tag.text + "\n" + '<br>') if tag.text!= 'More' else'')
    #print(tag.prettify) #find all span attrs=['class': sitestr'))
    return(cnt)
cnt = extract_news('https://news.ycombinator.com//')
print(cnt)
content += cnt
content += ('<br>--------<br>')
content +=('<br><br>End of Message')
