# 🌿 CollegeHQ

**Your academic life, all in one place.**

![Version](https://img.shields.io/badge/version-0.1.3-43866B)
![Status](https://img.shields.io/badge/status-in%20development-B8E8D0)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)

## About

CollegeHQ is an academic productivity platform designed to help college students organize their coursework, track their academic performance, manage assignments, and stay on top of their schedules.

Built for students, by a student, CollegeHQ aims to simplify academic organization through a clean, intuitive, and customizable interface.

**Less chaos. More college.**

## Current Features

### Dashboard
- Personalized welcome message
- Responsive 4–2–2 widget layout
- Cumulative GPA overview
- Semester GPA overview
- Credits earned
- Upcoming assignment count
- Individual course grades with progress bars
- Upcoming assignments with completion checkboxes
- Today's Classes widget with timeline-style class entries
- Reminders widget with completion checkboxes and management controls
- Calendar navigation shortcut
- Dynamic dashboard statistics
- Automatic credit-weighted GPA calculations
- Live cumulative GPA projections
- Academic history and earned credit tracking
- Daily class schedule filtering
- Upcoming assignment tracking

### Navigation
- Dashboard
- Assignments
- Courses
- Grades
- GPA
- Calendar
- Schedule
- Settings

- Dynamic active-page highlighting
- Fully clickable navigation items
- Smooth hover transitions

All eight pages are connected through Flask routing and Jinja template inheritance.

### User Interface
- Responsive desktop and mobile layouts
- Desktop sidebar navigation
- Animated mobile navigation menu
- Custom CollegeHQ branding
- Mint and sage color palette
- Open Sauce One typography
- SVG interface icons
- Custom heart-shaped completion indicators
- Custom favicon
- Light and dark mode with persistent preferences

## Current Development Status

CollegeHQ is currently in early development.

The dashboard interface and navigation system have been implemented. Academic information is currently displayed using fictional sample data, and the additional pages serve as placeholders for future functionality.

Reminder management, persistent storage, and user authentication have not yet been implemented.

## Planned Features

- Dynamic course and assignment management
- Interactive academic calendar
- Personalized class schedules
- Functional reminder management
- Persistent database storage
- User accounts and authentication
- Customizable dashboard widgets
- Custom course colors
- Light and dark modes
- Personalized themes
- Study timer
- Academic notes
- Data import and export
- Mobile application

## Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Interactive interface elements |
| Python | Backend development |
| Flask | Web application framework |
| Jinja2 | Dynamic HTML templating |
| SQLite (planned) | Database storage |
| Git & GitHub | Version control |
| Canva | Branding and graphic design |

## Getting Started

### Prerequisites

- Python 3
- Git
- A web browser

### Installation

Clone the repository:

```bash
git clone https://github.com/jocelyn-a-lee/CollegeHQ.git
cd CollegeHQ
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the local development URL displayed in your terminal.

## Project Structure

```text
CollegeHQ/
├── app.py
├── requirements.txt
├── README.md
├── DEVLOG.md
├── .gitignore
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   ├── fonts/
│   └── images/
│       ├── icons/
│       ├── logo.png
│       └── favicon.png
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── assignments.html
    ├── courses.html
    ├── grades.html
    ├── gpa.html
    ├── calendar.html
    ├── schedule.html
    └── settings.html
```

## Development Roadmap

| Version | Milestone | Status |
|---|---|---|
| v0.1.0 | Initial dashboard prototype | Complete |
| v0.1.1 | Mobile responsiveness and branding | Complete |
| v0.1.2 | Dashboard expansion and page navigation | Complete |
| v0.1.3 | Navigation refinement | Complete |
| v0.2.0 | Dynamic data and page functionality | Up next |
| v0.3.0 | Database integration | Planned |
| v0.4.0 | Academic calculations | Planned |
| v0.5.0 | User accounts and authentication | Planned |
| v0.9.0 | Beta testing | Planned |
| v1.0.0 | Public web application launch | Planned |
| Future | Mobile application | Planned |

## Development Log

Follow the development of CollegeHQ, including new features, technical challenges, lessons learned, and upcoming milestones in the [Development Log](DEVLOG.md).

## Design Philosophy

CollegeHQ is built around three core principles:

- **Simplicity:** Academic organization should reduce stress, not create more of it.
- **Accessibility:** Students should have access to useful academic productivity tools.
- **Personalization:** Every student's academic experience is different, and their workspace should reflect that.

The interface combines soft colors, minimal layouts, and intuitive navigation to create a functional and welcoming academic workspace.

## Typography

CollegeHQ uses Open Sauce One, an open-source typeface distributed under the SIL Open Font License.

[Open Sauce Fonts](https://github.com/marcologous/Open-Sauce-Fonts)

The font license is included in the project's static fonts directory.

## Follow the Development

Stay up to date with development progress, feature previews, and future announcements.

- [Instagram — @collegehq_app](https://www.instagram.com/collegehq_app/)
- [GitHub Repository](https://github.com/jocelyn-a-lee/CollegeHQ)
- [Development Log](DEVLOG.md)

## Developer

Created and developed by Jocie Lee.

CollegeHQ began as a personal academic organization system built in Google Sheets and evolved into an independent software development project with the goal of helping other students manage their academic lives.

This project also serves as a hands-on exploration of full-stack development, software engineering, user interface design, and product development.

---

**CollegeHQ | Your academic life, all in one place. 🌿**

Currently in development.