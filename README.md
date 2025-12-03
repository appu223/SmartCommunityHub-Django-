# 🏢 Smart Neighborhood Community Hub (SNCH)

### A Next-Gen Digital Society Management Platform
**Developed by: Alphonse Niccori**

---

## 📖 Project Overview

**Smart Neighborhood Community Hub (SNCH)** is a full-stack web application designed to digitize and streamline the daily operations of residential societies. It replaces outdated notice boards and manual registers with a centralized, interactive digital dashboard.

This project focuses on **Community Engagement, Security, and Ease of Living** by integrating modules for Events, Issue Tracking, Local Marketplaces, and Service Directories.

---

## 🚀 Key Features

### 1️⃣ **Residents Module (Authentication & Profile)**
*   **Secure Auth:** User Registration, Login, and Logout using Django's secure authentication system.
*   **Modern UI:** Glassmorphism Login/Register pages with animated backgrounds.
*   **Profile Management:** Residents can update their details (Block No, Flat No) and upload profile pictures with **Instant Preview**.

### 2️⃣ **Complaints & Maintenance**
*   **Issue Tracking Dashboard:** A "Flat White" professional dashboard to track issues.
*   **Visual Status:** Color-coded cards (Pending 🔴, In-Progress 🟡, Resolved 🟢).
*   **Evidence Upload:** Drag-and-drop image upload for reporting damages.
*   **Identity Tracking:** Admins can see exactly who reported the issue (Name & Flat No).

### 3️⃣ **Community Events**
*   **Interactive Calendar:** Ticket-style event cards showing Date, Time, and Venue clearly.
*   **Host Events:** Residents can organize gatherings using a "Party Planner" style form.
*   **Detail View:** Dedicated invitation pages showing the organizer's details.

### 4️⃣ **Classifieds Marketplace**
*   **Buy & Sell:** A local OLX-style marketplace for neighbors.
*   **Instant Filtering:** **JavaScript-powered** category filtering (Furniture, Electronics, etc.) without page reloads.
*   **Safety Tips:** Integrated safety guidelines and seller contact options via Email.

### 5️⃣ **Helpers Directory**
*   **Service Finder:** Searchable list of local professionals (Maids, Plumbers, Electricians).
*   **Visual Filters:** One-click filter pills to find specific professions.
*   **Direct Call:** "Call Now" buttons for mobile responsiveness.

### 6️⃣ **RESTful API (Backend)**
*   Built with **Django REST Framework (DRF)**.
*   Provides JSON endpoints for Mobile App integration.
*   Supports GET, POST, PUT, DELETE operations.

---

## 🛠️ Tech Stack

### **Backend**
*   **Language:** Python 3.x
*   **Framework:** Django 5.x
*   **API:** Django REST Framework (DRF)
*   **Database:** SQLite (Development)

### **Frontend**
*   **Framework:** Bootstrap 5 (Responsive Design)
*   **Animations:** GSAP (GreenSock), Vanilla-tilt.js (3D Hover Effects), AOS (Animate On Scroll).
*   **Icons:** FontAwesome 6.
*   **Design Style:** Glassmorphism & Flat White Minimalist.

---

## 📂 Project Structure

```bash
smart_community_hub/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── smart_community_hub/     # Main Settings & URLs
├── media/                   # User Uploads (Images)
├── static/                  # CSS, JS, Images
├── templates/               # HTML Files
│   ├── base.html            # Master Template
│   ├── navbar.html
│   ├── residents/
│   ├── events/
│   ├── complaints/
│   ├── classifieds/
│   └── helpers/
├── apps/                    # Modular Apps
│   ├── residents/           # Auth & Profiles
│   ├── events/              # Event Management
│   ├── complaints/          # Issue Tracker
│   ├── classifieds/         # Marketplace
│   └── helpers/             # Service Directory
└── api/                     # REST API Endpoints


⚡ Installation Guide
Follow these steps to run the project locally:
1. Clone the Repository
code
Bash
git clone https://github.com/alphonseniccori/smart-community-hub.git
cd smart-community-hub
2. Create a Virtual Environment
code
Bash
python -m venv venv
# Activate it:
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
3. Install Dependencies
code
Bash
pip install -r requirements.txt
# If requirements.txt is missing, install manually:
pip install django pillow djangorestframework markdown django-filter
4. Setup Database
code
Bash
python manage.py makemigrations
python manage.py migrate
5. Create Superuser (Admin)
code
Bash
python manage.py createsuperuser
# Follow prompts to set username/password
6. Run the Server
code
Bash
python manage.py runserver
Visit http://127.0.0.1:8000/ in your browser.
🔗 API Documentation
The project includes a browsable API interface.
Base URL: http://127.0.0.1:8000/api/
Events: /api/events/
Complaints: /api/complaints/
Classifieds: /api/classifieds/
Helpers: /api/helpers/
📸 Screenshots
(You can add screenshots of your project here in the future)
Dashboard (Home) - Animated Stats & Hero Section.
Login Page - Glassmorphism UI.
Complaints - Minimalist Tracking Board.
Marketplace - Grid view with filters.
🔮 Future Scope
Payment Gateway: Integration of Razorpay for paying society maintenance fees.
Real-time Chat: WebSocket integration for residents to chat with neighbors.
Email Notifications: Automated emails when a complaint status changes.
Mobile App: Flutter/React Native app using the built-in API.
📜 License
This project is developed by Alphonse Niccori for educational and portfolio purposes.
