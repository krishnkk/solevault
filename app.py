import os
import json
from flask import Flask, render_template, jsonify, redirect, url_for, session
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", os.urandom(24))

# Google OAuth Configuration
# To set up: https://console.cloud.google.com/apis/credentials
# 1. Create OAuth 2.0 Client ID (Web application)
# 2. Add http://127.0.0.1:5002/auth/callback as Authorized redirect URI
# 3. Replace these values with your credentials
app.config["GOOGLE_CLIENT_ID"] = os.environ.get("GOOGLE_CLIENT_ID", "")
app.config["GOOGLE_CLIENT_SECRET"] = os.environ.get("GOOGLE_CLIENT_SECRET", "")

oauth = OAuth(app)
google = oauth.register(
    name="google",
    client_id=app.config["GOOGLE_CLIENT_ID"],
    client_secret=app.config["GOOGLE_CLIENT_SECRET"],
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
)

SHOES = [
    {
        "id": 1, "name": "Nike Air Max 270", "brand": "Nike",
        "price": 12999, "original_price": 15999, "discount": 19,
        "rating": 4.5, "reviews": 2847, "colors": ["#1a1a1a", "#ffffff", "#e11d48"],
        "sizes": [7, 8, 9, 10, 11],
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=300&fit=crop",
        "tag": "Bestseller", "tag_color": "#e11d48",
        "category": "Running",
        "description": "Lightweight cushioning with lifestyle versatility. The large Air unit delivers plush comfort.",
    },
    {
        "id": 2, "name": "Adidas Ultraboost 23", "brand": "Adidas",
        "price": 14999, "original_price": 19999, "discount": 25,
        "rating": 4.7, "reviews": 1923, "colors": ["#0f172a", "#f8fafc", "#3b82f6"],
        "sizes": [7, 8, 9, 10, 11, 12],
        "image": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=400&h=300&fit=crop",
        "tag": "25% OFF", "tag_color": "#16a34a",
        "category": "Running",
        "description": "Energy-returning Boost midsole with Primeknit+ upper for adaptive support and comfort.",
    },
    {
        "id": 3, "name": "Puma RS-X Reinvention", "brand": "Puma",
        "price": 7999, "original_price": 10999, "discount": 27,
        "rating": 4.3, "reviews": 856, "colors": ["#ffffff", "#7c3aed", "#f59e0b"],
        "sizes": [6, 7, 8, 9, 10],
        "image": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=400&h=300&fit=crop",
        "tag": "New Arrival", "tag_color": "#7c3aed",
        "category": "Casual",
        "description": "Retro-inspired chunky silhouette with RS cushioning technology. Bold colors meet comfort.",
    },
    {
        "id": 4, "name": "New Balance 550", "brand": "New Balance",
        "price": 10999, "original_price": 12999, "discount": 15,
        "rating": 4.6, "reviews": 3412, "colors": ["#ffffff", "#166534", "#991b1b"],
        "sizes": [7, 8, 9, 10, 11],
        "image": "https://images.unsplash.com/photo-1539185441755-769473a23570?w=400&h=300&fit=crop",
        "tag": "Trending", "tag_color": "#ea580c",
        "category": "Lifestyle",
        "description": "Heritage basketball design reimagined. Premium leather upper with ENCAP midsole cushioning.",
    },
    {
        "id": 5, "name": "Converse Chuck 70 High", "brand": "Converse",
        "price": 5499, "original_price": 6999, "discount": 21,
        "rating": 4.4, "reviews": 5621, "colors": ["#1a1a1a", "#fef2f2", "#1e3a5f"],
        "sizes": [6, 7, 8, 9, 10, 11, 12],
        "image": "https://images.unsplash.com/photo-1607522370275-f14206abe5d3?w=400&h=300&fit=crop",
        "tag": "", "tag_color": "",
        "category": "Casual",
        "description": "The icon, elevated. Vintage canvas, higher rubber foxing, and premium cushioning insole.",
    },
    {
        "id": 6, "name": "Nike Pegasus 40", "brand": "Nike",
        "price": 9999, "original_price": 11999, "discount": 17,
        "rating": 4.8, "reviews": 4230, "colors": ["#0ea5e9", "#1a1a1a", "#f97316"],
        "sizes": [7, 8, 9, 10, 11],
        "image": "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400&h=300&fit=crop",
        "tag": "Top Rated", "tag_color": "#0ea5e9",
        "category": "Running",
        "description": "Responsive React foam with Zoom Air unit. The trusted daily trainer for any distance.",
    },
    {
        "id": 7, "name": "Reebok Classic Leather", "brand": "Reebok",
        "price": 4999, "original_price": 7999, "discount": 38,
        "rating": 4.2, "reviews": 1456, "colors": ["#ffffff", "#1a1a1a", "#9f1239"],
        "sizes": [7, 8, 9, 10],
        "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400&h=300&fit=crop",
        "tag": "38% OFF", "tag_color": "#16a34a",
        "category": "Lifestyle",
        "description": "Timeless silhouette in soft garment leather. Die-cut EVA midsole for lightweight cushion.",
    },
    {
        "id": 8, "name": "Asics Gel-Kayano 30", "brand": "Asics",
        "price": 13499, "original_price": 16999, "discount": 21,
        "rating": 4.6, "reviews": 987, "colors": ["#1e293b", "#0ea5e9", "#f43f5e"],
        "sizes": [7, 8, 9, 10, 11, 12],
        "image": "https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=400&h=300&fit=crop",
        "tag": "Premium", "tag_color": "#854d0e",
        "category": "Running",
        "description": "30th anniversary edition. FF BLAST PLUS cushioning with 4D Guidance System for stability.",
    },
    {
        "id": 9, "name": "Vans Old Skool", "brand": "Vans",
        "price": 4499, "original_price": 5499, "discount": 18,
        "rating": 4.5, "reviews": 7823, "colors": ["#1a1a1a", "#ffffff", "#1e3a5f"],
        "sizes": [6, 7, 8, 9, 10, 11],
        "image": "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=400&h=300&fit=crop",
        "tag": "Fan Favorite", "tag_color": "#dc2626",
        "category": "Casual",
        "description": "The classic side stripe shoe. Durable suede and canvas upper with padded collar support.",
    },
    {
        "id": 10, "name": "Jordan 1 Retro High OG", "brand": "Jordan",
        "price": 16999, "original_price": 16999, "discount": 0,
        "rating": 4.9, "reviews": 6234, "colors": ["#dc2626", "#1a1a1a", "#ffffff"],
        "sizes": [8, 9, 10, 11],
        "image": "https://images.unsplash.com/photo-1597045566677-8cf032ed6634?w=400&h=300&fit=crop",
        "tag": "Iconic", "tag_color": "#1a1a1a",
        "category": "Lifestyle",
        "description": "The shoe that started it all. Premium leather, Air-Sole cushioning, and unmistakable style.",
    },
    {
        "id": 11, "name": "Under Armour HOVR Phantom", "brand": "Under Armour",
        "price": 11499, "original_price": 14999, "discount": 23,
        "rating": 4.3, "reviews": 643, "colors": ["#1a1a1a", "#3b82f6", "#f97316"],
        "sizes": [8, 9, 10, 11, 12],
        "image": "https://images.unsplash.com/photo-1600185365926-3a2ce3cdb9eb?w=400&h=300&fit=crop",
        "tag": "23% OFF", "tag_color": "#16a34a",
        "category": "Running",
        "description": "HOVR technology provides zero gravity feel. Knit upper with breathable mesh for ventilation.",
    },
    {
        "id": 12, "name": "Skechers D'Lites", "brand": "Skechers",
        "price": 5999, "original_price": 8499, "discount": 29,
        "rating": 4.1, "reviews": 2134, "colors": ["#ffffff", "#e11d48", "#1a1a1a"],
        "sizes": [6, 7, 8, 9, 10],
        "image": "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?w=400&h=300&fit=crop",
        "tag": "Value Pick", "tag_color": "#0d9488",
        "category": "Casual",
        "description": "Chunky heritage trainer with air-cooled memory foam insole. All-day comfort guaranteed.",
    },
]

BRANDS = sorted(set(s["brand"] for s in SHOES))
CATEGORIES = sorted(set(s["category"] for s in SHOES))


@app.route("/")
def index():
    user = session.get("user")
    return render_template("index.html", shoes=SHOES, brands=BRANDS, categories=CATEGORIES, user=user)


@app.route("/auth/login")
def login():
    redirect_uri = url_for("auth_callback", _external=True)
    return google.authorize_redirect(redirect_uri)


@app.route("/auth/callback")
def auth_callback():
    token = google.authorize_access_token()
    user_info = token.get("userinfo")
    if user_info:
        session["user"] = {
            "name": user_info.get("name", ""),
            "email": user_info.get("email", ""),
            "picture": user_info.get("picture", ""),
        }
    return redirect(url_for("index"))


@app.route("/auth/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("index"))


@app.route("/api/shoes")
def api_shoes():
    return jsonify(SHOES)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5002)))
