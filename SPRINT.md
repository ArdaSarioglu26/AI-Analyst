# AI Data Analyst — Sprint Task List

## Project Goal
Build an AI-powered tool that converts natural language questions into SQL queries and retrieves results from a database.

---

## ✅ Sprint 0 — Completed

| # | Task | Status |
|---|------|--------|
| 1 | Python virtual environment setup | ✅ Done |
| 2 | `data_setup.py` — fetch tips data and save to SQLite | ✅ Done |
| 3 | `app.py` — Streamlit UI + LangChain SQL Agent | ✅ Done |
| 4 | API key management with `.env` | ✅ Done |
| 5 | `.gitignore` configuration | ✅ Done |

---

## ✅ Sprint 1 — Core Infrastructure

| # | Task | Priority | Status |
|---|------|----------|--------|
| 1.1 | Create `requirements.txt` | 🔴 High | ✅ Done |
| 1.2 | Create `.env.example` template | 🔴 High | ✅ Done |
| 1.3 | Write `README.md` | 🔴 High | ✅ Done |
| 1.4 | Fix PowerShell ExecutionPolicy error | 🔴 High | ✅ Done |
| 1.5 | Cache agent with `st.cache_resource` (performance) | 🟡 Medium | ✅ Done |
| 1.6 | Auto-create database if missing | 🟡 Medium | ✅ Done |
| 1.7 | API key validation on startup | 🔴 High | ✅ Done |
| 1.8 | Sidebar with example questions | 🟡 Medium | ✅ Done |
| 1.9 | Query history with session state | 🟡 Medium | ✅ Done |
| 1.10 | Push to GitHub | 🔴 High | ✅ Done |

---

## 🚀 Sprint 2 — UI Improvements

| # | Task | Priority | Status |
|---|------|----------|--------|
| 2.1 | Show database schema in sidebar | 🟡 Medium | ⬜ To Do |
| 2.2 | Display results as a formatted table (st.dataframe) | 🟡 Medium | ⬜ To Do |
| 2.3 | Show the generated SQL query in the UI | 🟡 Medium | ⬜ To Do |
| 2.4 | Improve error messages for better UX | 🟡 Medium | ⬜ To Do |

---

## 📊 Sprint 3 — Data & Analytics Features

| # | Task | Priority | Status |
|---|------|----------|--------|
| 3.1 | Add chart/visualization support (Plotly/Altair) | 🟡 Medium | ⬜ To Do |
| 3.2 | Allow users to upload their own CSV file | 🟢 Low | ⬜ To Do |
| 3.3 | Multi-table database support | 🟢 Low | ⬜ To Do |

---

## 🔒 Sprint 4 — Security & Deployment

| # | Task | Priority | Status |
|---|------|----------|--------|
| 4.1 | Deploy to Streamlit Community Cloud | 🟢 Low | ⬜ To Do |
| 4.2 | Set up CI/CD pipeline with GitHub Actions | 🟢 Low | ⬜ To Do |

---

## 🐛 Known Issues & Fixes

| # | Issue | Fix |
|---|-------|-----|
| B1 | PowerShell ExecutionPolicy error | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| B2 | Agent restarting on every Streamlit rerun | Fixed with `st.cache_resource` |
| B3 | Python 3.14 incompatibility with protobuf | Switched to Python 3.12 |
| B4 | `langchain.verbose` AttributeError | Patched with `hasattr` check in `app.py` |
| B5 | Deprecated Gemini models (1.0, 1.5) | Upgraded to `gemini-2.5-flash` |
