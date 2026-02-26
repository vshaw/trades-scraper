import requests
from datetime import datetime, timedelta
from bs4 import BeautifulSoup

VARIETY_URL = 'https://variety.com/v/film/'
VARIETY_FILE = 'variety_trades.html'

HOLLYWOOD_URL = 'https://www.hollywoodreporter.com/c/movies/'
HOLLYWOOD_FILE = 'hollywood_trades.html'

WRAP_URL = 'https://www.thewrap.com/category/movies/'
WRAP_FILE = 'wrap_trades.html'

DEADLINE_TV_URL = 'https://deadline.com/v/tv/'
DEADLINE_TV_FILE = 'deadline_tv_trades.html'

DEADLINE_FILM_URL = 'https://deadline.com/v/film/'
DEADLINE_FILM_FILE = 'deadline_film_trades.html'

SCREENDAILY_URL = 'https://www.screendaily.com/latest/45187.more?navcode=24&page='
SCREENDAILY_FILE = 'screendaily_trades.html'

CSS_STYLE_HEADER = '<p style=\"font-size:14.5px; font-family:\'Calibri\'\">'

WEBSITE_CLASSES = [
	['Variety', VARIETY_URL, VARIETY_FILE, 'o-tease__primary lrv-u-width-100p', 'vy-cx-page-content', 'title-of-a-story', True],
	['Hollywood Reporter', HOLLYWOOD_URL, HOLLYWOOD_FILE, 'lrv-u-flex lrv-u-flex-direction-column lrv-u-height-100p lrv-u-justify-content-center', 'a-article-grid__main lrv-u-border-color-grey-light u-padding-t-150\@tablet u-padding-t-050@desktop-xl lrv-u-padding-t-00@mobile-max', 'title-of-a-story', True],
	['The Wrap', WRAP_URL, WRAP_FILE, 'post-info', 'entry-content', 'title', False],
	['Deadline TV', DEADLINE_TV_URL, DEADLINE_TV_FILE, 'pmc-a-grid pmc-a-cols3 pmc-a-cols4@desktop-xl', 'a-content pmc-u-line-height-copy pmc-u-font-family-georgia pmc-u-font-size-16 pmc-u-font-size-18@desktop', 'c-title__link pmc-u-color-black u-color-brand-red:hover', False],
	['Deadline Film', DEADLINE_FILM_URL, DEADLINE_FILM_FILE, 'pmc-a-grid pmc-a-cols3 pmc-a-cols4@desktop-xl', 'a-content pmc-u-line-height-copy pmc-u-font-family-georgia pmc-u-font-size-16 pmc-u-font-size-18@desktop', 'c-title__link pmc-u-color-black u-color-brand-red:hover', False],
	['Screendaily', SCREENDAILY_URL, SCREENDAILY_FILE, 'storyDetails', 'storytext', 'storyDetails', False]
]

BAD_PARAGRAPHS = ['Related Story', 'Primetime-Panic', 'Watch on Deadline', 'Related Stories']

cookies = {
    'AnonUserCookie': 'f3b68378-0e06-486b-b2a3-2a975b53aee9',
    '_ga': 'GA1.2.1450596922.1628286413',
    '_hjid': 'ec515fe7-fd24-454b-8c7a-51813cfe0b2e',
    'WV_SESSION': 'glgwg1utkjzlwveyo4hezrp5',
    '_js': '1',
    '_gid': 'GA1.2.701558289.1629730204',
    'CT_CookiePolicyAccepted': 'true',
    'AgentCookie': 'BF96FCA035412557547D8B514D7C3AC4',
    'ADConCtrlCookie': 'b89e70e5-81ca-401f-b02d-c2ffa1201c09',
    '_hjAbsoluteSessionInProgress': '0',
    '_hjIncludedInPageviewSample': '1',
    '_hjIncludedInSessionSample': '0',
    '.ASPXAUTH': '524F4B87FC0DBA33ED106F7DCDBB0E0A8F281580339687BB04DE3047BE6800068215A4A1B69FC8B88CDAA8FD03A00EF886112376811F13BF11E5A511DA5984213418E4CE1D31BB6300B8E1E97D6D9F0601D5C53663CA622618DEA5B500120FEBD7FFF761CF67A126D4E16A9CC8BEA58E04276577012B9E6BC616EC484973B85F62E2C4FD895140E052F9856908908E9B6521FEA5210527D4B4B221332F1403ECA9FD2D70F6D1AED6F2582595B9E1C11FB26292334B5DC81D44E69E4C734941FFED793621DAEA1D45A3FB66E82638770EAE081DE4984CFE4C317013CE77477C0DF7D1C67980794E41391F5350AC9A2F40DEB826590B38D5A6BBD7B02582C922C6053F6CE15D3E3DD27096BCA83574B92AC9FFD8CE5C1205F21A3297BF5B099B84E12CAB537A588BADA598C9317F87354CD56B2D2607F908CC1E69DEF69FCDE34CA8D82DC625DD5B37CE35C42CC89EBE96014E0DEB6B96440D7BB7FB955CDFA73C35DB98F6DEECC3E199AA291B9419F104F5252576D79994067CA435DAF84709910DF1FF20C6A60CC53D91DE9354AF3BA7AE1B9ABF94EC77A5D602574B0BCCA32FD73C62712677F4060476B61B043421F54EB8D19D8AA637A42C3A9A2904C75D5D693DFB1F90556F62C15FE8FE187A0CC9A70E7299B1FDE554929959B29F164329391E68FA7927D3E731DCF4DBFE73521A28239CBE52C415319A5353E295CBE423C1C818D00FA9B505C7C89782F595C749CA79EFB4E7B4351B1A5E036E13E07C2F168B022F42352AD066EFC1EDB287162215CCD6559296B93C29D10223021BD6017DA0DF4FC52C6C73B5C4E7CEB0021958DDD9893F67ABB86E44D64E96416CB0FC99AF6DAFC73D54DCAD1C2517E09D94B0AD2B2BEDEE3B1C03EA3814179007330C867155D9D4928276B1EE95DAA875A26B33237EF6508140AF6D5BBD5FED73194F9DB7F5E5C358ACAC807A3395FC2FA18EAF932EC8DE14FC406C564CA9507ADD836E6D69428D1CD1D9AB0F4002E30E7339168C6172B9AF1EA6AE52AD103D7E02DDE0810B35EFCEC72EDEA32CCB62C2AEE1477C1C367634992E1D59280DFEBDBB0DEBEF5C6D00A841C93BCE95A5F4E775E395410B680EA87B8A1B380260F409F268344A7D86918E7E0CE272AFEF365A80A6F1DFE8896D13A4A1B73FEFC042950D1D13156C4E7F7C8773AAFD112B6CA86D0DFF1ECBDF92CBA1458820CECEAAD841927F4A2EE4C4A8CAB0E38993FDAE2A50D09F9DED68BA4ED7DBF467BC2B1999042E2F2B896E417038EA297000956FA08BDF3E2569B4CE8DACE49734D378C41E1E26220A8DAD9A4687808EF7BBE2A7184A721E503F929B25A20DBF8FB346F80365E292CC1E483C553C008C4E74957EE4182B3D70F141707A3D40C069C95887FCA60F64875B1198844ECB81FF694F53E131A72DAF4DA41E0F5F09B1F4FC87AF96A89546F8FD5D4100905825CAD894456560F6E4B0737EC1A35F8B5C9162DD79DA03755663930D795556D0B9442B0177C117662A17E11E727407DB380F5733E35A5C4729EB75EF8AE7E1360208F4E58AC56A7B4228C6712EDB949BBBFFFCE91A9C58EF',
    'ADFEAuthCookie': 'CMBYLZ4_F0B17A46656B3478655330356246753942476A39434B3371416B646A624452416A3971423044304A6B307836634C62386E4970496962726E675375346D6168696375626F4C46557845722B616938734E682F7753572F4371304D74545878454A443969767069716A4C66707368713272445644696E2F5A37465942326F2F78766D6D59646C35535A727230374575734B696D704B5373557752634F737A4E61734A434171584F70614C34594F6E4361506C55744B653443436B49423478316F325331',
    'js': '1',
    'sp_': '{173.68.94.179}{5162604[ID6925|S68|LV|0][ID2447|S24|LV|0]}{5162601[ID7043|S70|LV|0]}{5162605[ID4700|S47|LV|0]}{5162597[ID2793|S28|LV|0]}{5162618[ID9170|S90|LV|0]}{5162623[ID1945|S20|LV|0]}{5162624[ID2357|S24|LV|0]}{5162626[ID9630|S95|LV|0]}{5162645[ID6473|S64|LV|0][ID3362|S33|LV|0]}',
    '_gat_UA-77918893-18': '1',
    '_gat_UA-37114222-3': '1',
}

headers = {
    'Connection': 'keep-alive',
    'Cache-Control': 'max-age=0',
    'sec-ch-ua': '"Chromium";v="92", " Not A;Brand";v="99", "Google Chrome";v="92"',
    'sec-ch-ua-mobile': '?0',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-User': '?1',
    'Sec-Fetch-Dest': 'document',
    'Referer': 'https://www.screendaily.com/latest/45187.more?navcode=24&page=2',
    'Accept-Language': 'en-US,en;q=0.9',
}

def scrape_screendaily(): 
	with requests.Session() as s: 
		p = s.get('https://www.screendaily.com/latest/45187.more?page=1&navcode=24', headers=headers, cookies=cookies)
		print(p.text)


def request_website(website_name, website_url, page_count):

	if website_name == 'Screendaily':
		request_url = website_url + str(page_count)
		return requests.get(request_url, headers=headers, cookies=cookies)

	elif page_count > 1: 
		request_url = website_url + 'page/' + str(page_count) + '/'
	else:
		request_url = website_url

	return requests.get(request_url)

def get_article_link(website_name, article, search_by_id):

	if website_name == 'Screendaily':
		title_element = article.find('h3')
	elif search_by_id: 
		title_element = article.find(id= title_class)
	else:
		title_element = article.find(class_= title_class)

	link_element = title_element.find('a')

	if link_element:
		return link_element['href'].strip()
	else: 
		return title_element['href'].strip()


def scrape_website(last_article, website_name, website_url, out_file, html_class, text_class, title_class, search_by_id): 

	output_file = open(out_file, 'w', encoding='utf-8')

	print('Starting ' + website_name + ' request')

	article_count = 0
	page_count = 1 

	current_link = ''

	article_stack = []

	while current_link != last_article: 

		print('Reading page ' + str(page_count))

		page = request_website(website_name, website_url, page_count)

		soup = BeautifulSoup(page.content, 'html.parser')
		articles = soup.find_all('div', class_= html_class)

		last_article_header = ''
		last_article_link = '' 

		for article in articles: 

			# For the wrap sidebar articles
			article_spans = article.find("span",{'class':'category'})
			if article_spans == None:

				entry_text = ''

				if website_name == 'Screendaily':
					title_element = article.find('h3')
				elif search_by_id: 
					title_element = article.find(id= title_class)
				else:
					title_element = article.find(class_= title_class)

				link_element = title_element.find('a')

				if link_element:
					current_link = link_element['href'].strip()
				else: 
					current_link = title_element['href'].strip()

				if current_link == last_article:
					break

				link_href = '<a href=\"' + current_link + '\">' + current_link + '</a>'
				entry_text = CSS_STYLE_HEADER + '<b>' + title_element.text.strip() + '</b>'

				article_text = read_article(current_link, text_class)

				if article_text: 
					entry_text += '<br>' + article_text

				entry_text += '<br>' + link_href + '</p>'

				article_stack.append(entry_text)

				if article_count == 0: 
					last_article_header = title_element.text.strip()
					last_article_link = link_href

				article_count = article_count + 1

		page_count = page_count + 1

	print_trades_info(output_file, website_name, last_article_header, last_article_link)

	while len(article_stack) > 0: 
		output_file.write(article_stack.pop())

	print('Found ' + str(article_count) + ' articles')
	output_file.close()
	print('Done')


def print_trades_info(output_file, website_name, last_article_header, last_article_link):

	current_date = datetime.now()
	current_date_str = current_date.strftime('%m/%d/%y')
	last_article_string = CSS_STYLE_HEADER + '<b>' + current_date_str + ' // ' + website_name + ' // ' + last_article_header + '</b><br>'
	last_article_string += last_article_link + '<br><br>'

	output_file.write(CSS_STYLE_HEADER + 'Last article processed (post to slack): ' + '<br>')
	output_file.write(last_article_string)

	prev_date = current_date + timedelta(days=-1)

	if datetime.today().weekday() == 0: 
		prev_date = current_date + timedelta(days=-3)

	prev_date = prev_date.strftime('%m/%d').lstrip('0').replace(' 0', ' ')
	current_date_str = current_date.strftime('%m/%d').lstrip('0').replace(' 0', ' ')

	if 'Film' in website_name: 
		website_name = website_name.replace('Film', '(Film)')
	elif 'TV' in website_name: 
		website_name = website_name.replace('TV', '(TV)')

	output_file.write('Trades - ' + prev_date + ' - ' + current_date_str + ' - ' + website_name)


def read_article(link, text_class):

	if 'screendaily' in link:
		page = requests.get(link, headers=headers, cookies=cookies)
	else:	
		page = requests.get(link)

	soup = BeautifulSoup(page.content, 'html.parser')
	content = soup.find('div', class_= text_class)

	wrap_pro = False

	if 'thewrap' in link: 
		if content is None: 
			content = soup.find('div', class_= 'wrappro-non-paywall')
			wrap_pro = True

	text = ''

	if content: 

		paragraphs = content.find_all('p')

		p_count = 0 

		if 'screendaily' in link: 
			return get_article_text(paragraphs, 2, 5)

		else: 
			return get_article_text(paragraphs, -1, 2)


def get_article_text(paragraphs, starting_p, ending_p):

	p_count = 0
	text = ''

	for p in paragraphs:

		if p.text != '': 
			bad_p = False
			for bad_word in BAD_PARAGRAPHS: 
				if bad_word in p.text: 
					bad_p = True
					break

			if not bad_p: 
				if p_count > starting_p:
					if p_count > ending_p: 
						break
					text += p.text + ' '
				p_count = p_count + 1

	return text


if __name__ == '__main__':

	print()
	print('********** Trades Scraper by Vivienne Shaw *****************')
	print()

	while True: 
		print('Enter website name')
		print('(screendaily, hollywood reporter, the wrap, variety, deadline tv, deadline film)')
		print('or \'all\' for all.')
		input_type = input(': ')
		if input_type == 'all':
			for website in WEBSITE_CLASSES:
				print()
				end_link = input("Enter last " + website[0] + " article: ")
				scrape_website(end_link.strip(), website[0], website[1], website[2], website[3], website[4], website[5], website[6])
				print()
		else: 
			for website in WEBSITE_CLASSES: 
				if input_type.lower() == website[0].lower(): 
					print()
					end_link = input("Enter last " + website[0] + " article: ")
					scrape_website(end_link.strip(), website[0], website[1], website[2], website[3], website[4], website[5], website[6])
