# 🤖 AI Data Analyst

An AI-powered data analysis tool that converts natural language questions into SQL queries and retrieves results from a database — no coding required.

## 🎯 Purpose

Ask questions like *"Which day had the highest average tip?"* in plain English and get instant answers from your database.

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| UI | [Streamlit](https://streamlit.io/) |
| AI Orchestration | [LangChain](https://www.langchain.com/) |
| Language Model | [Google Gemini 2.5 Flash](https://deepmind.google/technologies/gemini/) |
| Database | SQLite (`restaurant.db`) |
| Dataset | [Seaborn Tips Dataset](https://github.com/mwaskom/seaborn-data) |

## 📁 Project Structure

```
AI_Analist/
├── app.py              # Main application (Streamlit UI + SQL Agent)
├── data_setup.py       # Fetches data from the web and saves to SQLite
├── requirements.txt    # Python dependencies
├── .env                # API keys (never pushed to GitHub!)
├── .env.example        # .env template (safe to share)
├── .gitignore          # Files excluded from git
├── SPRINT.md           # Project task list
└── restaurant.db       # Auto-generated SQLite database
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/ArdaSarioglu26/AI-Analyst.git
cd AI-Analyst
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
Copy the template and add your key:
```bash
cp .env.example .env
```
Open `.env` and replace the placeholder with your actual key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

> Get a free Gemini API key at: [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Run the application
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`.

## 💡 Example Questions

- `What is the average tip per day?`
- `Who tips more, males or females?`
- `Show me the top 5 highest bills.`
- `How many smokers are in the dataset?`
- `What day had the most total sales?`

## 🗄️ Database Schema

**Table: `sales`**

| Column | Type | Description |
|--------|------|-------------|
| `total_bill` | REAL | Total bill amount |
| `tip` | REAL | Tip amount |
| `sex` | TEXT | Customer gender (Male/Female) |
| `smoker` | TEXT | Smoker? (Yes/No) |
| `day` | TEXT | Day of week (Sun, Sat, Thur, Fri) |
| `time` | TEXT | Meal time (Lunch/Dinner) |
| `size` | INTEGER | Party size |

## ⚙️ Environment Variables

| Variable | Description |
|----------|-------------|
| `GOOGLE_API_KEY` | Google Gemini API key |

## 🗺️ Roadmap

See [SPRINT.md](SPRINT.md) for the full task list.

## 📄 License

This project is built for educational purposes.
