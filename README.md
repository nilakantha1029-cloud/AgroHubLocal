# 🌾 AgroHub

> **A full-stack agricultural marketplace** connecting Farmers, Customers, and Service Providers on one platform — enabling produce trading, equipment/vehicle/warehouse bookings, help & support, and admin management.

Built with **Python Flask + SQLite3 + Flask-Mail (Gmail SMTP) + Cloudinary**. Runs on any laptop or PC — **no external database server needed**.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Database Schema](#-database-schema)
- [Environment Variables (.env)](#-environment-variables-env)
- [How to Run Locally](#-how-to-run-locally)
- [Creating an Admin Account](#-creating-an-admin-account)
- [Sharing on Local Network](#-sharing-on-local-network)
- [Utility Scripts](#-utility-scripts)
- [API Endpoints Reference](#-api-endpoints-reference)
- [Email Notifications](#-email-notifications)
- [Troubleshooting](#-troubleshooting)
- [Security Notes](#-security-notes)

---

## ✨ Features

### 👨‍🌾 Farmer
- Create, edit, and delete **produce listings** (vegetables, grains, spices, fruits)
- Upload **multiple product images** to Cloudinary CDN
- Manage **incoming orders** — update status: pending → confirmed → shipped → delivered
- View **live APMC market prices** by category
- Access **agricultural tips**, buying guides, and blog posts
- Full **profile management** — farm details, Aadhaar, PAN info
- **In-app notifications** for every order and account event
- Raise **support tickets** with priority levels
- **Change password** via OTP email verification

### 🛒 Customer
- Browse the **produce marketplace** and view farmer listings
- **Add to cart**, adjust quantities, and place orders
- Save and manage **multiple delivery addresses**
- **Track order status** in real time
- Book **services** — vehicles, rental equipment, cold-storage warehouses
- View all **past orders and bookings** in one dashboard
- Receive email alerts for every order and booking update
- Raise support tickets and browse the FAQ

### 🔧 Service Provider
- List **vehicles** (truck, tractor, tempo, etc.) for hire
- List **rental equipment** (harvester, sprayer, etc.)
- List **warehouses / cold storage** with capacity and features
- Accept, reject, or complete **incoming booking requests**
- Automated email sent to customer when booking status changes
- Full **profile management** — DL number, vehicle reg, insurance details

### 🛡️ Admin Panel (`/admin`)
- Secure admin login (separate from regular user accounts)
- View, edit, and delete **all users** across all roles
- Create new user accounts directly
- Manage all **product and service listings** (delete any listing)
- View and track **all orders** across the platform
- View, reply to, and close **support tickets**
- View and manage **contact form messages**
- **Broadcast emails** to all registered users
- Manage **FAQ entries** (add, edit, delete)
- Set and update **APMC market prices** shown on all dashboards
- View platform **landing page statistics**

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Web Framework | Flask 2.3.3 |
| Database | **SQLite3** (built into Python — zero setup) |
| DB Access | Raw `sqlite3` with `sqlite3.Row` (dict-like rows) |
| Authentication | `bcrypt` hashing + Flask server-side `session` |
| Email | **Flask-Mail** via **Gmail SMTP** |
| Image Uploads | **Cloudinary** CDN |
| Password Reset Tokens | `itsdangerous` URLSafeTimedSerializer (1 hr expiry) |
| OTP (Signup) | In-memory Python `dict` with 5-minute expiry |
| Cross-Origin | Flask-CORS |
| Config Management | `python-dotenv` reading `.env` file |
| Frontend | Vanilla HTML5 + CSS3 + JavaScript (no framework) |

---

## 📁 Project Structure

```
AgroHub/
│
├── app.py                         ← Main Flask app — all routes, API endpoints, logic
├── database.py                    ← SQLite3 connection + table creation (init_db)
├── email_service.py               ← All Flask-Mail send_* functions
├── create_admin.py                ← CLI script to create an admin account
├── view_db.py                     ← CLI script to inspect the database in terminal
├── requirements.txt               ← Python package list
├── .env                           ← 🔑 Your config file (secrets & credentials)
├── agrohub.db                     ← SQLite database file (auto-created on first run)
│
├── static/
│   ├── Assets/                    ← Static images for the site
│   │   ├── First.jpg              ← Landing page hero image
│   │   ├── signup_bg.jpg          ← Signup page background
│   │   ├── Digital_MarketPlace.png
│   │   ├── Equipment.png
│   │   ├── Farmer_Dashboard.png
│   │   ├── Rental_Storage.png
│   │   └── SignUp_HomePage.png
│   │
│   ├── landing.css / landing.js
│   ├── login.css / login.js
│   ├── signup.css / signup.js
│   ├── dashboard_farmer.css / dashboard_farmer.js
│   ├── dashboard_customer.css / dashboard_customer.js
│   ├── dashboard_service_provider.css / dashboard_service_provider.js
│   ├── admin.js / admincss.css
│   ├── sell_my_goods.css / sell_my_goods.js
│   ├── book_vehicle.css / book_vehicle.js
│   ├── book_warehouse.css / book_warehouse.js
│   ├── rent_equipment.css / rent_equipment.js
│   ├── customer_orders.css / customer_orders.js
│   ├── farmer_orders.css / farmer_orders.js
│   ├── profile.css / profile.js
│   ├── customer_profile.css / customer_profile.js
│   ├── service_profile.css / service_profile.js
│   ├── help_support.css / help_support.js
│   ├── customer_helpandsupport.css / customer_helpandsupport.js
│   ├── service_help_support.css / service_help_support.js
│   ├── agri_tips.css / agri_tips.js
│   ├── buying_tips.css
│   ├── blog.css
│   └── terms.css
│
└── templates/
    ├── landing.html               ← Public homepage
    ├── login.html                 ← Login (all roles)
    ├── signup.html                ← Registration
    ├── reset_password.html        ← Password reset via emailed link
    ├── terms.html                 ← Terms & conditions
    ├── blog.html                  ← Blog / news
    ├── agri_tips.html             ← Agricultural tips
    ├── buying_tips.html           ← Buying guides
    ├── dashboard_farmer.html      ← Farmer dashboard
    ├── dashboard_customer.html    ← Customer dashboard
    ├── dashboard_service_provider.html
    ├── admin_dashboard.html       ← Admin control panel
    ├── sell_my_goods.html         ← Farmer: create/manage listings
    ├── profile.html               ← Farmer profile
    ├── customer_profile.html      ← Customer profile
    ├── service_profile.html       ← Service provider profile
    ├── customer_orders.html       ← Customer: order history
    ├── farmer_orders.html         ← Farmer: incoming orders
    ├── book_vehicle.html          ← Book a transport vehicle
    ├── rent_equipment.html        ← Rent farm equipment
    ├── book_warehouse.html        ← Book warehouse / cold storage
    ├── help_support.html          ← Farmer help & support
    ├── customer_helpandsupport.html
    └── service_help_support.html
```

---

## 🗄 Database Schema

All 13 tables are created automatically on first run by `init_db()` in `database.py`. The file `agrohub.db` is created in the same folder as `app.py`.

| Table | Purpose |
|---|---|
| `users` | All registered users (farmers, customers, service providers) |
| `admin_users` | Admin accounts — separate from regular users |
| `listings` | Produce listings posted by farmers |
| `cart_items` | Items currently in a customer's cart |
| `orders` | Purchase orders (customer → farmer) |
| `notifications` | In-app notification messages per user |
| `support_tickets` | Help & support tickets raised by users |
| `faq` | FAQ entries managed by admin |
| `service_listings` | Vehicle / equipment / warehouse listings |
| `service_bookings` | Customer bookings for services |
| `market_prices` | APMC market price data (stored as JSON), set by admin |
| `user_addresses` | Saved delivery addresses per customer |
| `contact_messages` | Contact form submissions from the landing page |

> **OTP Note**: Signup OTPs are kept in a Python `dict` called `_otp_store` in `app.py` — they are **not** written to the database. They expire after **5 minutes**. Restarting the app clears any pending OTPs.

---

## ⚙️ Environment Variables (`.env`)

Create a file named `.env` in the project root (same folder as `app.py`). Below is the **complete reference** with explanations for every key — what the default is, and what you must set manually.

```dotenv
# ════════════════════════════════════════════════════════════════════
#  AgroHub — .env Configuration File
#  Place this file in the same folder as app.py
#  Lines starting with # are comments — they are ignored by the app
# ════════════════════════════════════════════════════════════════════


# ─── Flask Secret Keys ───────────────────────────────────────────────────────
#
# These are used to:
#   - Sign and verify Flask session cookies (keeps users logged in)
#   - Sign password-reset email tokens (itsdangerous)
#
# ✏️  MUST SET MANUALLY — replace with your own long random strings.
#     Generate safe values with:
#       python -c "import secrets; print(secrets.token_hex(32))"
#     Run it twice to get two different values.
#
# ⚠️  Never use the example values below in production.
# ⚠️  Never share or commit these to Git.
#
SECRET_KEY=replace-with-a-long-random-string-here
agriconnect_secret=replace-with-a-different-random-string-here


# ─── Cloudinary (Image Uploads) ──────────────────────────────────────────────
#
# AgroHub uses Cloudinary to store and serve product/profile images.
# Without this, image uploads will fail (listings and profiles can't have photos).
#
# How to get these:
#   1. Sign up free at https://cloudinary.com/
#   2. Open your Cloudinary Dashboard
#   3. Copy Cloud Name, API Key, and API Secret from the top section
#
# ✏️  MUST SET MANUALLY — all three values.
#
CLOUDINARY_CLOUD_NAME=your_cloud_name_here
CLOUDINARY_API_KEY=your_api_key_here
CLOUDINARY_API_SECRET=your_api_secret_here


# ─── Flask-Mail — Gmail SMTP ─────────────────────────────────────────────────
#
# AgroHub uses Gmail SMTP (via Flask-Mail) to send all emails:
#   signup OTP, welcome, password reset, order updates, booking alerts,
#   support ticket replies, and admin broadcasts.
#
# --- SERVER SETTINGS (leave these exactly as shown) ---
#
# ✅ DEFAULT — Do NOT change. These are the correct values for Gmail SMTP.
#
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USE_SSL=false
#
# --- YOUR GMAIL CREDENTIALS (set these manually) ---
#
# ✏️  MUST SET MANUALLY — your Gmail address.
MAIL_USERNAME=your_gmail_address@gmail.com
#
# ✏️  MUST SET MANUALLY — a Gmail App Password (NOT your regular Gmail password).
#
#     How to create a Gmail App Password:
#       Step 1: Go to https://myaccount.google.com/security
#       Step 2: Enable "2-Step Verification" (required — App Passwords won't appear without it)
#       Step 3: Search for "App passwords" on that page
#       Step 4: Select app: Mail, device: Other → name it "AgroHub"
#       Step 5: Copy the 16-character password shown (e.g. "abcd efgh ijkl mnop")
#       Step 6: Paste it below — spaces are fine, keep them as-is
#
MAIL_PASSWORD=your 16 character app password here
#
# ✏️  MUST SET MANUALLY — set this to the same value as MAIL_USERNAME.
MAIL_DEFAULT_SENDER=your_gmail_address@gmail.com


# ─── Admin Alert Email ────────────────────────────────────────────────────────
#
# This email address receives admin-level alerts:
#   - New support ticket raised by a user
#   - New contact form message submitted
#
# ✏️  MUST SET MANUALLY — can be the same as MAIL_USERNAME or a different inbox.
#
ADMIN_EMAIL=your_admin_alert_email@gmail.com


# ─── App Base URL ────────────────────────────────────────────────────────────
#
# Used as the base URL in password-reset emails.
# Example reset link: http://127.0.0.1:5000/reset-password?token=...
#
# ✅ DEFAULT — Leave as-is for local development:
APP_BASE_URL=http://127.0.0.1:5000
#
# ✏️  CHANGE THIS if you are sharing on a local network or deploying:
#   - Local network sharing:  APP_BASE_URL=http://192.168.1.100:5000
#     (replace 192.168.1.100 with your actual local IP — see "Sharing on Local Network")
#   - Production/hosting:     APP_BASE_URL=https://your-domain.com
```

### Summary Table — At a Glance

| Variable | Do I need to change it? | What to set |
|---|---|---|
| `SECRET_KEY` | ✏️ **Yes — required** | Any long random string (30+ chars) |
| `agriconnect_secret` | ✏️ **Yes — required** | A different long random string |
| `CLOUDINARY_CLOUD_NAME` | ✏️ **Yes — required** | From Cloudinary dashboard |
| `CLOUDINARY_API_KEY` | ✏️ **Yes — required** | From Cloudinary dashboard |
| `CLOUDINARY_API_SECRET` | ✏️ **Yes — required** | From Cloudinary dashboard |
| `MAIL_SERVER` | ✅ **No — leave as-is** | `smtp.gmail.com` |
| `MAIL_PORT` | ✅ **No — leave as-is** | `587` |
| `MAIL_USE_TLS` | ✅ **No — leave as-is** | `true` |
| `MAIL_USE_SSL` | ✅ **No — leave as-is** | `false` |
| `MAIL_USERNAME` | ✏️ **Yes — required** | Your Gmail address |
| `MAIL_PASSWORD` | ✏️ **Yes — required** | Gmail **App Password** (16 chars) |
| `MAIL_DEFAULT_SENDER` | ✏️ **Yes — required** | Same as `MAIL_USERNAME` |
| `ADMIN_EMAIL` | ✏️ **Yes — required** | Email for admin alerts |
| `APP_BASE_URL` | ✅ Leave for local / ✏️ Change for network or production | URL where app is accessible |

---

## 🚀 How to Run Locally

### Prerequisites

Before you start, make sure you have:

- **Python 3.9 or higher** installed
  - Download: https://python.org
  - During Windows install: check ✅ **"Add Python to PATH"**
  - Verify: open terminal and run `python --version`
- A **Gmail account** with 2-Step Verification enabled
- A **Cloudinary account** (free at https://cloudinary.com)

---

### Step 1 — Get the Project

```bash
# If using Git:
git clone <your-repo-url>
cd AgroHub

# Or unzip the downloaded folder and open a terminal inside it
```

---

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows — Command Prompt:
venv\Scripts\activate

# Windows — PowerShell:
venv\Scripts\Activate.ps1

# macOS / Linux:
source venv/bin/activate
```

You'll see `(venv)` at the start of your terminal prompt when it's active. Always activate the venv before running the app.

---

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

This installs: Flask, Flask-CORS, Flask-Mail, bcrypt, python-dotenv, Werkzeug, itsdangerous, cloudinary.

---

### Step 4 — Create and Fill Your `.env` File

Create a new file called `.env` in the project root folder (same folder as `app.py`):

```dotenv
SECRET_KEY=my-super-secret-key-abc123xyz789
agriconnect_secret=another-secret-key-def456uvw321

CLOUDINARY_CLOUD_NAME=mycloudname
CLOUDINARY_API_KEY=123456789012345
CLOUDINARY_API_SECRET=AbCdEfGhIjKlMnOpQrStUvWxYz

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USE_SSL=false
MAIL_USERNAME=myemail@gmail.com
MAIL_PASSWORD=abcd efgh ijkl mnop
MAIL_DEFAULT_SENDER=myemail@gmail.com

ADMIN_EMAIL=myemail@gmail.com

APP_BASE_URL=http://127.0.0.1:5000
```

Replace all placeholder values with your real credentials. See the [Environment Variables](#-environment-variables-env) section above for detailed instructions on getting each value.

---

### Step 5 — Run the App

```bash
python app.py
```

On first run you will see:

```
✅ SQLite database initialized: /path/to/AgroHub/agrohub.db
 * Running on http://0.0.0.0:5000
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

The database file (`agrohub.db`) is created automatically — no manual database setup required.

---

### Step 6 — Open in Browser

```
http://127.0.0.1:5000
```

The app is fully running. ✅

---

## 🔐 Creating an Admin Account

The admin panel at `/admin` requires a dedicated admin account. After running the app at least once (so the database is created), run:

```bash
python create_admin.py
```

Follow the prompts:

```
🔐 AgroHub — Create Admin Account
────────────────────────────────────────
Admin Name     : Admin
Admin Email    : admin@example.com
Admin Password : StrongPass@123

✅ Admin account created successfully!
   Email    : admin@example.com
   Login at : http://127.0.0.1:5000/admin
```

Then visit `http://127.0.0.1:5000/admin` and log in with those credentials.

> ⚠️ `create_admin.py` will fail with `❌ agrohub.db not found` if the app has never been started. Run `python app.py` first (you can stop it after the DB is created), then run `create_admin.py`.

---

## 🌐 Sharing on Local Network

To let others on the **same WiFi** access your app:

**Step 1 — Find your local IP:**

```bash
# Windows:
ipconfig
# Look for "IPv4 Address" under your WiFi adapter, e.g. 192.168.1.105

# macOS:
ifconfig | grep "inet "

# Linux:
ip addr | grep "inet "
```

**Step 2 — Update `APP_BASE_URL` in `.env`:**

```dotenv
APP_BASE_URL=http://192.168.1.105:5000
```

(This keeps password-reset email links working correctly.)

**Step 3 — Start the app normally:**

```bash
python app.py
```

The app already listens on `0.0.0.0` (all network interfaces) — no other changes needed.

**Step 4 — Share the link:**

```
http://192.168.1.105:5000
```

Anyone on the same WiFi can now open this in their browser.

> ⚠️ This only works on the **same local network**. For internet access, you would need hosting/deployment.

---

## 🛠 Utility Scripts

### `view_db.py` — Terminal Database Viewer

Displays a formatted summary of all users, admin accounts, and row counts for every table:

```bash
python view_db.py
```

Sample output:

```
════════════════════════════════════════════════════════════════════════════════
  🌾  AgroHub — Database Viewer
════════════════════════════════════════════════════════════════════════════════

📋 USERS TABLE  (3 records)
────────────────────────────────────────────────────────────────────────────────
  ID    ROLE               NAME                      EMAIL                    JOINED
  1     farmer             Ravi Kumar                ravi@example.com         2026-04-21
  2     customer           Priya Sharma              priya@example.com        2026-04-22
  3     service_provider   Ajay Transport            ajay@example.com         2026-04-23

📊 DATABASE SUMMARY
────────────────────────────────────────────────────────────────────────────────
  Total registered users              3  ███
  Admin accounts                      1  █
  Product listings                    5  █████
  Orders placed                       2  ██
  Service listings                    4  ████
  Service bookings                    1  █
  Support tickets                     2  ██
  ...

👥 USERS BY ROLE
────────────────────────────────────────────────────────────────────────────────
  farmer               2  ██
  customer             1  █
```

### `create_admin.py` — Admin Account Creator

Creates a new admin user in `admin_users` table. Must be run **after** the app has started at least once.

```bash
python create_admin.py
```

### `database.py` — Standalone DB Init

Run directly to re-initialize all tables (safe — uses `CREATE TABLE IF NOT EXISTS`, won't delete existing data):

```bash
python database.py
```

---

## 📡 API Endpoints Reference

All responses are JSON. Protected endpoints require an active session (user must be logged in).

### 🔑 Authentication

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `POST` | `/api/signup/send-otp` | Send OTP to email before signup | No |
| `POST` | `/api/signup/verify-otp` | Verify OTP and complete signup | No |
| `POST` | `/api/signup/resend-otp` | Resend OTP to same email | No |
| `POST` | `/api/login` | Login — sets session | No |
| `GET` | `/api/logout` | Logout — clears session | Yes |
| `GET` | `/api/validate-session` | Check if session is still active | Yes |
| `GET` | `/api/user` | Get current logged-in user data | Yes |
| `POST` | `/api/forgot-password` | Send password-reset link to email | No |
| `POST` | `/api/reset-password` | Reset password using token from email | No |
| `POST` | `/api/send-password-otp` | Send OTP before changing password | Yes |
| `POST` | `/api/change-password` | Change password (after OTP verified) | Yes |
| `DELETE` | `/api/account` | Permanently delete own account | Yes |

### 👤 Profile & Addresses

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/profile` | Get own profile | Yes |
| `PUT` | `/api/profile` | Update own profile / upload image | Yes |
| `GET` | `/api/addresses` | List saved delivery addresses | Yes |
| `POST` | `/api/addresses` | Add new delivery address | Yes |
| `PUT` | `/api/addresses/<id>/default` | Set an address as default | Yes |
| `DELETE` | `/api/addresses/<id>` | Delete an address | Yes |

### 🌾 Listings & Marketplace

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/market-listings` | All active produce listings (public) | No |
| `GET` | `/api/market-prices` | Current APMC market prices | No |
| `GET` | `/api/farmers` | List of all farmers on the platform | No |
| `GET` | `/api/landing-stats` | Platform stats for landing page | No |
| `POST` | `/api/listings` | Create a produce listing | Farmer |
| `GET` | `/api/listings` | Own listings | Farmer |
| `PUT` | `/api/listings/<id>` | Edit own listing | Farmer |
| `DELETE` | `/api/listings/<id>` | Delete own listing | Farmer |
| `POST` | `/api/upload-image` | Upload image to Cloudinary | Yes |

### 🛒 Cart & Orders

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/cart` | View cart | Customer |
| `POST` | `/api/cart` | Add item to cart | Customer |
| `PUT` | `/api/cart/<id>` | Update cart item quantity | Customer |
| `DELETE` | `/api/cart/clear` | Clear entire cart | Customer |
| `POST` | `/api/orders` | Place an order from cart | Customer |
| `GET` | `/api/orders/customer` | Customer's order history | Customer |
| `GET` | `/api/orders/farmer` | Farmer's incoming orders | Farmer |
| `PUT` | `/api/orders/<id>/status` | Update order status | Farmer |

### 🔧 Services

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/service-listings/public` | All available services (public) | No |
| `POST` | `/api/service-listings` | Create a service listing | Service Provider |
| `GET` | `/api/service-listings` | Own service listings | Service Provider |
| `PUT` | `/api/service-listings/<id>` | Edit own service listing | Service Provider |
| `DELETE` | `/api/service-listings/<id>` | Delete own service listing | Service Provider |
| `GET` | `/api/service-bookings` | Provider's incoming bookings | Service Provider |
| `PUT` | `/api/service-bookings/<id>/status` | Update booking status | Service Provider |
| `POST` | `/api/service-bookings` | Book a service | Customer |
| `GET` | `/api/my-service-bookings` | Customer's own bookings | Customer |

### 🔔 Notifications

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/notifications` | All notifications for user | Yes |
| `GET` | `/api/notifications/unread-count` | Count of unread notifications | Yes |
| `POST` | `/api/notifications/mark-read` | Mark notifications as read | Yes |

### 🎧 Support & FAQ

| Method | Endpoint | Description | Login Required |
|---|---|---|---|
| `GET` | `/api/support/faq` | Get FAQ list | Yes |
| `GET` | `/api/support/tickets` | Own support tickets | Yes |
| `POST` | `/api/support/tickets` | Raise a new ticket | Yes |
| `POST` | `/api/contact` | Submit the contact form | No |

### 🛡️ Admin

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/admin/login` | Admin login |
| `GET` | `/api/admin/users` | All users |
| `PUT` | `/api/admin/users/<id>` | Edit a user |
| `DELETE` | `/api/admin/users/<id>` | Delete a user |
| `POST` | `/api/admin/create-user` | Create a new user |
| `GET` | `/api/admin/listings` | All produce listings |
| `DELETE` | `/api/admin/listings/<id>` | Delete any listing |
| `GET` | `/api/admin/orders` | All orders |
| `GET` | `/api/admin/tickets` | All support tickets |
| `PUT` | `/api/admin/tickets/<id>` | Reply to / update a ticket |
| `GET` | `/api/admin/faqs` | All FAQ entries |
| `POST` | `/api/admin/faqs` | Add a new FAQ |
| `PUT` | `/api/admin/faqs/<id>` | Edit a FAQ |
| `DELETE` | `/api/admin/faqs/<id>` | Delete a FAQ |
| `POST` | `/api/admin/broadcast` | Send broadcast email to all users |
| `GET` | `/api/admin/market-prices` | Get market prices |
| `POST` | `/api/admin/market-prices` | Update market prices |
| `GET` | `/api/admin/contacts` | All contact form messages |
| `PUT` | `/api/admin/contacts/<id>/read` | Mark contact as read |
| `DELETE` | `/api/admin/contacts/<id>` | Delete contact message |

---

## ✉️ Email Notifications

AgroHub sends automated HTML emails via **Flask-Mail + Gmail SMTP**. Emails are sent in a separate thread so they never slow down the API response.

| Trigger | Recipient |
|---|---|
| Signup OTP | New user (5-minute expiry code) |
| Welcome | New user (after OTP verified and account created) |
| Forgot password reset link | User who requested it (1-hour token) |
| Password changed confirmation | User who changed it |
| New order placed | Farmer (alert with order details) |
| Order status updated | Customer (when farmer changes status) |
| New service booking | Service provider (booking request details) |
| Booking status updated | Customer (accepted / rejected / completed) |
| Support ticket created | Admin (new ticket alert) |
| Admin replied to ticket | User who raised the ticket |
| Profile updated | User (confirmation) |
| Admin edited user | Affected user |
| Admin deleted user | Affected user |
| Admin broadcast | All registered users |
| Admin deleted a listing | Listing owner |
| Contact form submitted | Submitter (confirmation) + Admin (alert) |

---

## 🐛 Troubleshooting

| Problem | Likely Cause | Solution |
|---|---|---|
| `ModuleNotFoundError` on `python app.py` | Virtual env not activated or packages not installed | Run `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux), then `pip install -r requirements.txt` |
| `❌ agrohub.db not found` when running `create_admin.py` | App has never been started | Run `python app.py` first (even briefly), then run `create_admin.py` |
| Emails not sending at all | Wrong Gmail credentials | Confirm `MAIL_USERNAME` is your Gmail address and `MAIL_PASSWORD` is a **16-char App Password**, not your regular Gmail password |
| Gmail App Password option missing | 2-Step Verification not enabled | Go to https://myaccount.google.com/security → enable 2-Step Verification first |
| Images not uploading | Wrong Cloudinary credentials | Double-check `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` in `.env` |
| Password reset link in email goes to wrong address | `APP_BASE_URL` is wrong | Update `APP_BASE_URL` in `.env` to match where you're running the app |
| `Address already in use` (port 5000) | Another process is using port 5000 | Kill the other process, or change port in `app.py`: `app.run(port=5001)` |
| Can't log in to `/admin` | No admin account created | Run `python create_admin.py` |
| OTP expired during signup | Took more than 5 minutes | Click "Resend OTP" — they expire after 5 minutes by design |
| `cloudinary.exceptions.AuthorizationRequired` | Missing Cloudinary keys | Make sure all 3 Cloudinary values are set in `.env` |
| Signup fails with "Email already registered" | Email is already in `users` table | Use a different email or log in with the existing account |
| App starts but pages look unstyled | CSS files not found | Make sure you're running from inside the `AgroHub/` folder where `static/` exists |

---

## 🔒 Security Notes

- **Add `.env` to `.gitignore`** — it contains secrets. Never commit it to version control:
  ```
  # .gitignore
  .env
  agrohub.db
  venv/
  __pycache__/
  *.pyc
  ```
- `SECRET_KEY` and `agriconnect_secret` should be **different** long random strings.
- `MAIL_PASSWORD` must be a **Gmail App Password** — never use your real Gmail password.
- **Reset the database** (wipe all data and start fresh): delete `agrohub.db` and restart `python app.py`. A clean database is recreated automatically.
- Session cookies use `SameSite=Lax; Secure=False` — correct for local HTTP. If you deploy to HTTPS, change `SESSION_COOKIE_SECURE=True` in `app.py`.

---

## 📦 Dependencies

```
Flask==2.3.3          # Web framework and routing
Flask-CORS==4.0.0     # Allow cross-origin requests (for JS fetch calls)
Flask-Mail==0.10.0    # Send emails via Gmail SMTP
bcrypt==4.0.1         # Secure password hashing (never stores plain passwords)
python-dotenv==1.0.0  # Load variables from .env file
Werkzeug==2.3.7       # Flask dependency (request handling, security utils)
itsdangerous==2.2.0   # Sign/verify password-reset tokens safely
cloudinary==1.36.0    # Upload and serve images via Cloudinary CDN
```

> **SQLite3** is part of Python's standard library — no separate installation needed.

---

## 👨‍💻 Developed By

AgroHub was developed as a major academic project.
All rights reserved by the authors.