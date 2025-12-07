# Video Game Sales Projesi - Detaylı Dokümantasyon

## 📋 Proje Genel Bakış

Bu proje, video oyun satış verilerini yönetmek için geliştirilmiş bir **Flask tabanlı web uygulamasıdır**. PostgreSQL veritabanı kullanarak oyun, platform, yayıncı, üretici, bölge ve satış verilerini yönetir.

---

## 📁 Klasör Yapısı ve Açıklamaları

### 1. **`config/`** - Yapılandırma Dosyaları
**Amaç:** Veritabanı bağlantı ayarlarını içerir.

- **`db.py`**: 
  - `get_db()`: PostgreSQL veritabanı bağlantısı oluşturur (Flask `g` objesi ile)
  - `close_db()`: Bağlantıyı kapatır
  - `.env` dosyasından veritabanı bilgilerini okur (DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_SSL_MODE)

### 2. **`models/`** - Veri Modelleri
**Amaç:** Veritabanı tablolarını Python sınıflarına dönüştürür.

- **`Games.py`**: Oyun modeli (game_id, title, genre, release_year, platform_id, publisher_id)
- **`Sales.py`**: Satış modeli (sales_id, game_id, na_sales, eu_sales, jp_sales, other_sales, global_sales)
- **`platform.py`**: Platform modeli
- **`Publishers.py`**: Yayıncı modeli
- **`manufacturer.py`**: Üretici modeli
- **`Regions.py`**: Bölge modeli

### 3. **`repositories/`** - Veri Erişim Katmanı (Data Access Layer)
**Amaç:** Veritabanı sorgularını yönetir. Her entity için ayrı repository dosyası vardır.

- **`game_repo.py`**: 
  - `get_all_games()`: Tüm oyunları getirir
  - `get_game_by_id(id)`: ID'ye göre oyun getirir
  - `get_all_games_with_details()`: Oyunları platform ve publisher bilgileriyle getirir (JOIN)
  - `get_game_with_details_by_id(id)`: Detaylı oyun bilgisi getirir
  - `create_game()`: Yeni oyun oluşturur
  - `update_game()`: Oyun günceller
  - `delete_game()`: Oyun siler (önce sales kayıtlarını siler)
  - `duplicate_game()`: Oyunu kopyalar
  - `get_games_count()`: Toplam oyun sayısını döner

- **`sales_repo.py`**: Satış verileri için CRUD işlemleri
- **`platform_repo.py`**: Platform verileri için işlemler
- **`publishers_repo.py`**: Yayıncı verileri için işlemler
- **`manufacturer_repo.py`**: Üretici verileri için işlemler
- **`regions_repo.py`**: Bölge verileri için işlemler
- **`stats_repo.py`**: İstatistik sorguları
  - `get_total_games_count()`: Toplam oyun sayısı
  - `get_total_global_sales()`: Toplam global satış
  - `get_top_platform_by_sales()`: En çok satan platform
  - `get_top_games_by_sales(limit)`: En çok satan oyunlar
  - `get_platform_sales_percentage()`: Platform satış yüzdesi

### 4. **`routes/`** - Route Handler'lar (Blueprint'ler)
**Amaç:** URL routing ve HTTP isteklerini yönetir. Her entity için ayrı blueprint.

- **`games.py`**: 
  - `games_index()`: `/games` - Oyun listesi (pagination ile)
  - `games_show(id)`: `/games/<id>` - Oyun detay sayfası
  - `games_new()`: `/games/new` - Yeni oyun ekleme formu
  - `games_edit(id)`: `/games/<id>/edit` - Oyun düzenleme formu
  - `games_action_handler()`: `/games/action` - CREATE/UPDATE/DELETE işlemlerini yönetir

- **`platforms.py`**: Platform route'ları
- **`publishers.py`**: Yayıncı route'ları
- **`manufacturers.py`**: Üretici route'ları
- **`regions.py`**: Bölge route'ları
- **`sales.py`**: Satış route'ları

### 5. **`actions/`** - İş Mantığı Katmanı (Business Logic)
**Amaç:** Form verilerini işler ve repository fonksiyonlarını çağırır.

- **`games.py`**: 
  - `handle_game_action(form)`: Form'dan gelen action'a göre (CREATE/UPDATE/DELETE/DUPLICATE) işlem yapar
  - Sales verilerini de yönetir (create/update)
  - Global sales'i otomatik hesaplar

- Diğer entity'ler için de benzer action handler'lar var

### 6. **`templates/`** - HTML Şablonları (Jinja2)
**Amaç:** Frontend görünümleri.

- **`base.html`**: Ana şablon (navigation, footer, CSS)
- **`home_page.html`**: Ana sayfa (dashboard)
  - Toplam oyun sayısı
  - Toplam satış
  - En çok satan platform
  - Top 5 oyunlar
  - Top 5 genre'ler
- **`games/`**:
  - `games_list.html`: Oyun listesi (tablo, filtreler, pagination)
  - `game_detail.html`: Oyun detay sayfası
  - `game_form.html`: Yeni oyun ekleme formu
  - `game_edit.html`: Oyun düzenleme formu
- Diğer entity'ler için de `index.html` ve `detail.html` şablonları var

### 7. **`static/`** - Statik Dosyalar
- **`reset.css`**: CSS reset
- **`home_page.css`**: Ana sayfa özel stilleri

### 8. **`scripts/`** - Yardımcı Scriptler
- **`init_db.py`**: Veritabanı tablolarını oluşturur
- **`import_vgsales.py`**: CSV'den veri import eder

### 9. **`server.py`** - Ana Uygulama Dosyası
**Amaç:** Flask uygulamasını başlatır ve route'ları kaydeder.

- Flask app oluşturur
- Blueprint'leri kaydeder
- Ana sayfa route'unu tanımlar (`/`)
- Healthcheck endpoint'i (`/healthcheck`)
- Veritabanı bağlantı testi

---

## 🔄 Veri Akışı (Request Flow)

### Örnek: Yeni Oyun Ekleme

1. **Kullanıcı** → `/games/new` sayfasına gider
2. **Route** (`routes/games.py` → `games_new()`) → Form şablonunu render eder
3. **Kullanıcı** → Formu doldurur ve submit eder
4. **Route** (`routes/games.py` → `games_action_handler()`) → POST isteğini alır
5. **Action** (`actions/games.py` → `handle_game_action()`) → Form verilerini işler
6. **Repository** (`repositories/game_repo.py` → `create_game()`) → Veritabanına kaydeder
7. **Repository** (`repositories/sales_repo.py` → `create_sales()`) → Satış verilerini kaydeder
8. **Action** → Redirect yapar (oyun detay sayfasına)

---

## 🎯 Mimari Desenler

### 1. **Repository Pattern**
- Veritabanı sorguları `repositories/` klasöründe toplanmış
- Business logic'ten veritabanı erişimi ayrılmış

### 2. **Blueprint Pattern**
- Her entity için ayrı blueprint (modüler yapı)
- Route'lar organize edilmiş

### 3. **MVC Benzeri Yapı**
- **Model**: `models/` (veri yapıları)
- **View**: `templates/` (HTML şablonları)
- **Controller**: `routes/` + `actions/` (iş mantığı)

### 4. **Separation of Concerns**
- Her katman kendi sorumluluğuna odaklanmış
- Kod tekrarı azaltılmış

---

## 📊 Veritabanı İlişkileri

```
games
  ├── platform_id → platforms.platform_id (FK)
  ├── publisher_id → publishers.publisher_id (FK)
  └── game_id → sales.game_id (1:N)

sales
  └── game_id → games.game_id (FK)

platforms
  └── manufacturer_id → manufacturers.manufacturer_id (FK)

publishers
  └── headquarters_region_id → regions.region_id (FK)
```

---

## 🔐 Güvenlik

- **Secret Key**: Flask session için kullanılıyor
- **SQL Injection**: Parametreli sorgular kullanılıyor (`%s` placeholder)
- **Environment Variables**: Hassas bilgiler `.env` dosyasında

---

## 📝 Önemli Notlar

- **Pagination**: Oyun listesinde sayfa başına 50 kayıt gösteriliyor
- **Global Sales**: NA + EU + JP + Other toplamı olarak hesaplanıyor
- **Cascade Delete**: Oyun silinirken önce sales kayıtları siliniyor
- **Flash Messages**: Başarı/hata mesajları için Flask flash kullanılıyor

---

## 🚀 Çalıştırma

```bash
python server.py
```

Uygulama `localhost:8080` adresinde çalışır.

---

## 📦 Bağımlılıklar

- **Flask**: Web framework
- **psycopg2**: PostgreSQL adapter
- **python-dotenv**: Environment variable yönetimi
- **Jinja2**: Template engine (Flask ile gelir)

---

# 🎓 Hocanın Sorabileceği Sorular ve Cevapları

## 1. Bu projede hangi mimari desenleri kullandınız?

**Cevap:** 
- **Repository Pattern**: Veritabanı erişimini `repositories/` klasöründe topladık. Her entity için ayrı repository dosyası var.
- **Blueprint Pattern**: Flask blueprint'leri kullanarak route'ları modüler hale getirdik.
- **MVC Benzeri Yapı**: Model (`models/`), View (`templates/`), Controller (`routes/` + `actions/`) ayrımı yaptık.
- **Separation of Concerns**: Her katman kendi sorumluluğuna odaklanıyor.

## 2. Repository Pattern neden kullandınız?

**Cevap:** 
- Veritabanı sorgularını tek bir yerde toplamak için
- Business logic'ten veritabanı erişimini ayırmak için
- Kod tekrarını azaltmak için
- Test edilebilirliği artırmak için
- Gelecekte veritabanı değişikliği yapılırsa sadece repository katmanını değiştirmek yeterli

## 3. Blueprint kullanmanın avantajları nelerdir?

**Cevap:**
- **Modülerlik**: Her entity için ayrı blueprint, kod daha organize
- **Yeniden Kullanılabilirlik**: Blueprint'ler başka projelerde de kullanılabilir
- **Bakım Kolaylığı**: Her entity'nin route'ları kendi dosyasında
- **URL Prefix**: Blueprint'ler URL prefix'i ile çalışabilir

## 4. `actions/` klasörü ne işe yarıyor?

**Cevap:**
- Form verilerini işler (validation, type conversion)
- Business logic'i yönetir (örneğin global sales hesaplama)
- Repository fonksiyonlarını koordine eder
- Route handler'ları sadeleştirir (route'lar sadece HTTP isteklerini yönetir)

## 5. Neden `get_db()` fonksiyonu Flask `g` objesini kullanıyor?

**Cevap:**
- **Request Scope**: Her HTTP isteği için ayrı veritabanı bağlantısı
- **Thread Safety**: `g` objesi thread-local, her request kendi bağlantısını kullanır
- **Performance**: Aynı request içinde birden fazla sorgu için aynı bağlantıyı kullanır
- **Resource Management**: Request bitince bağlantı kapanır

## 6. Pagination nasıl çalışıyor?

**Cevap:**
- `ITEMS_PER_PAGE = 50` sabiti ile sayfa başına kayıt sayısı belirleniyor
- `offset = (page - 1) * ITEMS_PER_PAGE` ile SQL LIMIT ve OFFSET kullanılıyor
- `total_pages = math.ceil(total_count / ITEMS_PER_PAGE)` ile toplam sayfa sayısı hesaplanıyor
- Template'de Previous/Next butonları gösteriliyor

## 7. Global sales nasıl hesaplanıyor?

**Cevap:**
- `global_sales = na_sales + eu_sales + jp_sales + other_sales`
- `actions/games.py` içinde otomatik hesaplanıyor
- CREATE ve UPDATE işlemlerinde sales verileri kaydedilirken global sales de kaydediliyor

## 8. Oyun silme işleminde neden önce sales kayıtları siliniyor?

**Cevap:**
- **Foreign Key Constraint**: `sales` tablosunda `game_id` foreign key var
- **Cascade Delete**: Eğer önce oyunu silersek, sales kayıtları orphan kalır veya constraint hatası verir
- **Veri Bütünlüğü**: Önce child kayıtları (sales) silip sonra parent kaydı (game) silmek daha güvenli

## 9. Jinja2 template'lerde `url_for()` neden kullanılıyor?

**Cevap:**
- **URL Abstraction**: Hard-coded URL'ler yerine route isimlerini kullanırız
- **Maintainability**: Route değişirse sadece route tanımını değiştirmek yeterli
- **Blueprint Support**: Blueprint route'ları için `blueprint_name.route_name` formatı kullanılır

## 10. `match` statement neden kullanıldı? (Python 3.10+)

**Cevap:**
- **Pattern Matching**: `if-elif-else` yerine daha okunabilir kod
- **Type Safety**: Action type'ları için daha güvenli
- **Modern Python**: Python 3.10+ özelliği, daha temiz kod

## 11. Neden `.env` dosyası kullanılıyor?

**Cevap:**
- **Security**: Veritabanı şifreleri ve API key'leri kod içinde değil, environment variable'larda
- **Configuration Management**: Farklı ortamlar için (dev, prod) farklı `.env` dosyaları
- **Best Practice**: Hassas bilgileri version control'e eklememek için

## 12. Flash messages nasıl çalışıyor?

**Cevap:**
- Flask'in `flash()` fonksiyonu ile mesajlar session'a kaydediliyor
- Template'de `get_flashed_messages()` ile gösteriliyor
- Başarı/hata mesajları için kullanılıyor (örneğin "Game created successfully")

## 13. `get_all_games_with_details()` fonksiyonu neden JOIN kullanıyor?

**Cevap:**
- **Performance**: Birden fazla sorgu yerine tek sorgu ile platform ve publisher bilgilerini alır
- **N+1 Problem**: Her oyun için ayrı sorgu atmak yerine tek sorgu ile tüm verileri alır
- **Data Consistency**: Aynı transaction içinde tüm veriler tutarlı

## 14. Stats repository neden ayrı bir dosya?

**Cevap:**
- **Separation**: İstatistik sorguları entity-specific değil, genel sorgular
- **Reusability**: Birden fazla yerde kullanılabilir (ana sayfa, raporlar)
- **Organization**: İstatistik sorguları ayrı tutulursa kod daha organize

## 15. Neden `ITEMS_PER_PAGE` sabiti kullanıldı?

**Cevap:**
- **Maintainability**: Sayfa başına kayıt sayısını değiştirmek için tek yerden değiştirilebilir
- **Configuration**: Farklı entity'ler için farklı sayfa boyutları ayarlanabilir
- **Magic Number Avoidance**: Hard-coded sayılar yerine anlamlı sabit

## 16. Template inheritance nasıl çalışıyor?

**Cevap:**
- `base.html` ana şablon, diğer şablonlar `{% extends "base.html" %}` ile extend ediyor
- `{% block content %}` ile içerik değiştiriliyor
- Navigation, footer gibi ortak elementler tek yerde tanımlanıyor

## 17. Form validation nerede yapılıyor?

**Cevap:**
- **Client-side**: HTML5 `required` attribute'ları
- **Server-side**: `actions/games.py` içinde type conversion ve None kontrolü
- **Database**: Foreign key constraint'ler ve NOT NULL constraint'ler

## 18. Neden `cursor.close()` çağrılıyor?

**Cevap:**
- **Resource Management**: Cursor'lar bellek kullanır, kapatılmalı
- **Connection Pooling**: Bağlantı havuzunda yer açmak için
- **Best Practice**: Her cursor kullanımdan sonra kapatılmalı

## 19. `duplicate_game()` fonksiyonu ne işe yarıyor?

**Cevap:**
- Oyunu kopyalayarak yeni bir oyun oluşturur
- Benzer oyunlar eklerken kullanışlı
- ID'yi değiştirerek yeni kayıt oluşturur

## 20. Ana sayfada hangi istatistikler gösteriliyor?

**Cevap:**
- Toplam oyun sayısı (`get_total_games_count()`)
- Toplam global satış (`get_total_global_sales()`)
- En çok satan platform (`get_top_platform_by_sales()`)
- Platform satış yüzdesi (`get_platform_sales_percentage()`)
- Top 5 oyunlar (`get_top_games_by_sales(5)`)
- Top 5 genre'ler (template'de mock data)

---

## 💡 Ekstra Bilgiler

- **Error Handling**: Try-except blokları ile hata yönetimi
- **Type Hints**: Bazı fonksiyonlarda type hint'ler kullanılabilir (gelecek iyileştirme)
- **Logging**: Production'da logging eklenebilir
- **Testing**: Unit test'ler eklenebilir (pytest ile)
- **API**: RESTful API endpoint'leri eklenebilir


