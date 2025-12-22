# 🎮 Video Game Sales Management System

A modern, secure, and scalable video game sales data management system. Built with Flask and PostgreSQL, following RESTful architectural principles.

---

## 📋 Table of Contents

- [Features](#-features)
- [Technologies](#-technologies)
- [Project Architecture](#-project-architecture)
- [Installation](#-installation)
- [Usage](#-usage)
- [Database Schema](#-database-schema)
- [Security](#-security)
- [API Endpoints](#-api-endpoints)
- [Development](#-development)
- [Testing](#-testing)
- [Database Normalization](#-database-normalization)

---

## ✨ Features

### 🔐 Authentication and Authorization

- JWT (JSON Web Token) based authentication
- Secure password hashing (Werkzeug)
- Email and password validation
- Session management (cookie-based)
- Middleware for protected routes

### 📊 Data Management

- **Games**: Game information, genres, release years
- **Platforms**: Console platforms and manufacturer information
- **Publishers**: Game publishers and headquarters regions
- **Manufacturers**: Console manufacturers
- **Regions**: Geographic regions and currencies
- **Sales**: Regional and global sales data

### 🎯 Functionality

- CRUD operations (Create, Read, Update, Delete)
- Advanced filtering and sorting
- Pagination
- Dashboard with statistics
- Game duplication
- Automatic global sales calculation

### 🎨 User Interface

- Modern and responsive design
- Flash messages (success/error notifications)
- Dynamic form validation
- User-friendly navigation

---

## 🛠 Technologies

### Backend

- **Python 3.10+**: Programming language
- **Flask 3.1.2**: Web framework
- **PostgreSQL**: Relational database
- **psycopg2-binary 2.9.11**: PostgreSQL adapter (dbapi2-compatible)
- **PyJWT 2.10.1**: JWT token operations
- **Werkzeug 3.1.3**: Security and password hashing
- **python-dotenv 1.2.1**: Environment variable management

### Frontend

- **Jinja2 3.1.6**: Template engine
- **HTML5/CSS3**: Modern web standards
- **Vanilla JavaScript**: Client-side operations

### Security

- JWT token-based authentication
- Password hashing (bcrypt via Werkzeug)
- SQL injection protection (parameterized queries)
- XSS protection (Jinja2 auto-escaping)
- Sensitive information management via environment variables

### Testing

- **pytest 8.3.3**: Testing framework
- **pytest-cov 5.0.0**: Coverage reporting

---

## 🏗 Project Architecture

### Architectural Patterns

#### 1. **Repository Pattern**

Separates database access layer from business logic.

```
repositories/
├── game_repo.py          # Game database operations
├── sales_repo.py         # Sales database operations
├── platform_repo.py       # Platform database operations
├── publishers_repo.py     # Publisher database operations
├── manufacturer_repo.py   # Manufacturer database operations
├── regions_repo.py        # Region database operations
└── stats_repo.py          # Statistics queries
```

**Benefits:**

- Centralized database queries
- Separation of database access from business logic
- Testability
- Easy database migration in the future

#### 2. **Blueprint Pattern**

Modular route management with Flask blueprints.

```
routes/
├── auth.py           # Authentication routes
├── games.py          # Game routes
├── platforms.py      # Platform routes
├── publishers.py     # Publisher routes
├── manufacturers.py  # Manufacturer routes
├── regions.py        # Region routes
└── sales.py          # Sales routes
```

**Benefits:**

- Modularity and organization
- URL prefix management
- Reusability
- Easy maintenance

#### 3. **MVC-like Structure**

Layered architecture similar to Model-View-Controller.

```
models/          # Model Layer (Data models)
templates/       # View Layer (HTML templates)
routes/          # Controller Layer (HTTP requests)
actions/         # Business Logic Layer (Business logic)
repositories/    # Data Access Layer (Database access)
```

#### 4. **Separation of Concerns**

Each layer focuses on its own responsibility.

- **Models**: Data structures and domain models
- **Repositories**: Database queries
- **Actions**: Business logic and validation
- **Routes**: HTTP request management
- **Templates**: User interface

### Folder Structure

```
video-game-sales/
├── actions/              # Business logic layer
│   ├── auth.py          # Authentication operations
│   ├── games.py         # Game business logic
│   ├── platforms.py     # Platform business logic
│   ├── publishers.py    # Publisher business logic
│   ├── manufacturers.py # Manufacturer business logic
│   ├── regions.py       # Region business logic
│   └── sales.py         # Sales business logic
│
├── auth/                 # Authentication module
│   ├── jwt.py           # JWT token operations
│   └── middleware.py    # Authentication middleware
│
├── config/               # Configuration
│   └── db.py            # Database connection management
│
├── models/               # Data models
│   ├── Games.py         # Game model
│   ├── Sales.py         # Sales model
│   ├── platform.py      # Platform model
│   ├── Publishers.py    # Publisher model
│   ├── manufacturer.py  # Manufacturer model
│   └── Regions.py       # Region model
│
├── repositories/         # Data access layer
│   ├── game_repo.py     # Game repository
│   ├── sales_repo.py    # Sales repository
│   ├── platform_repo.py # Platform repository
│   ├── publishers_repo.py # Publisher repository
│   ├── manufacturer_repo.py # Manufacturer repository
│   ├── regions_repo.py  # Region repository
│   └── stats_repo.py   # Statistics repository
│
├── routes/               # Route handlers (Blueprints)
│   ├── auth.py          # Auth blueprint
│   ├── games.py         # Games blueprint
│   ├── platforms.py     # Platforms blueprint
│   ├── publishers.py    # Publishers blueprint
│   ├── manufacturers.py # Manufacturers blueprint
│   ├── regions.py       # Regions blueprint
│   └── sales.py         # Sales blueprint
│
├── scripts/              # Helper scripts
│   ├── init_db.py       # Database schema creation
│   ├── import_vgsales.py # CSV data import
│   └── scarpe_publisher.py # Web scraping script
│
├── static/               # Static files
│   ├── reset.css        # CSS reset
│   └── home_page.css    # Home page styles
│
├── templates/            # Jinja2 templates
│   ├── base.html        # Base template
│   ├── home_page.html   # Dashboard
│   ├── auth/            # Authentication templates
│   ├── games/           # Game templates
│   ├── platforms/       # Platform templates
│   ├── publishers/      # Publisher templates
│   ├── manufacturers/   # Manufacturer templates
│   ├── regions/         # Region templates
│   └── sales/           # Sales templates
│
├── tests/                # Test files
│   ├── __init__.py
│   ├── conftest.py      # Pytest fixtures and configuration
│   ├── test_validation.py # Validation function tests
│   ├── test_repositories.py # Repository function tests
│   ├── test_actions.py  # Action handler validation error tests
│   ├── test_actions_success.py # Action handler success tests
│   ├── test_routes.py   # Route handler tests
│   ├── test_auth.py     # Authentication validation tests
│   ├── test_auth_success.py # Authentication success tests
│   └── test_complex_queries.py # Complex query tests
│
├── utils/                # Utility functions
│   ├── __init__.py
│   └── validation.py   # Input validation functions
│
├── .env                  # Environment variables (gitignore)
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python dependencies
├── pytest.ini           # Pytest configuration
├── server.py            # Main application file
└── README.md            # This file
```

### Data Flow (Request Flow)

#### Example: Adding a New Game

```
1. User → GET /games/new
   ↓
2. Route (routes/games.py) → games_new()
   ↓
3. Template (templates/games/game_form.html) → Form render
   ↓
4. User → POST /games/action (form submit)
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

## 🚀 Installation

### Requirements

- Python 3.10 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd video-game-sales
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Database

Create a PostgreSQL database:

```sql
CREATE DATABASE video_game_sales;
```

### Step 5: Set Environment Variables

Create a `.env` file in the project root directory:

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

### Step 6: Create Database Schema

```bash
python scripts/init_db.py
```

### Step 7: (Optional) Load Sample Data

```bash
python scripts/import_vgsales.py
```

### Step 8: Start the Application

```bash
python server.py
```

The application will run at `http://localhost:8080`.

---

## 📖 Usage

### Creating First User

1. Navigate to `http://localhost:8080/register` in your browser
2. Enter username, email, and password
3. Password requirements:
   - Minimum 8 characters
   - At least one uppercase letter (A-Z)
   - At least one lowercase letter (a-z)
   - At least one digit (0-9)

### Logging In

1. Go to `http://localhost:8080/login`
2. Enter your email/username and password
3. After successful login, you will be redirected to the dashboard

### Main Features

#### Dashboard

- Total number of games
- Total global sales
- Top-selling platform
- Top 5 games
- Top 5 genres

#### Game Management

- Game list (filtering, sorting, pagination)
- Game details
- Add new game
- Edit game
- Delete game
- Duplicate game

#### Platform Management

- Platform list (filter by manufacturer)
- Platform details
- CRUD operations

#### Other Entities

- Similar CRUD operations for Publishers, Manufacturers, Regions, Sales

---

## 🗄 Database Schema

### Entity Relationships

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
│publisher_id │───┘
│publisher_   │
│  name       │
│founded_year │
│headquarters_│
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

### Foreign Key Relationships

- `games.platform_id` → `platforms.platform_id` (ON DELETE CASCADE)
- `games.publisher_id` → `publishers.publisher_id` (ON DELETE SET NULL)
- `sales.game_id` → `games.game_id` (ON DELETE CASCADE)
- `platforms.manufacturer_id` → `manufacturers.manufacturer_id` (ON DELETE SET NULL)
- `publishers.headquarters_region_id` → `regions.region_id` (ON DELETE SET NULL)
- `manufacturers.headquarters_region_id` → `regions.region_id` (ON DELETE SET NULL)

### Cascade Delete Strategy

- **Games → Sales**: When a game is deleted, sales records are automatically deleted
- **Platforms → Games**: When a platform is deleted, games are deleted
- **Other relationships**: SET NULL (data integrity is preserved)

---

## 🔐 Security

### Authentication

#### JWT Token Structure

```json
{
  "sub": "user_id",
  "username": "username",
  "is_admin": false,
  "iat": 1234567890,
  "exp": 1234601490
}
```

#### Token Management

- **Algorithm**: HS256
- **Storage**: HttpOnly cookie
- **Duration**: 12 hours (default, configurable via JWT_EXPIRE_HOURS)
- **Security**: SameSite=Lax, Secure flag (in production)

#### Middleware

- Token validation on every request
- Bypass for public routes
- Redirect to login if token is invalid
- Return to original page via `next` parameter

### Password Security

- **Hash Algorithm**: Werkzeug (bcrypt-based)
- **Requirements**:
  - Minimum 8 characters
  - Must contain uppercase/lowercase letters and digits
- **Storage**: Hashed in database

### Input Validation

#### Email Validation

- Format check with regex pattern
- Maximum 255 characters
- Valid email format check

#### Password Validation

- Minimum 8 characters
- Maximum 128 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit

#### Username Validation

- 3-30 characters
- Only alphanumeric and underscore
- Regex: `^[a-zA-Z0-9_]+$`

### SQL Injection Protection

- **Parameterized Queries**: All SQL queries use `%s` placeholders
- **Example**:
  ```python
  cursor.execute(
      "SELECT * FROM games WHERE game_id = %s",
      (game_id,)
  )
  ```

### XSS Protection

- Jinja2 automatic HTML escaping
- User inputs are automatically escaped in templates

### Environment Variables

Sensitive information is stored in `.env` file:

- Database credentials
- Secret keys
- JWT settings

---

## 📡 API Endpoints

### Public Endpoints

```
GET  /                    # Home page (dashboard)
GET  /login              # Login page
GET  /register           # Registration page
POST /auth/action        # Login/Register/Logout operations
GET  /healthcheck        # Health check
```

### Protected Endpoints

#### Games

```
GET    /games                    # Game list
GET    /games/<id>               # Game details
GET    /games/new                # New game form
GET    /games/<id>/edit          # Game edit form
POST   /games/action             # CREATE/UPDATE/DELETE/DUPLICATE
```

#### Platforms

```
GET    /platforms                 # Platform list
GET    /platforms/<id>           # Platform details
GET    /platforms/new            # New platform form
GET    /platforms/<id>/edit      # Platform edit form
POST   /platforms/action         # CRUD operations
```

#### Publishers, Manufacturers, Regions, Sales

Similar endpoint structure (based on entity name)

### Query Parameters

#### Filtering

- `platform_id`: Filter by platform
- `genre`: Filter by genre
- `manufacturer_id`: Filter by manufacturer
- `generation`: Filter by generation
- `headquarters_region_id`: Filter by region

#### Sorting

- `sort_by`: Sort field (e.g., `platform_name`, `release_year`)
- `sort_order`: Sort direction (`ASC` or `DESC`)

#### Pagination

- `page`: Page number (default: 1)

---

## 🛠 Development

### Code Standards

- **Python Version**: 3.10+
- **Naming Convention**:
  - Functions: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_SNAKE_CASE`

### Database Operations

#### Repository Pattern Usage

```python
# ✅ Correct: Using repository
from repositories.game_repo import get_game_by_id
game = get_game_by_id(game_id)

# ❌ Wrong: Direct database access
cursor.execute("SELECT * FROM games WHERE game_id = %s", (game_id,))
```

#### Transaction Management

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

### Adding New Entity

1. **Create Model**: `models/EntityName.py`
2. **Create Repository**: `repositories/entity_repo.py`
3. **Create Action**: `actions/entity.py`
4. **Create Route**: `routes/entity.py` (Blueprint)
5. **Create Template**: `templates/entity/` folder
6. **Register Blueprint**: In `server.py`

### Debugging

Debug endpoint available:

```
GET /debug/user
```

Checks user authentication status.

---

## 📊 Performance Optimizations

### Database Indexing

- Primary keys are automatically indexed
- Indexes recommended for foreign keys
- Indexes can be added for frequently filtered fields

### Query Optimization

- JOIN usage prevents N+1 problem
- Large datasets managed with pagination
- Eager loading preferred over lazy loading

### Caching (Future Development)

- Redis for session caching
- Query result caching
- Template fragment caching

---

## 🧪 Testing

### Test Structure

```
tests/
├── __init__.py
├── conftest.py              # Pytest fixtures and configuration
├── test_validation.py        # Validation function tests
├── test_repositories.py      # Repository function tests
├── test_actions.py          # Action handler validation error tests
├── test_actions_success.py  # Action handler success tests (CREATE/UPDATE/DELETE)
├── test_routes.py           # Route handler tests (GET endpoints)
├── test_auth.py             # Authentication validation tests
├── test_auth_success.py     # Authentication success tests (login/register)
└── test_complex_queries.py  # Complex query tests
```

### Running Tests

#### Run all tests:

```bash
pytest
```

#### Run specific test file:

```bash
pytest tests/test_validation.py
```

#### Run specific test function:

```bash
pytest tests/test_validation.py::TestGameValidation::test_validate_game_title_valid
```

#### Run with coverage:

```bash
pytest --cov=. --cov-report=html
```

#### Verbose mode:

```bash
pytest -v
```

### Test Categories

#### Unit Tests

- `test_validation.py` - Validation functions
- `test_actions.py` - Action handlers (validation error tests)
- `test_auth.py` - Authentication validation tests

#### Integration Tests

- `test_repositories.py` - Database repository functions (READ operations)
- `test_complex_queries.py` - Complex SQL queries (JOIN, GROUP BY, subquery)
- `test_routes.py` - Route handlers (GET endpoints)
- `test_actions_success.py` - Action handlers (successful CREATE/UPDATE/DELETE)
- `test_auth_success.py` - Authentication (successful login/register, JWT)

### Test Safety

**Test Categories:**

- ✅ **READ-only tests**: `test_repositories.py`, `test_complex_queries.py` - Only SELECT queries
- ✅ **Validation tests**: `test_validation.py`, `test_actions.py`, `test_auth.py` - No commits
- ⚠️ **Write tests**: `test_actions_success.py`, `test_auth_success.py` - Safe with transaction rollback
- ✅ **Route tests**: `test_routes.py` - Only GET requests, no database writes

**Write Test Safety:**

- `test_actions_success.py`: Action handlers run in transactions, rollback at test end
- `test_auth_success.py`: Test users are created and cleaned up after tests
- `conftest.py`'s `db_connection` fixture automatically performs rollback

**Notes:**

- Tests do not make permanent changes
- Tests use real database connection (TEST_DB_CONFIG in conftest.py)
- Each test should run independently (using fixtures)

### Requirements

Test frameworks:

- pytest==8.3.3
- pytest-cov==5.0.0 (for coverage)

---

## 📊 Database Normalization

### Normalization Status: **3NF (BCNF)**

**Overall Status:** ⭐⭐⭐⭐⭐ (5/5) - **EXCELLENT**

**General Assessment:**

- ✅ All tables are in **1NF and 2NF**
- ✅ **All tables are in 3NF** ✅
- ✅ **All tables are in BCNF** ✅
- ⚠️ **sales.global_sales** has redundancy (not a normalization violation, but can be improved)
- ⚠️ **games.genre** can optionally be normalized (current state is acceptable)

**3NF Compliance:**

- ✅ **All tables are in 3NF**
- ✅ No transitive dependencies
- ⚠️ `sales.global_sales` is a computed value, not a strict functional dependency
- However, it creates redundancy (update anomaly risk)

**Recommendation:**

- Use computed column for **sales.global_sales** (to remove redundancy)
- Normalize **games.genre** optionally (current state is acceptable)

**For Presentation:**

- ✅ Normalization level: **3NF (BCNF)**
- ✅ All tables are in 3NF and BCNF
- ✅ No normalization issues (only redundancy exists)
- ✅ Improvement suggestions can be mentioned (computed column)

---

## 🐛 Known Issues and Future Improvements

### Known Issues

- No known critical issues at this time

### Future Improvements

- [ ] CSRF protection (Flask-WTF)
- [ ] Rate limiting
- [ ] Admin panel
- [ ] Password reset
- [ ] Email verification
- [ ] Logging system
- [ ] API documentation (Swagger)
- [ ] Export/Import (CSV, JSON)
- [ ] Search functionality
- [ ] Audit log

---

## 📝 License

This project is developed for educational purposes.

---

## 👥 Contributors

- Project developers

---

## 📞 Contact

You can open an issue for questions.

---

## 🙏 Acknowledgments

- Flask community
- PostgreSQL community
- All open source library developers
