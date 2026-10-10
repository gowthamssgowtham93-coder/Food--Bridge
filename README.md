# FoodBridge – Smart Food Redistribution Platform 🌱

> **"Don't collect donations one shop at a time. Combine nearby donations and optimize the entire trip."**

FoodBridge is a full-stack, responsive web application that connects **bakeries, small restaurants, hostel messes, NGOs, and volunteers** to redistribute surplus food efficiently. It solves the critical logistical bottleneck of small, fragmented food donations through **smart aggregation** and **multi-stop route optimization**.

---

## 📌 Problem & Core Innovation

- **The Scenario**: Within 1.5 km of a college campus, there are **9 bakeries, 4 small restaurants, and 2 hostel student messes**. Each location throws away approximately 5–15 fresh meals nightly, generating over **120+ surplus meals**.
- **The Bottleneck**: An NGO located 3 km away feeds approximately 80 people every evening. However, the NGO cannot make 15 separate collection trips—the fuel costs, vehicle wear, and driver hours make independent pickups economically unfeasible.
- **The Solution**: FoodBridge groups neighboring donations into consolidated collection batches matching the NGO's exact nightly meal target and generates an optimized multi-stop route using a **Python Nearest-Neighbour routing engine**.
- **The Result**: Instead of 15 individual trips (~45+ km), **one coordinated multi-stop route (<7 km)** collects all meals and delivers them to the NGO, achieving **over 65–85% transport distance savings and carbon emissions reduction**.

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | HTML5, CSS3 (Modern Green Design System, Glassmorphism, Micro-interactions), Vanilla JavaScript |
| **Backend** | Python 3.x, Flask (RESTful API architecture, Session-based Authentication) |
| **Database** | SQLite, SQLAlchemy ORM |
| **Mapping & GIS** | Leaflet.js, OpenStreetMap (Zero paid APIs required) |
| **Algorithms** | Python Nearest-Neighbour Heuristic, Haversine Spherical Distance, Baseline Comparison |
| **Data Visualization** | Chart.js (Dual-axis trend lines, Category distribution doughnut) |

---

## 👥 User Roles & Portals

1. **Food Donors (Bakeries, Restaurants, Hostel Messes)**:
   - Post surplus food with meal quantity, category, prep time, and pickup deadline.
   - Food safety compliance validation (holding temperature, allergen notice).
   - Track active pickup status and review historical donation impact.
2. **NGO Administrator**:
   - Set nightly feeding requirement (default: 80 meals / 80 people).
   - View available surplus batches across the 1.5 km campus zone.
   - Click **"Generate Consolidated Collection Plan"** to automatically aggregate batches and optimize the pickup circuit.
   - View interactive route map with numbered pickup stops and distance savings.
   - Inspect food condition and confirm delivery receipt.
3. **Volunteer / Route Driver**:
   - View assigned collection circuit with turn-by-turn stop order.
   - Interactive map showing vehicle progress and pickup sequence.
   - Mark individual stops as collected.
   - Confirm final delivery to the NGO community kitchen.

---

## 🚀 Quick Start Guide (Windows 11 & VS Code)

### Prerequisites
- **Windows 10 or 11**
- **Python 3.10+** (Python 3.11, 3.12, 3.13, or 3.14) installed with "Add Python to PATH" checked.
- **Visual Studio Code**

---

### Step-by-Step Instructions

#### 1. Open the Project Folder in VS Code
1. Launch **VS Code**.
2. Go to **File** &rarr; **Open Folder...**
3. Select `project hackathon` (or your FoodBridge directory).
4. Open the integrated terminal: press ``Ctrl + ` `` (Backtick) or go to **Terminal** &rarr; **New Terminal** (PowerShell).

#### 2. Create a Virtual Environment (Recommended)
```powershell
python -m venv venv
```

#### 3. Activate the Virtual Environment
In PowerShell:
```powershell
venv\Scripts\Activate.ps1
```
> *Troubleshooting Note*: If PowerShell shows an `Execution_Policies` script restriction, run:
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> venv\Scripts\Activate.ps1
> ```

#### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

#### 5. Initialize the Database & Load Demonstration Data
Run the seeding script:
```powershell
python seed.py
```
This automatically resets the database and creates:
- **9 Bakeries** (Sunrise Bakes, Golden Crust, Campus Crumb, etc.)
- **4 Small Restaurants** (College Curry Bowl, Green Leaf Bistro, etc.)
- **2 Hostel Messes** (Hostel Block A, North Hall Dining)
- **1 NGO Hub** (Hope Community Food Relief, 3.1 km from campus)
- **3 Volunteers** (Alex Rivera, Priya Sharma, Samir Patel)
- **165 Potential Surplus Meals** (5–15 meals per provider)
- **1 Active Demonstration Multi-Stop Route** ready for inspection on the map!

#### 6. Start the Web Application
```powershell
python app.py
```

#### 7. Open the Application in Your Browser
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🔑 Demonstration Login Accounts

All accounts use the password: `password123`

| Role | Username | Password | Purpose |
|---|---|---|---|
| **NGO Administrator** | `hope_ngo` | `password123` | Aggregate batches, view optimized map, confirm receipt |
| **Volunteer Driver** | `alex_volunteer` | `password123` | View assigned route, complete stops, confirm delivery |
| **Bakery Donor** | `sunrise_bakes` | `password123` | Post surplus bread, monitor pickup status |
| **Restaurant Donor** | `college_curry` | `password123` | Post surplus dinner curries & rice batches |
| **Hostel Mess Donor**| `hostel_block_a` | `password123` | Post evening dining hall surplus buffet meals |

*(Tip: You can also use the one-click demo buttons on the Login page to auto-fill these credentials instantly!)*

---

## 🧪 Running Automated Tests

Run the backend unit test suite to verify route optimization, food safety logic, user auth, and aggregation engine:
```powershell
python -m unittest tests/test_foodbridge.py
```

---

## 📂 Project Architecture

```
FoodBridge/
├── app.py                     # Flask application factory, routes, context processors
├── config.py                  # Configuration settings & environment variables
├── requirements.txt           # Python dependencies
├── README.md                  # Complete documentation and setup manual
├── seed.py                    # Database seeder (15 providers, 165 meals, 1 NGO, 3 volunteers)
├── foodbridge.db              # SQLite persistent database
│
├── models/                    # SQLAlchemy Database Models
│   ├── __init__.py            # DB instance and model exports
│   ├── user.py                # User model (Donor, NGO, Volunteer roles)
│   ├── donation.py            # FoodDonation model (quantities, deadlines, safety)
│   ├── collection.py          # CollectionPlan and CollectionStop models
│   └── delivery.py            # Delivery verification & ImpactRecord models
│
├── services/                  # Core Algorithmic Engines
│   ├── __init__.py            # Service package exports
│   ├── route_optimizer.py     # Nearest-Neighbour algorithm, Haversine, baseline savings
│   ├── aggregation.py         # Multi-donor batch aggregation & demand matching
│   └── food_safety.py         # Freshness thresholds, deadline alerts, safety rules
│
├── routes/                    # Flask REST API & Web Endpoints
│   ├── __init__.py            # Blueprint registry
│   ├── auth.py                # Session auth, registration, login/logout (/api/login, etc.)
│   ├── donations.py           # Donation CRUD & donor portal (/api/donations)
│   ├── collections.py         # Aggregation plans & NGO hub (/api/collection-plans)
│   ├── volunteer.py           # Pickup completion & delivery confirmation (/api/pickups)
│   ├── routing.py             # Route optimization endpoint (/api/routes/optimize)
│   └── impact.py              # Live impact analytics & trends (/api/impact/summary)
│
├── templates/                 # Responsive HTML5 Templates
│   ├── base.html              # Layout, responsive navbar, footer, modals, toasts
│   ├── index.html             # Landing page, problem vs solution, interactive preview map
│   ├── login.html             # Auth page with 1-click demo role auto-fills
│   ├── register.html          # Multi-role dynamic registration
│   ├── donor_dashboard.html   # Surplus posting form, active & historical batches
│   ├── ngo_dashboard.html     # Aggregation generator, Leaflet route map, receipt confirmation
│   ├── volunteer_dashboard.html # Turn-by-turn stop sequence, pickup actions, delivery
│   └── impact.html            # Chart.js analytics, carbon offset, waste diverted
│
├── static/                    # Frontend Assets
│   ├── css/
│   │   └── style.css          # Green sustainability design system, responsive UI
│   └── js/
│       ├── main.js            # Toast notifications, modal helpers, demo auto-fill
│       ├── map.js             # Leaflet.js custom pins, sequence markers, route polyline
│       ├── dashboard.js       # AJAX handlers for donations, plans, and deliveries
│       └── charts.js          # Chart.js dual-axis trends and category breakdown
│
└── tests/                     # Automated Test Suite
    ├── __init__.py
    └── test_foodbridge.py     # Full unit tests covering routing, aggregation, and safety
```

---

## 🛡️ Food Safety & Regulatory Statement

FoodBridge is designed with food safety as a first-class citizen:
- **Strict Time-to-Expiry Tracking**: Prep times and pickup deadlines are enforced for every donation.
- **Urgent Alerts**: Food within 2 hours of its collection deadline is prominently badged (`⚠️ Urgent`).
- **Automatic Expiration**: Donations whose pickup deadline has passed are automatically excluded from collection plans.
- **Statutory Disclaimer**: *FoodBridge provides logistical aggregation and does not replace statutory food safety inspections, hygiene certifications, or municipal health authority regulations.*

---

## 🌐 Aligned with UN Sustainable Development Goals (SDGs)
- **SDG 2: Zero Hunger**: Provides direct meal relief to community feeding centers.
- **SDG 12: Responsible Consumption & Production**: Halves campus post-retail food waste.
- **SDG 13: Climate Action**: Prevents organic methane landfill emissions and cuts transport fuel emissions by >65%.
