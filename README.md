# BBC News Scraper 📰

A Python web scraping project that extracts news articles from BBC News and organizes them into a clean structured dataset.

---

## 🚀 Features

- Extracts news articles from BBC News homepage
- Collects:
  - Title
  - Link
  - Location/Category
  - Published time
- Removes duplicate articles
- Filters irrelevant links (videos, ads, etc.)
- Converts time into sortable format
- Sorts articles by recency
- Exports data to CSV

---

## 🧠 Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas
- Regular Expressions

---

## 📁 Project Structure

```
bbc-news-scraper/
│
├── main.py
├── news.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

---

## 📊 Output Example

| title | link | location | time_posted |
|------|------|----------|--------------|
| Example News Title | https://... | World | 1 hr ago |

---

## Preview

![Preview](previews.png)

---

## ⚠️ Notes

- This project is for educational purposes only.
- Website structure may change over time, requiring selector updates.

---

## 🔥 Future Improvements

- Multi-page scraping
- API-based news aggregation
- Database storage (SQLite / MongoDB)
- Web dashboard for visualization