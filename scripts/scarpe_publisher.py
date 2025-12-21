import requests
from bs4 import BeautifulSoup
import re
import time
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

def get_db_connection():
    """Veritabanı bağlantısı oluşturur."""
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        sslmode=os.getenv("DB_SSL_MODE"),
    )

def fetch_single_publisher_details(publisher_name):
    url = "https://en.wikipedia.org/w/api.php"
    
    params = {
        "action": "parse",
        "page": publisher_name,
        "format": "json",
        "prop": "text",
        "redirects": 1 
    }
    
    headers = {
        "User-Agent": "VideoGameSalesBot/1.0 (Educational Project; contact: your-email@example.com)"
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        if response.status_code != 200:
            return None
        
        data = response.json()
        if "error" in data:
            return None

        html_content = data['parse']['text']['*']
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Bilgi kutusunu (Infobox) bul
        infobox = soup.find('table', class_='infobox')
        if not infobox:
            return None

        details = {
            "publisher_name": publisher_name,
            "founded_year": None,
            "website": None,
            "hq_country_id": None,
            "hq_name": None
        }

        # Projenizdeki Region ID eşleşmeleri 
        region_map = {
            # United States (ID: 7) 
            'United States': 7, 'U.S.': 7, 'USA': 7, 'US': 7, 'U.S.A.': 7, 
            'United States of America': 7, 'California': 7, 'New York': 7, 
            'Washington': 7, 'Texas': 7, 'Redwood City': 7, 'Santa Monica': 7,
            'Las Vegas': 7, 'Nevada': 7, 'Cincinnati': 7, 'Ohio': 7,

            # Japan (ID: 8) 
            'Japan': 8, 'JP': 8, 'Tokyo': 8, 'Osaka': 8, 'Kyoto': 8, 
            'Minato': 8, 'Chiyoda': 8, 'Shinjuku': 8, 'Kobe': 8, 'Chūō-ku': 8,

            # United Kingdom (ID: 9) 
            'United Kingdom': 9, 'UK': 9, 'U.K.': 9, 'Great Britain': 9, 
            'England': 9, 'London': 9, 'Scotland': 9, 'Wales': 9,

            # Canada (ID: 10) 
            'Canada': 10, 'CA': 10, 'Montreal': 10, 'Vancouver': 10, 
            'Toronto': 10, 'Quebec': 10, 'Ontario': 10, 'British Columbia': 10,

            # South Korea (ID: 11) 
            'South Korea': 11, 'Korea, South': 11, 'ROK': 11, 'Republic of Korea': 11, 
            'Seoul': 11, 'Gyeonggi': 11, 'Pangyo': 11,

            # China (ID: 12) 
            'China': 12, 'PRC': 12, "People's Republic of China": 12, 
            'Beijing': 12, 'Shanghai': 12, 'Shenzhen': 12, 'Guangzhou': 12,

            # France (ID: 13)
            'France': 13, 'FR': 13, 'French': 13, 'Paris': 13, 'Lyon': 13, 
            'Montreuil': 13, 'Bordeaux': 13, 'Lille': 13,

            # Germany (ID: 14)
            'Germany': 14, 'DE': 14, 'German': 14, 'Berlin': 14, 'Munich': 14, 
            'Frankfurt': 14, 'Hamburg': 14, 'Cologne': 14,

            # Sweden (ID: 15)
            'Sweden': 15, 'SE': 15, 'Swedish': 15, 'Stockholm': 15, 'Gothenburg': 15, 
            'Malmö': 15, 'Uppsala': 15,

            # Finland (ID: 16)
            'Finland': 16, 'FI': 16, 'Finnish': 16, 'Helsinki': 16, 'Tampere': 16, 
            'Espoo': 16, 'Oulu': 16,

            # Australia (ID: 17)
            'Australia': 17, 'AU': 17, 'AUS': 17, 'Sydney': 17, 'Melbourne': 17, 
            'Brisbane': 17, 'Perth': 17, 'Adelaide': 17,

            # Italy (ID: 18)
            'Italy': 18, 'IT': 18, 'Italian': 18, 'Rome': 18, 'Milan': 18, 
            'Turin': 18, 'Naples': 18, 'Florence': 18,

            # Spain (ID: 19)
            'Spain': 19, 'ES': 19, 'Spanish': 19, 'Madrid': 19, 'Barcelona': 19, 
            'Valencia': 19, 'Seville': 19,

            # Netherlands (ID: 20)
            'Netherlands': 20, 'NL': 20, 'Holland': 20, 'Amsterdam': 20, 'Rotterdam': 20, 
            'The Hague': 20, 'Utrecht': 20,

            # Poland (ID: 21)
            'Poland': 21, 'PL': 21, 'Polish': 21, 'Warsaw': 21, 'Kraków': 21, 
            'Wrocław': 21, 'Gdańsk': 21,

            # Czech Republic (ID: 22)
            'Czech Republic': 22, 'CZ': 22, 'Czech': 22, 'Prague': 22, 'Brno': 22,

            # Russia (ID: 23)
            'Russia': 23, 'RU': 23, 'Russian': 23, 'Moscow': 23, 'Saint Petersburg': 23, 
            'Novosibirsk': 23,

            # Brazil (ID: 24)
            'Brazil': 24, 'BR': 24, 'Brasil': 24, 'São Paulo': 24, 'Rio de Janeiro': 24, 
            'Brasília': 24,

            # Mexico (ID: 25)
            'Mexico': 25, 'MX': 25, 'Mexican': 25, 'Mexico City': 25, 'Guadalajara': 25,

            # India (ID: 26)
            'India': 26, 'IN': 26, 'Indian': 26, 'Mumbai': 26, 'Delhi': 26, 
            'Bangalore': 26, 'Hyderabad': 26,

            # Singapore (ID: 27)
            'Singapore': 27, 'SG': 27, 'Singapur': 27,

            # Taiwan (ID: 28)
            'Taiwan': 28, 'TW': 28, 'Taipei': 28, 'New Taipei': 28,

            # Ireland (ID: 29)
            'Ireland': 29, 'IE': 29, 'Irish': 29, 'Dublin': 29, 'Cork': 29,

            # Belgium (ID: 30)
            'Belgium': 30, 'BE': 30, 'Belgian': 30, 'Brussels': 30, 'Antwerp': 30,

            # Switzerland (ID: 31)
            'Switzerland': 31, 'CH': 31, 'Swiss': 31, 'Zurich': 31, 'Geneva': 31, 
            'Bern': 31,

            # Denmark (ID: 32)
            'Denmark': 32, 'DK': 32, 'Danish': 32, 'Copenhagen': 32, 'Aarhus': 32,

            # Norway (ID: 33)
            'Norway': 33, 'NO': 33, 'Norwegian': 33, 'Oslo': 33, 'Bergen': 33,

            # New Zealand (ID: 34)
            'New Zealand': 34, 'NZ': 34, 'Auckland': 34, 'Wellington': 34,

            # Austria (ID: 35)
            'Austria': 35, 'AT': 35, 'Austrian': 35, 'Vienna': 35, 'Höfen': 35,
            'Rottenmann': 35, 'Styria': 35, 'Liezen': 35,

            # Cyprus (ID: 36)
            'Cyprus': 36, 'CY': 36, 'Nicosia': 36,

            # Hong Kong (ID: 37)
            'Hong Kong': 37, 'HK': 37, 'Hongkong': 37,

            # Lithuania (ID: 38)
            'Lithuania': 38, 'LT': 38, 'Lithuanian': 38, 'Vilnius': 38,

            # Philippines (ID: 39)
            'Philippines': 39, 'PH': 39, 'Philippine': 39, 'Manila': 39,
            'Mandaluyong': 39, 'Metro Manila': 39,

            # Greece (ID: 40)
            'Greece': 40, 'GR': 40, 'Greek': 40, 'Athens': 40
        }

        # Infobox içindeki satırları tara
        rows = infobox.find_all('tr')
        for row in rows:
            label = row.find('th', class_='infobox-label')
            data_cell = row.find('td', class_='infobox-data')
            
            if not label or not data_cell:
                continue
            
            label_text = label.get_text().lower()
            data_text = data_cell.get_text()

            # 1. Genel Merkez (HQ) - Sadece 'headquarters' etiketli satıra bakar
            if 'headquarters' in label_text:
                # Önce map'te eşleşme var mı kontrol et
                mapped = False
                for country, r_id in region_map.items():
                    if country in data_text:
                        details["hq_country_id"] = r_id
                        mapped = True
                        break
                
                # Eğer map edilemezse, hq_name olarak kaydet
                if not mapped:
                    details["hq_name"] = data_text.strip()

            # 2. Kuruluş Yılı
            elif 'founded' in label_text:
                year_match = re.search(r'\d{4}', data_text)
                if year_match:
                    details["founded_year"] = int(year_match.group())

            # 3. Web Sitesi
            elif 'website' in label_text:
                link = data_cell.find('a', href=True)
                if link:
                    details["website"] = link['href']

        return details

    except Exception as e:
        print(f"Hata oluştu: {e}")
        return None

def update_publisher_in_db(publisher_id, founded_year=None, website=None, headquarters_region_id=None):
    """Veritabanındaki publisher'ı günceller (sadece None olmayan değerler)."""
    db = get_db_connection()
    cursor = db.cursor()
    
    # Mevcut değerleri al
    cursor.execute(
        "SELECT publisher_name, founded_year, website, headquarters_region_id FROM publishers WHERE publisher_id = %s",
        (publisher_id,)
    )
    current = cursor.fetchone()
    if not current:
        cursor.close()
        db.close()
        return False
    
    current_name, current_founded, current_website, current_hq = current
    
    # Sadece None olan alanları güncelle
    update_fields = []
    update_values = []
    
    if founded_year is not None and current_founded is None:
        update_fields.append("founded_year = %s")
        update_values.append(founded_year)
    
    if website is not None and current_website is None:
        update_fields.append("website = %s")
        update_values.append(website)
    
    if headquarters_region_id is not None and current_hq is None:
        update_fields.append("headquarters_region_id = %s")
        update_values.append(headquarters_region_id)
    
    if not update_fields:
        cursor.close()
        db.close()
        return False
    
    update_values.append(publisher_id)
    query = f"UPDATE publishers SET {', '.join(update_fields)} WHERE publisher_id = %s"
    
    try:
        cursor.execute(query, tuple(update_values))
        db.commit()
        cursor.close()
        db.close()
        return True
    except Exception as e:
        print(f"  Veritabanı güncelleme hatası: {e}")
        db.rollback()
        cursor.close()
        db.close()
        return False

def scrape_all_publishers():
    """Veritabanındaki tüm publisher'ları scrape edip boş alanları doldurur."""
    db = get_db_connection()
    cursor = db.cursor()
    
    # Tüm publisher'ları çek
    cursor.execute("SELECT publisher_id, publisher_name, founded_year, website, headquarters_region_id FROM publishers ORDER BY publisher_id")
    publishers = cursor.fetchall()
    cursor.close()
    db.close()
    
    total = len(publishers)
    print(f"Toplam {total} publisher bulundu. Scraping başlıyor...\n")
    
    success_count = 0
    error_count = 0
    updated_count = 0
    skipped_count = 0
    
    # Bulunamayan ve map edilemeyen publisher'ları kaydet
    not_found_publishers = []  # Wikipedia'da bulunamayanlar
    unmapped_hq_publishers = []  # HQ bulundu ama map edilemedi
    
    for idx, (publisher_id, publisher_name, current_founded, current_website, current_hq) in enumerate(publishers, 1):
        print(f"[{idx}/{total}] {publisher_name} işleniyor...")
        
        # Eğer tüm alanlar doluysa atla
        if current_founded is not None and current_website is not None and current_hq is not None:
            print(f"  ✓ Tüm alanlar dolu, atlanıyor")
            skipped_count += 1
            continue
        
        # Wikipedia'dan veri çek
        details = fetch_single_publisher_details(publisher_name)
        
        if not details:
            print(f"  ✗ Veri bulunamadı")
            not_found_publishers.append({
                "id": publisher_id,
                "name": publisher_name
            })
            error_count += 1
            time.sleep(1)  # Rate limiting
            continue
        
        # HQ map edilemeyen durumları kaydet
        if details.get("hq_name") and not details.get("hq_country_id") and current_hq is None:
            unmapped_hq_publishers.append({
                "id": publisher_id,
                "name": publisher_name,
                "hq_name": details.get("hq_name")
            })
        
        # Güncellenecek değerleri hazırla
        founded_year = details.get("founded_year") if current_founded is None else None
        website = details.get("website") if current_website is None else None
        hq_region_id = details.get("hq_country_id") if current_hq is None else None
        
        # Veritabanını güncelle
        if founded_year or website or hq_region_id:
            if update_publisher_in_db(publisher_id, founded_year, website, hq_region_id):
                print(f"  ✓ Güncellendi: ", end="")
                updates = []
                if founded_year:
                    updates.append(f"founded_year={founded_year}")
                if website:
                    updates.append(f"website={website}")
                if hq_region_id:
                    updates.append(f"hq_region_id={hq_region_id}")
                print(", ".join(updates))
                updated_count += 1
            else:
                print(f"  ✗ Güncelleme başarısız")
                error_count += 1
        else:
            print(f"  - Güncellenecek veri yok")
        
        success_count += 1
        
        # Rate limiting - Wikipedia API'yi çok hızlı çağırmamak için
        time.sleep(1)
    
    print(f"\n{'='*50}")
    print(f"Özet:")
    print(f"  Toplam: {total}")
    print(f"  İşlenen: {success_count}")
    print(f"  Güncellenen: {updated_count}")
    print(f"  Atlanan (tüm alanlar dolu): {skipped_count}")
    print(f"  Hata: {error_count}")
    print(f"{'='*50}")
    
    # Bulunamayan publisher'lar
    if not_found_publishers:
        print(f"\n{'='*50}")
        print(f"Wikipedia'da Bulunamayan Publisher'lar ({len(not_found_publishers)} adet):")
        print(f"{'='*50}")
        for pub in not_found_publishers:
            print(f"  - ID: {pub['id']}, İsim: {pub['name']}")
        print(f"{'='*50}")
    
    # Map edilemeyen HQ'lar
    if unmapped_hq_publishers:
        print(f"\n{'='*50}")
        print(f"Headquarters Bulundu Ama Map Edilemeyen Publisher'lar ({len(unmapped_hq_publishers)} adet):")
        print(f"{'='*50}")
        for pub in unmapped_hq_publishers:
            print(f"  - ID: {pub['id']}, İsim: {pub['name']}")
            print(f"    Headquarters: {pub['hq_name']}")
        print(f"{'='*50}")
    
    # Özet istatistik
    if not_found_publishers or unmapped_hq_publishers:
        print(f"\n{'='*50}")
        print(f"Detaylı Özet:")
        print(f"  Wikipedia'da bulunamayan: {len(not_found_publishers)}")
        print(f"  HQ map edilemeyen: {len(unmapped_hq_publishers)}")
        print(f"{'='*50}")

if __name__ == "__main__":
    # Tüm publisher'ları scrape et
    scrape_all_publishers()