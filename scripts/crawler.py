from bs4 import BeautifulSoup
import requests


def get_links_to_seasons():
    
    html_text = requests.get('https://www.footballkitarchive.com/premier-league-kits/').text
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


def get_links_to_individual_kits(links_to_seasons):
    links_to_individual_kits = []

    # loop through the seasons
    for link in links_to_seasons:

        full_link = f'https://www.footballkitarchive.com{link}'
        html_text = requests.get(full_link).text
        soup = BeautifulSoup(html_text, 'lxml')

        links_to_kits_this_season = []

        containers_of_each_club = soup.find_all('div', class_='kit-container')

        # loop through the clubs
        for club_container in containers_of_each_club:
            kits = club_container.find_all('div', class_='kit')

            # loop through the kits of given club
            for kit in kits:
                try:
                    link_to_kit = kit.a['href']
                    links_to_kits_this_season.append(link_to_kit)
                except:
                    continue

        links_to_individual_kits.append(links_to_kits_this_season)

    return links_to_individual_kits


links_to_seasons = get_links_to_seasons()

print(links_to_seasons)

link_to_2026 = links_to_seasons[0]
links_to_kits_from_2026 = get_links_to_individual_kits([link_to_2026])

print(links_to_kits_from_2026)