import random
import time
import csv

from bs4 import BeautifulSoup
import requests


def download_image(user_agent_header, image_link, kit_ID):
    try:
        image_request = requests.get(image_link, headers=user_agent_header, stream=True)
        image_request.raise_for_status()
        filename = f"data\\raw_images\\{kit_ID}.jpg"
        with open(filename, "wb") as f:
            for chunk in image_request.iter_content(chunk_size=1024):
                f.write(chunk)
        # print(f"downloaded: {filename}")
        return True
    
    except Exception as e:
        print(f"failed to download: {image_link} : {e}")
        return False


def scrape_kit(user_agent_header, link):
    try:
        html_text = requests.get(f"https://www.footballkitarchive.com{link}", headers=user_agent_header).text
        soup = BeautifulSoup(html_text, 'lxml')

        fact_table = soup.find('table', class_="fact-table")
        table_rows = fact_table.find_all('tr')

        design, colors, brand, sponsor, rating, number_of_votes = 'NO_design', 'NO_colors', 'NO_brand', 'NO_sponsor', 'NO_rating', 'NO_number_of_votes'

        for row in table_rows:

            row_contents = row.find_all('td')
            
            match row_contents[0].text:
                case "Team":
                    team = row_contents[1].find('span').text
                case "Season":
                    season = row_contents[1].text
                case "Type":
                    kit_type = row_contents[1].text
                case "Design":
                    design = row_contents[1].text
                case "Colors":
                    colors = row_contents[1].text
                case "Brand":
                    brand = row_contents[1].find('span').text
                case "Sponsor":
                    sponsor = row_contents[1].text
                case "Rating":
                    rating = row_contents[1].find('span', id="rating").text
                    number_of_votes = row_contents[1].find('span', id="votes").text
                case _:
                    continue

        
        kit_ID = f"PL-{team.upper().replace(' ', '_')}-{season}-{kit_type.upper().replace(' ', '_')}"

        image_container = soup.find('div', class_="top-container-img-container")
        image = image_container.find('img')
        image_source = image.get('data-src')

        if image_source:
            time.sleep(1+random.random())
            if download_image(user_agent_header, image_source, kit_ID):
                return [team, season, kit_type, design, colors, brand, sponsor, rating, number_of_votes]

        return []

    except Exception as e:
        print(f"failed to scrape: {link} : {e}")
        return []


headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"}

csv_data = []
csv_header = ['team', 'season', 'kit_type',
            'design', 'colors', 'brand',
            'sponsor', 'rating', 'number_of_votes']

processed_links = []

with open("data\\links_to_kits.txt", "r") as f:
    links = f.readlines()

    with open("data\\processed_links.txt", "r") as f_processed_links:
        processed_links = f_processed_links.readlines()
    
    for index, link in enumerate(links):
        if (index+1)%10 == 0:
            print(f"[{index+1} / {len(links)}]")

            if (index+1)%100 == 0:
                time.sleep(20+random.random())

        if link in processed_links:
            print("skip: already processed")
            continue

        link = link.strip()
        
        kit_data = scrape_kit(headers, link)
        if kit_data:
            csv_data.append(kit_data)
            processed_links.append(link+'\n')

        time.sleep(2 + random.randint(0,5) + random.random())

    with open("data\\kits_data.csv", "a", newline='', encoding='UTF8') as f_csv:
        writer = csv.writer(f_csv)

        if f_csv.tell() == 0:
            writer.writerow(csv_header)

        writer.writerows(csv_data)

    with open("data\\processed_links.txt", "w") as f_processed_links:
        f_processed_links.writelines(processed_links)

print("[FINISHED]")