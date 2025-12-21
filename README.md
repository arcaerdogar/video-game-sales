# 🎮 Video Game Sales Management System

Modern, güvenli ve ölçeklenebilir bir video oyun satış verileri yönetim sistemi. Flask ve PostgreSQL kullanılarak geliştirilmiş, RESTful mimari prensiplerine uygun bir web uygulaması.

---

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Teknolojiler](#-teknolojiler)
- [Proje Mimarisi](#-proje-mimarisi)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Veritabanı Şeması](#-veritabanı-şeması)
- [Güvenlik](#-güvenlik)
- [API Endpoints](#-api-endpoints)
- [Geliştirme](#-geliştirme)

---

## ✨ Özellikler

### 🔐 Kimlik Doğrulama ve Yetkilendirme
- JWT (JSON Web Token) tabanlı kimlik doğrulama
- Güvenli şifre hashleme (Werkzeug)
- Email ve şifre validasyonu
- Oturum yönetimi (cookie-based)
- Korumalı route'lar için middleware

### 📊 Veri Yönetimi
- **Games (Oyunlar)**: Oyun bilgileri, türler, çıkış yılları
- **Platforms (Platformlar)**: Konsol platformları ve üretici bilgileri
- **Publishers (Yayıncılar)**: Oyun yayıncıları ve merkez bölgeleri
- **Manufacturers (Üreticiler)**: Konsol üreticileri
- **Regions (Bölgeler)**: Coğrafi bölgeler ve para birimleri
- **Sales (Satışlar)**: Bölgesel ve global satış verileri

### 🎯 İşlevsellik
- CRUD işlemleri (Create, Read, Update, Delete)
- Gelişmiş filtreleme ve sıralama
- Sayfalama (Pagination)
- Dashboard ile istatistikler
- Oyun kopyalama (Duplicate)
- Global sales otomatik hesaplama

### 🎨 Kullanıcı Arayüzü
- Modern ve responsive tasarım
- Flash mesajları (başarı/hata bildirimleri)
- Dinamik form validasyonu
- Kullanıcı dostu navigasyon

---

## 🛠 Teknolojiler

### Backend
- **Python 3.10+**: Programlama dili
- **Flask 3.1.2**: Web framework
- **PostgreSQL**: İlişkisel veritabanı
- **psycopg2-binary 2.9.11**: PostgreSQL adapter
- **PyJWT 2.10.1**: JWT token işlemleri
- **Werkzeug 3.1.3**: Güvenlik ve şifre hashleme
- **python-dotenv 1.2.1**: Environment variable yönetimi

### Frontend
- **Jinja2 3.1.6**: Template engine
- **HTML5/CSS3**: Modern web standartları
- **Vanilla JavaScript**: İstemci tarafı işlemler

### Güvenlik
- JWT token-based authentication
- Password hashing (bcrypt via Werkzeug)
- SQL injection koruması (parametreli sorgular)
- XSS koruması (Jinja2 auto-escaping)
- Environment variable'lar ile hassas bilgi yönetimi

---

## 🏗 Proje Mimarisi

### Mimari Desenler

#### 1. **Repository Pattern**
Veritabanı erişim katmanını business logic'ten ayıran desen.

```
repositories/
├── game_repo.py          # Oyun veritabanı işlemleri
├── sales_repo.py         # Satış veritabanı işlemleri
├── platform_repo.py       # Platform veritabanı işlemleri
├── publishers_repo.py     # Yayıncı veritabanı işlemleri
├── manufacturer_repo.py   # Üretici veritabanı işlemleri
├── regions_repo.py        # Bölge veritabanı işlemleri
└── stats_repo.py          # İstatistik sorguları
```

**Avantajları:**
- Veritabanı sorgularının tek yerde toplanması
- Business logic'ten veritabanı erişiminin ayrılması
- Test edilebilirlik
- Gelecekte veritabanı değişikliği kolaylığı

#### 2. **Blueprint Pattern**
Flask blueprint'leri ile modüler route yönetimi.

```
routes/
├── auth.py           # Kimlik doğrulama route'ları
├── games.py          # Oyun route'ları
├── platforms.py      # Platform route'ları
├── publishers.py     # Yayıncı route'ları
├── manufacturers.py  # Üretici route'ları
├── regions.py        # Bölge route'ları
└── sales.py          # Satış route'ları
```

**Avantajları:**
- Modülerlik ve organizasyon
- URL prefix yönetimi
- Yeniden kullanılabilirlik
- Bakım kolaylığı

#### 3. **MVC Benzeri Yapı**
Model-View-Controller benzeri katmanlı mimari.

```
models/          # Model Layer (Veri modelleri)
templates/       # View Layer (HTML şablonları)
routes/          # Controller Layer (HTTP istekleri)
actions/         # Business Logic Layer (İş mantığı)
repositories/    # Data Access Layer (Veritabanı erişimi)
```

#### 4. **Separation of Concerns**
Her katman kendi sorumluluğuna odaklanır.

- **Models**: Veri yapıları ve domain modelleri
- **Repositories**: Veritabanı sorguları
- **Actions**: Business logic ve validasyon
- **Routes**: HTTP istek yönetimi
- **Templates**: Kullanıcı arayüzü

### Klasör Yapısı

```
video-game-sales/
├── actions/              # Business logic katmanı
│   ├── auth.py          # Kimlik doğrulama işlemleri
│   ├── games.py         # Oyun iş mantığı
│   ├── platforms.py     # Platform iş mantığı
│   ├── publishers.py    # Yayıncı iş mantığı
│   ├── manufacturers.py # Üretici iş mantığı
│   ├── regions.py       # Bölge iş mantığı
│   └── sales.py         # Satış iş mantığı
│
├── auth/                 # Kimlik doğrulama modülü
│   ├── jwt.py           # JWT token işlemleri
│   └── middleware.py    # Authentication middleware
│
├── config/               # Yapılandırma
│   └── db.py            # Veritabanı bağlantı yönetimi
│
├── models/               # Veri modelleri
│   ├── Games.py         # Oyun modeli
│   ├── Sales.py         # Satış modeli
│   ├── platform.py      # Platform modeli
│   ├── Publishers.py    # Yayıncı modeli
│   ├── manufacturer.py  # Üretici modeli
│   └── Regions.py       # Bölge modeli
│
├── repositories/         # Veri erişim katmanı
│   ├── game_repo.py     # Oyun repository
│   ├── sales_repo.py    # Satış repository
│   ├── platform_repo.py # Platform repository
│   ├── publishers_repo.py # Yayıncı repository
│   ├── manufacturer_repo.py # Üretici repository
│   ├── regions_repo.py  # Bölge repository
│   └── stats_repo.py   # İstatistik repository
│
├── routes/               # Route handler'lar (Blueprints)
│   ├── auth.py          # Auth blueprint
│   ├── games.py         # Games blueprint
│   ├── platforms.py     # Platforms blueprint
│   ├── publishers.py    # Publishers blueprint
│   ├── manufacturers.py # Manufacturers blueprint
│   ├── regions.py       # Regions blueprint
│   └── sales.py         # Sales blueprint
│
├── scripts/              # Yardımcı scriptler
│   ├── init_db.py       # Veritabanı şema oluşturma
│   └── import_vgsales.py # CSV veri import
│
├── static/               # Statik dosyalar
│   ├── reset.css        # CSS reset
│   └── home_page.css    # Ana sayfa stilleri
│
├── templates/            # Jinja2 şablonları
│   ├── base.html        # Ana şablon
│   ├── home_page.html   # Dashboard
│   ├── auth/            # Kimlik doğrulama şablonları
│   ├── games/           # Oyun şablonları
│   ├── platforms/       # Platform şablonları
│   ├── publishers/      # Yayıncı şablonları
│   ├── manufacturers/   # Üretici şablonları
│   ├── regions/         # Bölge şablonları
│   └── sales/           # Satış şablonları
│
├── .env                  # Environment variables (gitignore)
├── .gitignore           # Git ignore kuralları
├── requirements.txt     # Python bağımlılıkları
├── server.py            # Ana uygulama dosyası
└── README.md            # Bu dosya
```

### Veri Akışı (Request Flow)

#### Örnek: Yeni Oyun Ekleme

```
1. Kullanıcı → GET /games/new
   ↓
2. Route (routes/games.py) → games_new()
   ↓
3. Template (templates/games/game_form.html) → Form render
   ↓
4. Kullanıcı → POST /games/action (form submit)
   ↓
5. Route (routes/games.py) → games_action_handler()
   ↓
6. Action (actions/games.py) → handle_game_action()
   ├── Form validation
   ├── Type conversion
   └── Business logic
   ↓
7. Repository (repositories/game_repo.py) → create_game()
   ↓
8. Database → INSERT INTO games
   ↓
9. Repository (repositories/sales_repo.py) → create_sales()
   ↓
10. Database → INSERT INTO sales
    ↓
11. Action → Redirect to /games/<id>
    ↓
12. Route → games_show(id)
    ↓
13. Template → game_detail.html
```

---

## 🚀 Kurulum

### Gereksinimler

- Python 3.10 veya üzeri
- PostgreSQL 12 veya üzeri
- pip (Python package manager)

### Adım 1: Repository'yi Klonlayın

```bash
git clone <repository-url>
cd video-game-sales
```

### Adım 2: Virtual Environment Oluşturun

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Adım 3: Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

### Adım 4: Veritabanını Yapılandırın

PostgreSQL veritabanı oluşturun:

```sql
CREATE DATABASE video_game_sales;
```

### Adım 5: Environment Variables Ayarlayın

Proje kök dizininde `.env` dosyası oluşturun:

```env
# Database Configuration
DB_NAME=video_game_sales
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_SSL_MODE=disable

# Flask Configuration
FLASK_SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
JWT_EXPIRE_HOURS=12

# Cookie Settings
COOKIE_SECURE=false
```

### Adım 6: Veritabanı Şemasını Oluşturun

```bash
python scripts/init_db.py
```

### Adım 7: (Opsiyonel) Örnek Veri Yükleyin

```bash
python scripts/import_vgsales.py
```

### Adım 8: Uygulamayı Başlatın

```bash
python server.py
```

Uygulama `http://localhost:8080` adresinde çalışacaktır.

---

## 📖 Kullanım

### İlk Kullanıcı Oluşturma

1. Tarayıcıda `http://localhost:8080/register` adresine gidin
2. Kullanıcı adı, email ve şifre girin
3. Şifre gereksinimleri:
   - Minimum 8 karakter
   - En az bir büyük harf (A-Z)
   - En az bir küçük harf (a-z)
   - En az bir rakam (0-9)

### Giriş Yapma

1. `http://localhost:8080/login` adresine gidin
2. Email/username ve şifrenizi girin
3. Başarılı giriş sonrası dashboard'a yönlendirilirsiniz

### Ana Özellikler

#### Dashboard
- Toplam oyun sayısı
- Toplam global satış
- En çok satan platform
- Top 5 oyunlar
- Top 5 türler

#### Oyun Yönetimi
- Oyun listesi (filtreleme, sıralama, sayfalama)
- Oyun detayları
- Yeni oyun ekleme
- Oyun düzenleme
- Oyun silme
- Oyun kopyalama

#### Platform Yönetimi
- Platform listesi (üreticiye göre filtreleme)
- Platform detayları
- CRUD işlemleri

#### Diğer Entity'ler
- Publishers, Manufacturers, Regions, Sales için benzer CRUD işlemleri

---

## 🗄 Veritabanı Şeması

### Entity İlişkileri

```
┌─────────────┐
│   regions   │
│─────────────│
│ region_id   │◄──┐
│ region_name │   │
│ continent   │   │
│ currency    │   │
└─────────────┘   │
                  │
┌─────────────┐   │
│manufacturers│   │
│─────────────│   │
│manufacturer_│   │
│  id (PK)    │   │
│headquarters_│───┘
│  region_id  │
│manufacturer_│
│   _name     │
│founded_year │
└─────────────┘
       │
       │
       ▼
┌─────────────┐
│  platforms  │
│─────────────│
│ platform_id │◄──┐
│manufacturer_│   │
│  _id (FK)   │   │
│platform_name│   │
│release_year │   │
│ generation  │   │
└─────────────┘   │
                  │
┌─────────────┐   │
│   games     │   │
│─────────────│   │
│  game_id    │   │
│   title     │   │
│   genre     │   │
│release_year │   │
│ platform_id │───┘
│publisher_id │───┐
└─────────────┘   │
                  │
┌─────────────┐   │
│  publishers │   │
│─────────────│   │
│publisher_id │   │
│publisher_   │   │
│  name       │   │
│founded_year │   │
│headquarters_│───┘
│  region_id  │
└─────────────┘

┌─────────────┐
│   sales     │
│─────────────│
│  sales_id   │
│  game_id    │───► games.game_id
│  na_sales   │
│  eu_sales   │
│  jp_sales   │
│ other_sales │
│global_sales │
└─────────────┘

┌─────────────┐
│   users     │
│─────────────│
│  user_id    │
│  username   │
│   email     │
│password_hash│
│  is_admin   │
│ created_at  │
└─────────────┘
```

### Foreign Key İlişkileri

- `games.platform_id` → `platforms.platform_id` (ON DELETE CASCADE)
- `games.publisher_id` → `publishers.publisher_id` (ON DELETE SET NULL)
- `sales.game_id` → `games.game_id` (ON DELETE CASCADE)
- `platforms.manufacturer_id` → `manufacturers.manufacturer_id` (ON DELETE SET NULL)
- `publishers.headquarters_region_id` → `regions.region_id` (ON DELETE SET NULL)
- `manufacturers.headquarters_region_id` → `regions.region_id` (ON DELETE SET NULL)

### Cascade Delete Stratejisi

- **Games → Sales**: Oyun silindiğinde satış kayıtları otomatik silinir
- **Platforms → Games**: Platform silindiğinde oyunlar silinir
- **Diğer ilişkiler**: SET NULL (veri bütünlüğü korunur)

---

## 🔐 Güvenlik

### Kimlik Doğrulama

#### JWT Token Yapısı
```json
{
  "sub": "user_id",
  "username": "kullanici_adi",
  "is_admin": false,
  "iat": 1234567890,
  "exp": 1234601490
}
```

#### Token Yönetimi
- **Algoritma**: HS256
- **Saklama**: HttpOnly cookie
- **Süre**: 12 saat (varsayılan, JWT_EXPIRE_HOURS ile ayarlanabilir)
- **Güvenlik**: SameSite=Lax, Secure flag (production'da)

#### Middleware
- Her request'te token doğrulama
- Public route'lar için bypass
- Token geçersizse login'e yönlendirme
- `next` parametresi ile orijinal sayfaya dönüş

### Şifre Güvenliği

- **Hash Algoritması**: Werkzeug (bcrypt tabanlı)
- **Gereksinimler**:
  - Minimum 8 karakter
  - Büyük/küçük harf ve rakam içermeli
- **Saklama**: Hash'lenmiş şekilde veritabanında

### Input Validation

#### Email Validation
- Regex pattern ile format kontrolü
- Maksimum 255 karakter
- Geçerli email formatı kontrolü

#### Password Validation
- Minimum 8 karakter
- Maksimum 128 karakter
- En az bir büyük harf
- En az bir küçük harf
- En az bir rakam

#### Username Validation
- 3-30 karakter arası
- Sadece alphanumeric ve underscore
- Regex: `^[a-zA-Z0-9_]+$`

### SQL Injection Koruması

- **Parametreli Sorgular**: Tüm SQL sorgularında `%s` placeholder kullanımı
- **Örnek**:
  ```python
  cursor.execute(
      "SELECT * FROM games WHERE game_id = %s",
      (game_id,)
  )
  ```

### XSS Koruması

- Jinja2 otomatik HTML escaping
- Kullanıcı girdileri template'lerde otomatik escape edilir

### Environment Variables

Hassas bilgiler `.env` dosyasında saklanır:
- Veritabanı credentials
- Secret keys
- JWT ayarları

---

## 📡 API Endpoints

### Public Endpoints

```
GET  /                    # Ana sayfa (dashboard)
GET  /login              # Login sayfası
GET  /register           # Kayıt sayfası
POST /auth/action        # Login/Register/Logout işlemleri
GET  /healthcheck        # Sağlık kontrolü
```

### Protected Endpoints

#### Games
```
GET    /games                    # Oyun listesi
GET    /games/<id>               # Oyun detayı
GET    /games/new                # Yeni oyun formu
GET    /games/<id>/edit          # Oyun düzenleme formu
POST   /games/action             # CREATE/UPDATE/DELETE/DUPLICATE
```

#### Platforms
```
GET    /platforms                 # Platform listesi
GET    /platforms/<id>           # Platform detayı
GET    /platforms/new            # Yeni platform formu
GET    /platforms/<id>/edit      # Platform düzenleme formu
POST   /platforms/action         # CRUD işlemleri
```

#### Publishers, Manufacturers, Regions, Sales
Benzer endpoint yapısı (entity adına göre)

### Query Parameters

#### Filtreleme
- `platform_id`: Platform'a göre filtreleme
- `genre`: Tür'e göre filtreleme
- `manufacturer_id`: Üretici'ye göre filtreleme
- `generation`: Nesil'e göre filtreleme
- `headquarters_region_id`: Bölge'ye göre filtreleme

#### Sıralama
- `sort_by`: Sıralama alanı (örn: `platform_name`, `release_year`)
- `sort_order`: Sıralama yönü (`ASC` veya `DESC`)

#### Sayfalama
- `page`: Sayfa numarası (varsayılan: 1)

---

## 🛠 Geliştirme

### Kod Standartları

- **Python Version**: 3.10+
- **Naming Convention**: 
  - Functions: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_SNAKE_CASE`

### Veritabanı İşlemleri

#### Repository Pattern Kullanımı

```python
# ✅ Doğru: Repository kullanımı
from repositories.game_repo import get_game_by_id
game = get_game_by_id(game_id)

# ❌ Yanlış: Doğrudan veritabanı erişimi
cursor.execute("SELECT * FROM games WHERE game_id = %s", (game_id,))
```

#### Transaction Yönetimi

```python
db = get_db()
cursor = db.cursor()
try:
    cursor.execute("INSERT INTO ...")
    db.commit()
except Exception as e:
    db.rollback()
    raise
finally:
    cursor.close()
```

### Yeni Entity Ekleme

1. **Model Oluştur**: `models/EntityName.py`
2. **Repository Oluştur**: `repositories/entity_repo.py`
3. **Action Oluştur**: `actions/entity.py`
4. **Route Oluştur**: `routes/entity.py` (Blueprint)
5. **Template Oluştur**: `templates/entity/` klasörü
6. **Blueprint Kaydet**: `server.py` içinde

### Debugging

Debug endpoint'i mevcuttur:
```
GET /debug/user
```

Kullanıcı kimlik doğrulama durumunu kontrol eder.

---

## 📊 Performans Optimizasyonları

### Database Indexing
- Primary key'ler otomatik index'lenir
- Foreign key'ler için index önerilir
- Sık kullanılan filtreleme alanları için index eklenebilir

### Query Optimization
- JOIN kullanımı ile N+1 problem önlenir
- Pagination ile büyük veri setleri yönetilir
- Lazy loading yerine eager loading tercih edilir

### Caching (Gelecek Geliştirme)
- Redis ile session caching
- Query result caching
- Template fragment caching

---

## 🧪 Test

### Test Yapısı (Önerilen)

```
tests/
├── unit/
│   ├── test_models.py
│   ├── test_repositories.py
│   └── test_actions.py
├── integration/
│   ├── test_routes.py
│   └── test_auth.py
└── fixtures/
    └── sample_data.py
```

### Test Çalıştırma

```bash
pytest tests/
```

---

## 🐛 Bilinen Sorunlar ve Gelecek Geliştirmeler

### Bilinen Sorunlar
- Şu an için bilinen kritik sorun yok

### Gelecek Geliştirmeler
- [ ] CSRF koruması (Flask-WTF)
- [ ] Rate limiting
- [ ] Admin paneli
- [ ] Şifre sıfırlama
- [ ] Email doğrulama
- [ ] Logging sistemi
- [ ] Unit testler
- [ ] API dokümantasyonu (Swagger)
- [ ] Export/Import (CSV, JSON)
- [ ] Arama fonksiyonu
- [ ] Audit log

---

## 📝 Lisans

Bu proje eğitim amaçlı geliştirilmiştir.

---

## 👥 Katkıda Bulunanlar

- Proje geliştiricisi

---

## 📞 İletişim

Sorularınız için issue açabilirsiniz.

---

## 🙏 Teşekkürler

- Flask topluluğu
- PostgreSQL topluluğu
- Tüm açık kaynak kütüphane geliştiricileri

