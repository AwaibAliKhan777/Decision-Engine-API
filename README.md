# 🚀 Decision Engine API

A backend system built with Django and PostgreSQL that helps users make **data-driven decisions** using weighted scoring logic.

---

## 📌 Overview

The Decision Engine API allows users to:

* Create a decision problem
* Add multiple options
* Define decision factors with importance (weights)
* Assign scores to each option
* Automatically compute the best option

This project demonstrates **real-world backend concepts** like relational database design, REST APIs, and business logic implementation.

---

## 🧠 How It Works

The system calculates the best option using:

Score = Σ (value × weight)

* **Value** → how well an option performs on a factor
* **Weight** → importance of that factor

👉 The option with the highest total score is the best choice.

---

## ⚙️ Tech Stack

* Python
* Django
* Django REST Framework
* PostgreSQL

---

## 🏗️ Database Design

* **Decision** → Main problem
* **Option** → Available choices
* **Factor** → Criteria for evaluation (with weight)
* **Score** → Value assigned to each option for each factor

---

## 🔗 API Endpoints

| Method | Endpoint                   | Description       |
| ------ | -------------------------- | ----------------- |
| POST   | /api/decision/             | Create a decision |
| POST   | /api/option/               | Add an option     |
| POST   | /api/factor/               | Add a factor      |
| POST   | /api/score/                | Assign score      |
| GET    | /api/result/<decision_id>/ | Get final result  |

---

## 🧪 Example

### Decision:

“Choose between Django and MERN”

### Factors:

* Salary (weight = 5)
* Growth (weight = 4)

### Result:

```json
{
  "Django": 40,
  "MERN": 51
}
```

👉 MERN is the better choice based on given data.

---

## 🚀 Setup Instructions

1. Clone the repository

```bash
git clone <your-repo-link>
cd decision-engine
```

2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Setup PostgreSQL database in `settings.py`

5. Run migrations

```bash
python manage.py migrate
```

6. Start server

```bash
python manage.py runserver
```

---

## 📈 Key Learnings

* Relational database modeling (Foreign Keys)
* REST API development using Django REST Framework
* Business logic implementation
* Handling real-world decision problems

---

## 💼 Use Case

This project can be extended into:

* Career decision tools
* Product comparison systems
* Recommendation engines
* Analytics dashboards

---

## 👨‍💻 Author

**Awaib Ali Khan**
GitHub: https://github.com/AwaibAliKhan777

---

## ⭐ If you found this useful, consider giving it a star!
