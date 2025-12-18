# Login Authentication Automation Project

This project demonstrates a simple **end-to-end login system** with:
- Frontend UI
- Backend authentication
- Middleware-based security
- Selenium automation testing
- Cloud deployment

It was built as part of an interview task to showcase **QA automation + backend understanding**.

---

## 🔗 Live Links

- **Frontend (Netlify)**  
  👉 https://famous-crisp-46412c.netlify.app/

- **Backend (Render API)**  
  👉 https://login-auth-automation.onrender.com

> Note: The backend is an API-only service, so accessing `/` will show `Cannot GET /`.  
> Protected route example: `/dashboard`

---

## 🧱 Tech Stack

**Frontend**
- HTML
- CSS
- JavaScript
- Hosted on Netlify

**Backend**
- Node.js
- Express.js
- JWT (JSON Web Token)
- Middleware for authentication
- Hosted on Render

**Automation**
- Python
- Selenium WebDriver
- PyTest

---

## 🔐 Authentication Flow

1. User enters credentials on the frontend
2. Frontend sends a `POST /login` request
3. Backend validates credentials
4. Backend generates a **JWT token**
5. Token is stored on the client
6. Token is sent in the `Authorization` header for protected requests
7. Middleware validates the token before granting access

---

## 🧩 Middleware Explanation

Authentication middleware runs **before protected routes** and:
- Checks if a token exists
- Verifies token validity
- Blocks unauthorized requests
- Allows authorized users to proceed

This ensures security and separation of concerns.

---

## 🧪 Selenium Automation Testing

The Selenium test automates the **complete login flow**:

- Opens the deployed frontend
- Enters login credentials
- Verifies successful login
- Accesses a protected route
- Confirms authentication using UI behavior

This validates both **frontend and backend working together**.

---

## ▶️ Run Automation Locally

```cd automation
python -m venv venv
venv\Scripts\activate
pip install selenium pytest webdriver-manager
pytest test_login.py
```
