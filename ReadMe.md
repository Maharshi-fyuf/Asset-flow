# 📦 AssetFlow - Enterprise Asset & Resource Management System

> Odoo Hackathon 2026 prototype for Odoo 18.0

AssetFlow is an Enterprise Asset & Resource Management System designed to help organizations efficiently manage their physical assets, shared resources, maintenance workflows, and audit processes through a centralized ERP platform.

---

# 👥 Team SuperNova

| Name | Role |
|------|------|
| Maharshi Khamar | Team Lead • System Architect • Backend Integration |
| Jigar Vighani | Asset Management Module |
| Rakshit Dave | Dashboard & Frontend |
| Jaydev Bunkar | Maintenance, Booking & Audit Modules |

---

# 📌 Problem Statement

Organizations still rely on spreadsheets and paper records to manage assets such as laptops, furniture, meeting rooms, and equipment.

This results in:

- Lost assets
- Double allocations
- Manual approvals
- Poor maintenance tracking
- Resource booking conflicts
- No centralized reporting

AssetFlow digitizes the complete asset lifecycle while providing approval workflows, maintenance management, resource booking, dashboards, and reporting.

---

# 🎯 Objectives

- Centralize asset management
- Prevent double allocation
- Simplify approval workflows
- Automate maintenance lifecycle
- Enable resource booking
- Maintain audit history
- Provide real-time dashboards
- Improve operational visibility

---

# 🏗 Architecture

The project follows a modular ERP architecture.

```
Authentication
        │
        ▼
Role Based Access Control
        │
        ▼
Master Data
 ├── Departments
 ├── Employees
 ├── Asset Categories
 └── Assets
        │
        ▼
Business Operations
 ├── Asset Requests
 ├── Allocation
 ├── Transfers
 ├── Returns
 ├── Resource Booking
 ├── Maintenance
 └── Audit
        │
        ▼
Reports & Dashboard
```

---

# 📂 Project Structure

```
asset_flow/

├── models/
│   ├── asset.py
│   ├── department.py
│   ├── employee.py
│   ├── asset_category.py
│   ├── asset_request.py
│   ├── maintenance.py
│   ├── booking.py
│   ├── audit.py
│   └── assignment_history.py
│
├── views/
│
├── security/
│
├── reports/
│
├── static/
│
└── data/
```

---

# 🧱 Core Modules

## Authentication

- Login
- Role Based Access
- Session Management

---

## Organization Setup

- Departments
- Employees
- Asset Categories

---

## Asset Management

- Register Assets
- Search Assets
- Asset Lifecycle
- QR Asset Tag
- Allocation History

---

## Asset Allocation

- Request Asset
- Approval Workflow
- Transfer Workflow
- Return Workflow
- Conflict Detection

---

## Resource Booking

- Meeting Rooms
- Projectors
- Vehicles
- Equipment

Features

- Calendar View
- Time Slot Booking
- Overlap Validation

---

## Maintenance

Workflow

```
Pending

↓

Approved

↓

Technician Assigned

↓

In Progress

↓

Resolved
```

---

## Audit

- Audit Cycles
- Auditor Assignment
- Asset Verification
- Discrepancy Reports

---

## Dashboard

KPIs

- Assets Available
- Assets Allocated
- Assets Under Maintenance
- Pending Requests
- Upcoming Returns
- Active Bookings
- Audit Summary

---

# 📊 Reports

- Asset Utilization
- Department Summary
- Maintenance Report
- Audit Report
- Booking Report
- The AssetFlow wizard generates reports; a dedicated CSV export is not implemented.

---

# 🔒 User Roles

## Admin

- Manage Organization
- Create Departments
- Assign Roles
- View Reports

---

## Asset Manager

- Register Assets
- Approve Requests
- Manage Maintenance
- Manage Audits

---

## Department Head

- View Department Assets
- Approve Transfers

---

## Employee

- Request Assets
- Return Assets
- Raise Maintenance Requests
- Book Resources

---

# 🔄 Asset Lifecycle

```
Available
      │
      ▼
Allocated
      │
      ├────────► Returned
      │              │
      ▼              ▼
Maintenance     Available
      │
      ▼
Retired
```

---

# ⚙ Business Rules

- Asset cannot be allocated twice.
- Assets under maintenance cannot be allocated.
- Returned assets become Available.
- Booking overlaps are rejected.
- Transfers require approval.
- Every maintenance action is logged.
- Every allocation is recorded in assignment history.
- Audit discrepancies are tracked.

---

# 🚀 Team Responsibilities

## 👑 Maharshi Khamar

- Project Architecture
- Authentication
- RBAC
- Asset Request Workflow
- Integration
- Notifications
- Final Deployment

---

## 👨‍💻 Jigar Vighani

- Departments and deployments
- Employees
- Asset Categories
- Asset CRUD
- Search & Filters

---

## 👨‍💻 Rakshit Dave

- Dashboard
- UI Components
- Reports
- Charts
- Responsive Design and dynamic UI

---

## 👨‍💻 Jaydev Bunkar

- Maintenance
- Resource Booking
- Audit Module
- Activity Logs

---

# 🌿 Git Workflow

```
main

│

develop

├── feature/assets
├── feature/dashboard
├── feature/operations
└── feature/auth
```

Rules

- Never push directly to `main`
- Create feature branches
- Open Pull Requests
- Review before merging

---

# 🛠 Technology Stack

- Odoo
- Python
- PostgreSQL
- XML
- JavaScript
- HTML/CSS

---

# ⏳ Hackathon Timeline

| Hour | Goal |
|------|------|
| 1 | Setup & Architecture |
| 2 | Authentication + Master Data |
| 3 | Asset CRUD |
| 4 | Workflows |
| 5 | Maintenance + Booking |
| 6 | Dashboard |
| 7 | Integration & Testing |
| 8 | Deployment & Demo |

---

# Local Setup

1. Start Odoo 18.0 with PostgreSQL and create a local test database. Enable demo data if you want the sample records shipped by this addon.
2. Clone this repository. Add the repository root (the directory containing `asset_flow/`) to Odoo's add-ons path, preserving your existing Odoo add-on directories.
3. In Odoo, enable developer mode, update the Apps list, then install **AssetFlow**. If updating an existing install, upgrade the addon to add the new maintenance state field.
4. Open the **AssetFlow** menu. Create a department, employee, category, and one asset if you started without demo data. Mark an asset as **Shared/Bookable** to try the resource calendar.

The maintenance workflow restores the prior asset status when the last active request ends. Records already in maintenance before the upgrade may not have a saved prior status; verify and correct them manually rather than assuming the asset is available.

# 🎯 Demo Flow

1. Login
2. Register Department
3. Register Employee
4. Register Asset
5. Request Asset
6. Approve Request
7. Allocate Asset
8. Raise Maintenance Request
9. Resolve Maintenance
10. Book Meeting Room
11. Run Audit
12. View Dashboard
13. Generate Report

---

# 📄 License

This project was developed as part of the **Odoo Hackathon 2026** for educational and competition purposes.

---

## ⭐ Team SuperNova

**Building smarter ERP solutions with clean architecture and real-world workflows.**
