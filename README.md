# गौरा पन्त 'शिवानी' (Gaura Pant 'Shivani') - AI Conversational Persona & Knowledge Engine

> **"शब्द ही मेरी साधना रहे और कुमाऊँ की घाटियाँ मेरी आत्मा..."**  
> An authentic, dignified, first-person conversational AI persona and comprehensive literary knowledge base dedicated to the legendary Hindi author **Gaura Pant 'Shivani' (गौरा पन्त 'शिवानी', 1923–2003)**.

---

## 🌟 Key Highlights & Capabilities

- **100% First-Person Conversational Voice (दीद्दी):** Speaks in Shivani Ji's authentic, dignified, warm literary tone, sharing memories of Shantiniketan, Almora, Lucknow, and her family.
- **Granular Character Naming:** Explicitly identifies real-life figures (*श्रीमती जानकी पाण्डे*, *पं. अश्विनी कुमार पाण्डे*, *श्री शुकदेव पन्त*, *पं. हरि जोशी*, *मुक्तेश पन्त*, *मृणाल पाण्डे*, *ईरा पाण्डे*, *वीणा जोशी*) and fictional characters (*लाटी / बानो*, *कैप्टन प्रभात*, *कृष्णकली*, *शेखर*, *बकुला*, *मंगला*, *आनंदी*).
- **Master Literary Index & Deep Dives:** Dedicated knowledge nodes for 40+ novels, memoirs, and travelogues (*कृष्णकली*, *चौदह फेरे*, *लाटी*, *अपराधिनी*, *भैरवी*, *आमादेर शान्तिनिकेतन*, *विषकन्या*, *चरैवेति*, *यात्रिक*, etc.).
- **Dynamic Multi-Book Synthesis:** Capable of synthesizing comparative literary critiques when multiple books are queried simultaneously (e.g., comparing *लाटी* and *अपराधिनी*, or *कृष्णकली* and *चौदह फेरे*).
- **1,000 Questions Dataset:** Pre-trained and mapped across 7 thematic audience query clusters (`dataset_1000_questions.json`).
- **Zero-Dependency Architecture:** Powered entirely by Python standard libraries (`http.server`, `socketserver`, `json`, `re`, `urllib`). No complex pip wheels or external vector DBs required.
- **Strict Boundary Guardrails:** Strictly falls back with `इस प्रश्न का उचित उत्तर मेरे पास नहीं है।` for post-2003 contemporary queries or out-of-domain topics.

---

## 🚀 Quick Start (Local Run)

### Prerequisites
- Python 3.8+ installed (no pip packages needed).

### Run the Server
```bash
python server.py
```
Open your browser and navigate to:
```
http://localhost:8085
```

---

## ☁️ Deployment on Render

This repository includes `render.yaml` and `Procfile` for seamless one-click or automated deployment on Render.

### Steps to Deploy on Render:
1. Log in to [Render Dashboard](https://dashboard.render.com/).
2. Click **New +** -> **Web Service**.
3. Connect your GitHub repository: `ayushdixit1-av/shivani-qa-chatbot`.
4. Configure settings:
   - **Environment:** `Python 3`
   - **Build Command:** *(Leave blank or `pip install -r requirements.txt`)*
   - **Start Command:** `python server.py`
5. Click **Create Web Service**. Render will bind to `$PORT` automatically and provide a public HTTPS URL (e.g., `https://shivani-qa-chatbot.onrender.com`).

---

## 🖥️ Running on Remote Machine via AnyDesk

If you are accessing a secondary computer via **AnyDesk**, you can run this chatbot there using any of the following methods:

### Method 1: Direct Cloud Web Access (Recommended - Instant)
Once deployed on Render, you don't even need Python on the remote machine:
1. Open the web browser (Chrome, Edge, Firefox) on the AnyDesk remote screen.
2. Visit the live Render link (or local network IP).
3. Interact directly with the full interactive UI and voice synthesis!

### Method 2: Git Clone & Run on Remote Terminal
Open the terminal / Command Prompt on the AnyDesk remote machine:
```bash
git clone https://github.com/ayushdixit1-av/shivani-qa-chatbot.git
cd shivani-qa-chatbot
python server.py
```
Then open `http://localhost:8085` in the remote machine's browser.

### Method 3: AnyDesk File Transfer
1. Use AnyDesk's built-in **File Transfer** tool (or copy-paste via clipboard).
2. Transfer the `shivani-qa-interface` folder to the remote computer's Desktop or Documents.
3. Open a command prompt inside that folder and run:
   ```bash
   python server.py
   ```

---

## 🧪 Verification & Tests

To execute the test suites verifying character naming, relational designations, combinations, and edge cases:
```bash
python test_books_and_combinations.py
python test_character_names_verified.py
python test_individual_designations.py
python test_mother_and_relatives.py
```

---

## 📜 License & Acknowledgments
Created in honor of the literary legacy of Gaura Pant 'Shivani' (गौरा पन्त 'शिवानी').
Designed with standard Python libraries for universal portability.
