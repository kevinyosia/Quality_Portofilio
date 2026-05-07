# 🧪 QA Testing Portfolio – Kevin Yosia

A collection of Quality Assurance projects covering API testing, UI automation, and performance testing using real-world practice platforms.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Postman | API Testing & Collection Runner |
| Selenium WebDriver | UI Test Automation |
| JMeter | Performance & Load Testing |
| Python | Scripting for automation |

---

## 📁 Project Structure

```
Quality_Portfolio/
├── Postman/
│   ├── ReqRes_API_Testing.json
│   └── DemoQA_API_Testing.json
├── Selenium/
│   ├── demoqa_form_test.py
│   └── demoqa_login_test.py
├── JMeter/
│   └── load_test_plan.jmx
└── README.md
```
---

## 📌 Projects

### 1. API Testing – ReqRes.in & DemoQA (Postman)
- Tested CRUD endpoints: GET, POST, PUT, DELETE
- Validated response status codes, response body, and data integrity
- Used Postman Environment Variables for dynamic testing
- Organized into collections with pre-request scripts and test assertions

### 2. UI Test Automation – DemoQA (Selenium + Python)
- Automated form input, button interactions, and element assertions
- Covered scenarios: form submission, drag & drop, alerts, and iframe handling
- Implemented implicit and explicit waits for stable test execution

### 3. Performance Testing – JMeter
- Simulated concurrent user load on target endpoints
- Measured response time, throughput, and error rate
- Generated summary reports for performance analysis

---

## ▶️ How to Run

### Postman
1. Import `.json` collection file into Postman
2. Set environment variables if needed
3. Run via Collection Runner or Newman CLI

### Selenium
```bash
pip install selenium
python selenium/demoqa_form_test.py
```

### JMeter
1. Open `.jmx` file in Apache JMeter
2. Configure thread count and ramp-up period
3. Run and view results in Summary Report listener

---

## 📬 Contact

**Kevin Yosia**
📧 kevinsiregar3007@gmail.com
🔗 [LinkedIn](https://linkedin.com/in/kevinyosia)