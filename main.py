"""
Mom & Me Cake Studio — FastAPI Backend
=======================================
Handles:
  - Serving the frontend (index.html)
  - POST /contact  →  sends HTML email + saves to contacts.csv

Setup:
  1. pip install fastapi uvicorn[standard]
  2. Fill in GMAIL_USER, GMAIL_APP_PASS, RECEIVER_EMAIL below
  3. uvicorn main:app --reload --port 8000
  4. Open http://localhost:8000
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import csv
import os
from datetime import datetime

# ─────────────────────────── App setup ────────────────────────────────────────
app = FastAPI(title="Mom & Me Cake Studio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────── ⚙️  CONFIG — EDIT THESE ──────────────────────────────
GMAIL_USER     = "gharat.yogesh111@gmail.com"     # Your Gmail address
GMAIL_APP_PASS = "gpaz frdg ymqe cvhu"      # 16-char Gmail App Password
RECEIVER_EMAIL = "gharat.yogesh111@gmail.com"     # Where order emails are sent
CSV_FILE       = "contacts.csv"             # CSV backup file path
# ──────────────────────────────────────────────────────────────────────────────


# ─────────────────────────── Data model ───────────────────────────────────────
class ContactForm(BaseModel):
    name: str
    email: str
    phone: str
    cake: str
    message: str


# ─────────────────────────── Helpers ──────────────────────────────────────────
def save_to_csv(data: ContactForm) -> None:
    """Append submission to contacts.csv (creates file + header if new)."""
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["timestamp", "name", "email", "phone", "cake", "message"]
        )
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "name":      data.name,
            "email":     data.email,
            "phone":     data.phone,
            "cake":      data.cake,
            "message":   data.message,
        })


def send_email(data: ContactForm) -> None:
    """Send a formatted HTML email notification for every new submission."""
    # Detect if this is a class booking or cake order
    is_class = "class" in data.cake.lower() or any(
        kw in data.cake.lower()
        for kw in ["baking basics", "fondant", "wedding cake", "cupcake workshop",
                   "junior baker", "private group"]
    )
    subject_emoji = "🎓" if is_class else "🎂"
    inquiry_type  = "Class Booking" if is_class else "Cake Order"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"{subject_emoji} New {inquiry_type} from {data.name} — Mom & Me"
    msg["From"]    = GMAIL_USER
    msg["To"]      = RECEIVER_EMAIL

    html_body = f"""
    <html>
    <body style="margin:0;padding:0;background:#fff5f7;font-family:Georgia,serif;">
      <div style="max-width:580px;margin:40px auto;background:#fff;border-radius:20px;
                  overflow:hidden;box-shadow:0 8px 40px rgba(201,64,112,.12);">

        <!-- Header -->
        <div style="background:linear-gradient(135deg,#c94070,#a83360);padding:32px;text-align:center;">
          <p style="margin:0;font-size:2.5rem;">{subject_emoji}</p>
          <h1 style="margin:8px 0 0;color:#fff;font-size:1.4rem;font-weight:normal;letter-spacing:.02em;">
            New {inquiry_type} Inquiry
          </h1>
        </div>

        <!-- Body -->
        <div style="padding:32px;">
          <table style="width:100%;border-collapse:collapse;">
            <tr>
              <td style="padding:10px 0;color:#aaa;font-size:.85rem;width:120px;
                         text-transform:uppercase;letter-spacing:.06em;">Name</td>
              <td style="padding:10px 0;font-weight:bold;font-size:1rem;">{data.name}</td>
            </tr>
            <tr style="border-top:1px solid #fde8ee;">
              <td style="padding:10px 0;color:#aaa;font-size:.85rem;
                         text-transform:uppercase;letter-spacing:.06em;">Email</td>
              <td style="padding:10px 0;"><a href="mailto:{data.email}"
                  style="color:#c94070;text-decoration:none;">{data.email}</a></td>
            </tr>
            <tr style="border-top:1px solid #fde8ee;">
              <td style="padding:10px 0;color:#aaa;font-size:.85rem;
                         text-transform:uppercase;letter-spacing:.06em;">Phone</td>
              <td style="padding:10px 0;">{data.phone}</td>
            </tr>
            <tr style="border-top:1px solid #fde8ee;">
              <td style="padding:10px 0;color:#aaa;font-size:.85rem;
                         text-transform:uppercase;letter-spacing:.06em;">Selection</td>
              <td style="padding:10px 0;">
                <span style="background:#fff5f7;color:#c94070;font-weight:bold;
                             padding:4px 14px;border-radius:50px;font-size:.95rem;">
                  {data.cake}
                </span>
              </td>
            </tr>
            <tr style="border-top:1px solid #fde8ee;">
              <td style="padding:10px 0;color:#aaa;font-size:.85rem;vertical-align:top;
                         text-transform:uppercase;letter-spacing:.06em;">Message</td>
              <td style="padding:10px 0;line-height:1.7;color:#555;">
                {data.message if data.message else '<em style="color:#aaa">No message provided</em>'}
              </td>
            </tr>
          </table>
        </div>

        <!-- Footer -->
        <div style="background:#fff5f7;padding:20px 32px;text-align:center;">
          <p style="margin:0;color:#aaa;font-size:.8rem;">
            Received on {datetime.now().strftime("%d %B %Y at %I:%M %p")} · Mom &amp; Me Cake Studio
          </p>
        </div>
      </div>
    </body>
    </html>
    """

    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(GMAIL_USER, GMAIL_APP_PASS)
        server.sendmail(GMAIL_USER, RECEIVER_EMAIL, msg.as_string())


# ─────────────────────────── Routes ───────────────────────────────────────────
@app.get("/")
async def serve_frontend():
    """Serve the main website."""
    return FileResponse("index.html")


@app.post("/contact")
async def contact(form: ContactForm):
    """
    Receive contact form submission.
    1. Save to contacts.csv
    2. Send HTML email notification
    """
    try:
        save_to_csv(form)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"CSV save failed: {e}")

    try:
        send_email(form)
    except Exception as e:
        # Still return success if CSV saved but email failed
        # (you can check contacts.csv as backup)
        raise HTTPException(status_code=500, detail=f"Email send failed: {e}")

    return {
        "status": "success",
        "message": "Thank you! We'll be in touch within 24 hours."
    }


@app.get("/submissions")
async def get_submissions():
    """Optional: View all CSV submissions as JSON (admin use)."""
    if not os.path.isfile(CSV_FILE):
        return {"submissions": [], "total": 0}

    submissions = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        submissions = list(reader)

    return {"submissions": submissions, "total": len(submissions)}
