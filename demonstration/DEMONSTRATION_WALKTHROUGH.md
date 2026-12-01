# AyurSutra (आयुर्सूत्र) — Platform Demonstration & Technical Walkthrough

> **Automated Panchakarma Hospital Management & Conflict-Free Scheduling Operating System**  
> **Demonstration Video & Presentation Package**  
> **Location:** `C:\AyurSutra\demonstration\`

---

## 1. Executive Summary & Clinical Vision

Traditional Panchakarma therapy administration faces critical operational challenges in clinical environments:
1. **Multi-Resource Scheduling Bottlenecks:** Therapies require three concurrent resources—a qualified therapist, a specialized therapy chamber (e.g., Droni table, Swedana steam chamber, or Basti suite), and patient availability.
2. **Turnaround & Sanitization Lags:** Classical warm medicated herbal oils (Taila) and herbal decoctions (Kashaya) necessitate sanitization buffers between patient sessions.
3. **Complex Classical Regimens:** Classical treatments require strict stage gating across **Purvakarma** (preparatory Snehana/Swedana), **Pradhana Karma** (elimination: Vamana, Virechana, Basti, Nasya), and **Paschat Karma** (restoration and Samsarjana Krama dietary regimens).

**AyurSutra** solves these challenges by combining modern healthcare engineering with classical Ayurvedic clinical protocols. It features an automated constraint-satisfaction scheduling engine, an interactive 2D Marma vital points visualizer, live procedure suite countdown telemetry, and strict role-based access control (RBAC).

---

## 2. Demonstration Video Overview

The demonstration video is recorded in **1080p Full HD** (`1920x1080` at 10 FPS, H.264 MP4 with progressive fast-start streaming) and can be found at:

🎬 **Video File:** [`demonstration_video.mp4`](file:///C:/AyurSutra/demonstration/demonstration_video.mp4)  
🖥️ **Interactive Player:** [`interactive_player.html`](file:///C:/AyurSutra/demonstration/interactive_player.html) *(Open in Chrome or Edge to view video with interactive chapter jumping and full-resolution screenshot popups)*

### Video Chapter Breakdown

| Chapter | Timestamp | Module | Core Functionality Demonstrated |
|---|---|---|---|
| **Ch. 1** | `0:00 - 0:10` | **Title & Architectural Overview** | Introduces platform objectives, multi-role ecosystem, and technological foundations. |
| **Ch. 2** | `0:10 - 0:35` | **Authentication & Bilingual Gateways** | Role-based authentication gateways (Vaidya, Patient, Therapist, Admin) and dynamic English/Hindi toggle. |
| **Ch. 3** | `0:35 - 1:10` | **Vaidya Clinical Command Center** | Physician dashboard, cohort analytics, and 3-stage Panchakarma protocol builder with dosage & diet restrictions. |
| **Ch. 4** | `1:10 - 1:45` | **Patient Portal & Marma Visualizer** | Tridosha Prakriti evaluation, Nadi pulse findings, and interactive 2D Marma vital body map with hotspot inspection. |
| **Ch. 5** | `1:45 - 2:05` | **Smart Scheduling Concierge** | Constraint-satisfaction engine scanning therapist & chamber availability, slot discovery, and appointment locking. |
| **Ch. 6** | `2:05 - 2:20` | **Therapist Suite & Telemetry** | Digital procedure countdown timer, patient discomfort tracking, quick observations, and clinical progress logs. |
| **Ch. 7** | `2:20 - 2:26` | **Hospital Administration & Audit Board** | Facility utilization analytics, chamber occupancy rates, and hospital-wide double-booking prevention logs. |
| **Ch. 8** | `2:26 - 2:38` | **Technical Summary & Concluding Card** | Architectural breakdown of Django REST Framework, React 18, Vite, SimpleJWT, and SQLite/PostgreSQL engine. |

---

## 3. High-Resolution Screenshot Catalog

All 14 high-resolution figures are organized in the [`screenshots/`](file:///C:/AyurSutra/demonstration/screenshots/) folder:

| Figure | Image File | Description |
|---|---|---|
| **7.1** | [Figure_7.1_Welcome_screen.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.1_Welcome_screen.png) | AyurSutra welcome portal introducing the clinical operating platform. |
| **7.2** | [Figure_7.2_Role_based_login.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.2_Role_based_login.png) | Authentication screen supporting quick-switch roles and credentials. |
| **7.3** | [Figure_7.3_Vaidya_dashboard.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.3_Vaidya_dashboard.png) | Vaidya clinical dashboard showing active patients, sessions, and alerts. |
| **7.4** | [Figure_7.4_Prakriti_assessment.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.4_Prakriti_assessment.png) | Tridosha constitution evaluation (Vata, Pitta, Kapha) and pulse diagnosis. |
| **7.5** | [Figure_7.5_Marma_visualizer.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.5_Marma_visualizer.png) | Interactive human silhouette for mapping affected Marma energy points. |
| **7.6** | [Figure_7.6_Protocol_builder.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.6_Protocol_builder.png) | Prescribing Purvakarma, Pradhana Karma, and Paschat Karma protocols. |
| **7.7** | [Figure_7.7_Slot_discovery.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.7_Slot_discovery.png) | Grid of conflict-free appointment slots across rooms and qualified therapists. |
| **7.8** | [Figure_7.8_Booking_confirmation.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.8_Booking_confirmation.png) | Active appointment lock confirming reserved Droni chamber and timetable. |
| **7.9** | [Figure_7.9_Therapist_console.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.9_Therapist_console.png) | Live procedure workspace with active countdown timer and discomfort scale. |
| **7.10** | [Figure_7.10_Vitals_and_notes_log.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.10_Vitals_and_notes_log.png) | Form for recording blood pressure, pulse, herbal oils, and therapist notes. |
| **7.11** | [Figure_7.11_Recovery_tracker.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.11_Recovery_tracker.png) | Patient recovery dashboard displaying upcoming therapies and diet guidelines. |
| **7.12** | [Figure_7.12_Profile_and_access.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.12_Profile_and_access.png) | User profile details, emergency contacts, medical history, and permissions. |
| **7.13** | [Figure_7.13_Admin_dashboard_room_utilization.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.13_Admin_dashboard_room_utilization.png) | Facility KPIs: scheduled sessions, chamber occupancy rates, and active cohort. |
| **7.14** | [Figure_7.14_Admin_dashboard_therapist_roster_and_audit_logs.png](file:///C:/AyurSutra/demonstration/screenshots/Figure_7.14_Admin_dashboard_therapist_roster_and_audit_logs.png) | Master session audit roster with scheduling conflict prevention logs. |

---

## 4. Deep-Dive: How AyurSutra Works

### 4.1 Four-Persona Role Architecture
AyurSutra employs strict JWT-backed authorization across 4 distinct user roles:

1. **Vaidya (Ayurvedic Physician):**
   - Conducts Rogi Pariksha (eight-fold Ayurvedic clinical diagnosis).
   - Prescribes multi-stage Panchakarma regimens with specific session doses.
   - Formulates dietary regulations (Pathya / Apathya).
2. **Patient:**
   - Accesses recovery roadmap and prep instructions.
   - Discovers conflict-free therapy appointments and books reservations.
   - Explores Tridosha constitution and interactive Marma body points.
3. **Panchakarma Therapist:**
   - Operates live procedure suite with automated digital timer.
   - Monitors intra-session patient discomfort and tolerance.
   - Logs vital signs (systolic/diastolic BP, pulse rate) and medicated oils used.
4. **Hospital Administrator:**
   - Manages physical chamber suites (Droni, Swedana, Basti) and availability shifts.
   - Configures therapist operating schedules and equipment rosters.
   - Oversees hospital throughput, room occupancy metrics, and audit logs.

### 4.2 Automated Conflict-Free Scheduling Algorithm
The scheduling engine (`backend/scheduling/services/scheduler.py`) solves a multi-resource constraint satisfaction problem:

Given:
- **Patient $P$**, with required therapy **$T$** of duration $D_T$ minutes.
- **Therapist $S$**, operating during shift window $[W_{start}, W_{end}]$ on day $d$.
- **Room $R$**, suitable for therapy $T$, with availability window $[R_{start}, R_{end}]$.
- **Date Range $[D_1, D_2]$** and candidate start time $t$.

A candidate time slot $[t, t + D_T]$ on date $d$ is valid **if and only if**:
$$\text{Shift}(S, d, t, t + D_T) = \text{True} \quad \wedge \quad \text{Available}(R, d, t, t + D_T) = \text{True}$$
$$\wedge \quad \neg \exists \, \text{Session}(P) \cap [t, t + D_T] \quad \wedge \quad \neg \exists \, \text{Session}(S) \cap [t, t + D_T] \quad \wedge \quad \neg \exists \, \text{Session}(R) \cap [t, t + D_T]$$

This mathematical guarantee eliminates double-booking, ensures zero practitioner collisions, and respects chamber sanitization intervals.

---

## 5. Running the Project Locally

### Prerequisites
- Python 3.11+ with virtual environment at `backend/venv`
- Node.js 18+ and npm
- Google Chrome (for automated snapshots & recordings)

### Starting the Backend (Django REST Framework)
```powershell
$env:USE_SQLITE="True"
backend\venv\Scripts\python.exe backend\manage.py runserver 127.0.0.1:8000
```

### Starting the Frontend (React + Vite)
```powershell
npm --prefix frontend run dev -- --host 127.0.0.1 --port 5173
```

### Demo Accounts
| Role | Email | Password |
|---|---|---|
| **Vaidya** | `vaidya@ayursutra.local` | `Panchakarma@123` |
| **Patient** | `patient@ayursutra.local` | `Panchakarma@123` |
| **Therapist** | `therapist@ayursutra.local` | `Panchakarma@123` |
| **Admin** | `admin@ayursutra.local` | `Panchakarma@123` |

---

*AyurSutra — Traditional Ayurvedic Clinical Excellence Powered by Modern Healthcare Architecture.*
