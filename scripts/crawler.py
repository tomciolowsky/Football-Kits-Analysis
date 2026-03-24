import random
import time

from bs4 import BeautifulSoup
import requests


def get_links_to_seasons(user_agent_header):
    
    html_text = requests.get('https://www.footballkitarchive.com/premier-league-kits/', headers=user_agent_header).text
    soup = BeautifulSoup(html_text, 'lxml')
    links_to_seasons = []

    containers_of_seasons = soup.find_all('div', class_='collection-container')
    for container in containers_of_seasons:
        
        link_to_season = container.header.h3.a['href']

        # Skip the 2027 kits (not all are available yet)
        if '27' in link_to_season:
            print("skipping 2027 season - not all kits available")
            continue
        # Gather only 2000-2026 seasons
        if '98' in link_to_season:
            print("reached the 1998 season - stopping the search")
            break

        links_to_seasons.append(link_to_season)

    return links_to_seasons


def get_links_to_individual_kits(links_to_seasons, user_agent_header):
    links_to_individual_kits = []
    links_to_individual_kits_GK = []

    # loop through the seasons
    for link in links_to_seasons:

        print(f"looping through: {link}\n")

        full_link = f'https://www.footballkitarchive.com{link}'
        html_text = requests.get(full_link, headers=user_agent_header).text
        soup = BeautifulSoup(html_text, 'lxml')

        links_to_kits_this_season = []
        links_to_kits_this_season_GK = []

        containers_of_each_club = soup.find_all('div', class_='kit-container')

        # loop through the clubs
        for club_container in containers_of_each_club:
            kits = club_container.find_all('div', class_='kit')

            # loop through the kits of given club
            for kit in kits:
                try:
                    link_to_kit = kit.a['href']
                    if '-gk-' in link_to_kit:
                        links_to_kits_this_season_GK.append(link_to_kit)
                    else:
                        links_to_kits_this_season.append(link_to_kit)

                except Exception as e:
                    # print("scraping the ling failed: ", e)
                    continue

        links_to_individual_kits.append(links_to_kits_this_season)
        links_to_individual_kits_GK.append(links_to_kits_this_season_GK)

        time.sleep(2+random.random())

    return links_to_individual_kits, links_to_individual_kits_GK


headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"}

links_to_seasons = get_links_to_seasons(headers)

links_to_kits, links_to_kits_GK = get_links_to_individual_kits(links_to_seasons, headers)

with open("data\\links_to_kits.txt", "w") as f:
    print("writing to links_to_kits.txt")
    for index, season_links in enumerate(links_to_kits):
        for link in season_links:
            f.write(link)
            f.write('\n')
        print(f"[{index+1} / {len(links_to_kits)}]")
    
    print("finished")
