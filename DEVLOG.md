# CollegeHQ Development Log

An ongoing record of the development, technical decisions, challenges, and milestones behind CollegeHQ, a free academic management platform designed for college students.

---

## Day 1 | December 15, 2026 | v0.1.0

**Milestone: Project Initialization & Dashboard Prototype**

### Objectives
- Establish the project's purpose and scope.
- Set up the development environment.
- Build the initial dashboard interface.
- Establish a visual identity.

### Completed
- Initialized the CollegeHQ project using Python and Flask.
- Created a Python virtual environment and installed dependencies.
- Established the project directory structure.
- Created reusable HTML templates using Jinja.
- Designed the desktop navigation sidebar.
- Built the dashboard with four academic statistics cards.
- Created individual course grade progress bars.
- Designed the upcoming assignments section.
- Implemented custom heart-shaped checkbox indicators.
- Established the mint green color palette.
- Designed the official CollegeHQ logo.
- Initialized the Git repository and published the initial prototype to GitHub.

### Concepts Learned
- Python virtual environments
- Flask application structure
- Flask routing
- Jinja template inheritance
- Static asset management
- Semantic HTML
- CSS Flexbox and Grid
- CSS custom properties
- Custom checkbox styling
- Git version control

### Challenges & Solutions

| Challenge | Solution |
|---|---|
| Localhost access error | Changed the Flask development server port. |
| Jinja syntax appearing in the browser | Accessed the application through Flask instead of Live Preview. |
| Logo failing to load | Moved image assets into Flask's static directory. |
| Inconsistent dashboard alignment | Implemented CSS Grid and Flexbox. |

**Status:** Complete

---

## Day 2 | December 15, 2026 | v0.1.1

**Milestone: Mobile & Branding Update**

### Objectives
- Make CollegeHQ responsive across screen sizes.
- Implement interactive mobile navigation.
- Strengthen the application's visual identity.
- Prepare promotional materials.

### Completed
- Implemented responsive CSS media queries.
- Created a two-column mobile statistics grid.
- Adapted dashboard sections for smaller screens.
- Designed a dedicated mobile navigation header.
- Developed a functional hamburger menu using JavaScript.
- Implemented animated dropdown navigation.
- Created a two-column mobile navigation grid.
- Integrated a library of 28 SVG icons.
- Added a branded favicon.
- Integrated Open Sauce One typography.
- Included the SIL Open Font License.
- Designed three promotional graphics.
- Created desktop and mobile product previews.
- Synchronized local and remote Git repositories.

### Concepts Learned
- Responsive web design
- CSS media queries
- CSS transitions
- CSS selector specificity and descendant selectors
- JavaScript functions
- DOM manipulation
- CSS class toggling
- Custom web fonts using @font-face
- Font licensing
- Git branch divergence
- Amending commits
- Git rebasing

### Challenges & Solutions

| Challenge | Solution |
|---|---|
| Mobile horizontal overflow | Adjusted container sizing and box-sizing. |
| Navigation overlapping the mobile header | Repositioned the sidebar into the document flow. |
| Abrupt dropdown behavior | Implemented CSS transitions using max-height. |
| Duplicate mobile logo | Corrected the CSS descendant selector. |
| Navigation items not forming a grid | Restored the semantic nav container and corrected grid column definitions. |
| Divergent Git branches | Amended the local commit and rebased onto the remote branch. |

**Status:** Complete

**Commit:** 365bdb0

---

## Upcoming | v0.2.0

**Milestone: Dynamic Data & Application Functionality**

### Planned Tasks
- [ ] Create Python data structures for courses.
- [ ] Create Python data structures for assignments.
- [ ] Pass dynamic data through Flask routes.
- [ ] Generate dashboard components using Jinja loops.
- [ ] Implement functional navigation routes.
- [ ] Create individual application pages.
- [ ] Prepare the application for database integration.

**Status:** Not started

---

## Day 3 | December 16, 2026
### v0.1.2 – Dashboard Expansion & Navigation

**Completed**
- Expanded the dashboard to a 4–2–2 widget layout.
- Added a Reminders widget with completion checkboxes and add, edit, and delete icons.
- Added a Today's Classes widget with a timeline-style layout.
- Created seven additional page templates.
- Implemented Flask routes for all navigation pages.
- Connected sidebar navigation using Jinja's `url_for()`.
- Connected the dashboard calendar shortcut.
- Tested desktop and mobile layouts and page navigation.

**Concepts Learned**
- Flask routing and endpoint names.
- Jinja template inheritance and block syntax.
- Nested Flexbox layouts.
- CSS border styling for timeline indicators.
- Fixed-width flex items and `flex-shrink`.
- Managing default browser margins.

**Challenges Resolved**
- Inconsistent spacing between dashboard sections.
- Excessive class card height caused by default element margins.
- Misaligned timeline cards caused by varying time-label widths.
- Jinja template errors caused by unclosed content blocks.

**Current Limitations**
- Dashboard data remains hardcoded.
- Additional pages are placeholders.
- Reminder management buttons are not yet functional.
- Data persistence has not been implemented.

---

### v0.1.3 – Navigation Refinement

**Completed**
- Implemented dynamic active navigation states using Jinja conditionals.
- Added full-item hover effects with smooth transitions.
- Restructured sidebar navigation to make entire navigation items clickable.
- Refined navigation styling and alignment.

**Concepts Learned**
- Jinja conditional statements.
- Flask's `request.endpoint`.
- CSS specificity and combined class selectors.
- Semantic anchor elements and clickable navigation containers.

**Next Milestone: v0.2.0**
- Transition from hardcoded HTML to dynamic Python data.
- Implement Jinja loops for dashboard widgets.
- Begin developing functional academic management tools.

---

## Day 4 | December 17, 2026

**Version: v0.2.0 (In Development)**

### Development
- Implemented dynamic course, assignment, reminder, and schedule data.
- Added automatic date and daily schedule filtering.
- Implemented upcoming assignment calculations.
- Refactored backend logic into reusable helper functions.
- Implemented credit-weighted semester GPA calculations.
- Introduced academic history data.
- Added automatic earned credits and credits in progress.
- Implemented live cumulative GPA calculations, including current semester grades.
- Completed regression and acceptance testing.

### Design
- Refined dashboard statistics and information hierarchy.

### Business & Branding
- Purchased the official CollegeHQ domain: mycollegehq.com.
- Published founder introduction content.
- Conducted preliminary trademark research.

### Next Steps
- Begin individual page development.
- Build the Courses page.
- Continue developing v0.2.0.