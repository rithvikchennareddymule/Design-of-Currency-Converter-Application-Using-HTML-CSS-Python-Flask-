# 💱 Currency Converter Web App (Flask + ExchangeRate API)

A simple Flask-based web application that converts currency values using real-time exchange rates from ExchangeRate API.

This project demonstrates:
- Flask routing
- API integration using `requests`
- Form handling (GET & POST)
- JSON response parsing
- Basic web template rendering

---

## 🚀 Features

- Convert one currency to another
- Fetch live exchange rates from API
- Clean and simple web interface
- Backend built using Flask

---

## 🛠 Technologies Used

- Python 3
- Flask
- Requests Library
- ExchangeRate API
- HTML (Jinja2 Templates)

---

## 📁 Project Structure

currency-converter/
│
├── app.py
├── templates/
│ └── index.html
└── README.md


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/currency-converter.git
cd currency-converter
2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
Activate it:

Windows

venv\Scripts\activate
Mac/Linux

source venv/bin/activate
3️⃣ Install Dependencies
pip install flask requests
4️⃣ Add Your API Key
Inside app.py, replace:

api_key = 'YOUR_API_KEY'
Get your free API key from:
https://www.exchangerate-api.com/

5️⃣ Run the Application
python app.py
Open your browser and visit:

http://127.0.0.1:5000/
🔄 How It Works
User enters:

From Currency (e.g., USD)

To Currency (e.g., INR)

Amount

Flask receives POST request

get_exchange_rate() calls ExchangeRate API

API returns JSON with conversion rates

App calculates:

Converted Amount = Amount × Exchange Rate
Result is displayed on the webpage

🧠 Application Flow
User Input (HTML Form)
        ↓
Flask Route (/)
        ↓
get_exchange_rate()
        ↓
ExchangeRate API
        ↓
JSON Response
        ↓
Conversion Calculation
        ↓
Display Result
📦 Requirements
Python 3.8+

Internet connection (for API)

Flask

Requests

⚠️ Important Note
Make sure to:

Keep your API key private

Do not upload real API keys to public GitHub repositories

For production deployment:

Use environment variables for API key

Disable debug mode

🔮 Future Improvements
Add dropdown list for currency selection

Add error handling for invalid inputs

Add currency flags/icons

Store conversion history

Deploy on Render / Railway / Heroku

📄 License
This project is for educational and learning purposes.

👨‍💻 Author
Created as a practice project for learning Flask and API integration.


---

If you want, I can also:

- Fix the syntax errors in your current `app.py`
- Improve the code to production-level quality
- Add environment variable support
- Make it deployment-ready (Render / Railway)

Tell me your goal — learning project or portfolio project?
