# 🎂 Mom & Me — Cake Studio Website

A beautiful, fully responsive website for Mom & Me Cake Studio with:
- Cake menu with prices
- Cake making classes section
- Contact form that emails you + saves to CSV
- WhatsApp floating button
- Mobile-friendly design

---

## 📁 Project Files

```
mom-and-me/
├── index.html        ← Full website (frontend)
├── main.py           ← FastAPI backend (email + CSV)
├── requirements.txt  ← Python dependencies
├── contacts.csv      ← Auto-created when first form is submitted
└── README.md
```

---

## 🚀 How to Run

### Step 1 — Install Python dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Get a Gmail App Password
1. Go to https://myaccount.google.com → **Security**
2. Enable **2-Step Verification** (required)
3. Search for **"App Passwords"** → Select app: **Mail**
4. Click **Generate** → Copy the 16-character password

### Step 3 — Configure main.py
Open `main.py` and update these 3 lines:
```python
GMAIL_USER     = "your_email@gmail.com"     # Your Gmail
GMAIL_APP_PASS = "xxxx xxxx xxxx xxxx"      # 16-char App Password
RECEIVER_EMAIL = "your_email@gmail.com"     # Where orders are sent
```

Also update your phone number in `index.html`:
- WhatsApp button link: `wa.me/91XXXXXXXXXX`
- Contact info section: `+91 XXXXX XXXXX`

### Step 4 — Start the server
```bash
uvicorn main:app --reload --port 8000
```

### Step 5 — Open in browser
Visit: **http://localhost:8000**

---

## 🌐 Deploy Online (Free Options)

### Option A — Railway (easiest)
1. Push files to GitHub
2. Go to https://railway.app → New Project → Deploy from GitHub
3. Set environment variables for Gmail credentials
4. Done! You get a public URL

### Option B — Render
1. Push to GitHub
2. Go to https://render.com → New Web Service
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

---

## 📧 What Happens When Someone Submits the Form

1. ✅ Entry saved to `contacts.csv` (backup)
2. ✅ Beautiful HTML email sent to your Gmail inbox
3. ✅ Customer sees a success message

---

## 🛠 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Serves the website |
| POST | `/contact` | Handles form submission |
| GET | `/submissions` | View all submissions as JSON |

---

## ✏️ Customising

**Change cake prices / names:** Edit the cake cards in `index.html` (search for `cake-card`)

**Change class prices / names:** Edit the class cards in `index.html` (search for `class-card`)

**Change WhatsApp number:** Find `wa.me/919876543210` in `index.html` and replace with your number

**Change contact info:** Find `info-item` entries in `index.html`
