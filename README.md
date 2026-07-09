# StudyFlow

## Video Demo

[https://youtu.be/YOUR_VIDEO_LINK_HERE](https://youtu.be/9xx5ioYcPOU)

---

# StudyFlow

StudyFlow is a web-based study planner built with Django and JavaScript that helps students organize their academic work through subjects, assignments, deadlines, and progress tracking. The application allows users to create multiple subjects, add assignments for each subject, monitor upcoming deadlines through a calendar, visualize completion progress, and customize personal settings such as reminder windows and dark mode.

The goal of this project is to provide a clean and distraction-free workspace where students can manage their school tasks efficiently. Instead of keeping assignments scattered across notebooks, messaging applications, or multiple websites, StudyFlow centralizes everything into one responsive dashboard.

The project uses Django as the backend framework for authentication, database management, routing, models, and template rendering. JavaScript is used to provide asynchronous interactions, specifically allowing assignments to be marked as completed without reloading the page. Bootstrap 5 and custom CSS were used to create a modern, mobile-responsive interface.


# Distinctiveness and Complexity

StudyFlow is significantly different from every project completed throughout CS50 Web.

Unlike the Wiki project, StudyFlow is not simply a markdown encyclopedia. Users manage relational academic data that changes dynamically over time. Subjects contain multiple assignments, each assignment has deadlines, completion states, and filtering capabilities.

Unlike Commerce, this project is not an auction or e-commerce website. There are no products, bids, listings, or transactions. Instead, the application focuses entirely on academic productivity and task management.

Unlike Mail, although JavaScript and Fetch API are used, StudyFlow does not function as an email client. JavaScript is used to asynchronously update assignment completion without refreshing the page, improving the overall user experience.

Unlike Network, this project is not a social networking platform. There are no followers, profiles for interaction, likes, or posts. Each user manages only their own academic workspace.

The application is considerably more complex than previous projects because it combines numerous features into a single integrated system.

These include:

- User authentication
- User-specific data ownership
- Subject management
- Assignment management
- Assignment editing
- Assignment deletion
- AJAX completion toggling
- Dashboard statistics
- Progress tracking
- Completion percentage calculations
- Calendar view
- Search functionality
- Assignment filtering
- Assignment sorting
- Pagination
- Dark mode
- User profile settings
- Due-soon reminder customization
- Responsive UI
- Modern component-based interface

The backend also performs numerous calculations before rendering pages. The dashboard computes completed assignments, pending assignments, overdue assignments, upcoming assignments, subject statistics, and completion percentages. The calendar dynamically generates an entire monthly grid while placing assignments on their correct dates.

Filtering assignments requires combining multiple query parameters including search text, completion status, overdue detection, due soon calculation, ordering, and pagination simultaneously.

JavaScript was incorporated to improve usability. Instead of refreshing the page whenever an assignment is marked complete, Fetch API sends an asynchronous POST request to Django, receives a JSON response, and updates only the affected card, including the button, badge, title styling, and card colors.

The project also includes an extensive custom stylesheet that defines reusable components, responsive layouts, dark mode variables, cards, calendars, buttons, forms, statistics, charts, and navigation. Rather than relying entirely on Bootstrap defaults, the application's appearance was heavily customized.

Overall, StudyFlow demonstrates significantly more functionality than any previous CS50 Web project while remaining focused on solving a real-world problem for students.


# File Structure

## manage.py

Django's command-line utility used to run the development server, migrations, and administrative commands.


## studyflow/

Contains the Django project configuration.

### settings.py

Stores application settings including installed apps, middleware, templates, static files, authentication configuration, and database settings.

### urls.py

Contains the project's main URL routes and connects them to the planner application.


## planner/

Main Django application.

### models.py

Defines the database models:

- Subject
- Assignment
- UserProfile

These models establish relationships between users, subjects, and assignments.

### views.py

Contains all application logic including:

- Dashboard
- Subject management
- Assignment management
- Calendar
- Profile settings
- Authentication
- AJAX completion toggle

### urls.py

Defines URL patterns for every page inside the planner application.

### forms.py

Contains Django forms used for registration and profile editing.

### admin.py

Registers models so they can be managed through Django Admin.

### subject_detail.js

Handles asynchronous assignment completion using Fetch API and updates the page without requiring a refresh.


# Templates

The templates directory contains all HTML templates.

### layout.html

Shared base template used throughout the application.

### index.html

Dashboard displaying statistics, upcoming assignments, due soon reminders, and completion charts.

### subjects.html

Displays every subject created by the user.

### subject_detail.html

Displays assignments for a selected subject.

Features include:

- Search
- Filtering
- Sorting
- Pagination
- Assignment creation
- AJAX completion toggle
- Edit/Delete actions

### calendar.html

Displays assignments in a monthly calendar view.

### edit_assignment.html

Allows editing existing assignments.

### login.html

User login page.

### register.html

User registration page.

### profile.html

Allows users to modify:

- Username
- Email
- Reminder window
- Dark mode



# Static Files

## styles.css

Contains the application's complete custom styling including:

- Responsive layouts
- Dashboard
- Calendar
- Cards
- Buttons
- Forms
- Navigation
- Dark mode
- Statistics
- Progress bars



## Database Models

### Subject

Represents a course or class.

Fields include:

- owner
- name
- color
- created_at


### Assignment

Represents an academic task.

Fields include:

- subject
- title
- description
- due_date
- completed
- created_at


### UserProfile

Stores additional user preferences.

Fields include:

- dark_mode
- due_soon_days


# Features

- User registration
- User login/logout
- Subject management
- Assignment creation
- Assignment editing
- Assignment deletion
- Assignment completion toggle using AJAX
- Search assignments
- Filter assignments
- Sort assignments
- Pagination
- Dashboard statistics
- Completion charts
- Due soon reminders
- Overdue detection
- Calendar view
- Responsive design
- Dark mode
- User profile settings


# Technologies Used

Backend

- Python
- Django

Frontend

- HTML
- CSS
- Bootstrap 5
- JavaScript

Database

- SQLite


# Mobile Responsiveness

StudyFlow was designed to work across desktops, tablets, and mobile devices.

The layout automatically adapts using CSS media queries. Navigation, dashboard cards, subject cards, calendars, assignment lists, forms, and buttons resize appropriately for smaller screens while maintaining usability.


# How to Run

Clone the repository.

```
git clone <repository-url>
```

Enter the project folder.

```
cd studyflow
```

Create a virtual environment.

```
python -m venv venv
```

Activate it.

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

Install dependencies.

```
pip install -r requirements.txt
```

Run migrations.

```
python manage.py migrate
```

Start the development server.

```
python manage.py runserver
```

Open your browser.

```
http://127.0.0.1:8000/
```


# Additional Information

StudyFlow was developed as the CS50 Web Programming with Python and JavaScript Final Project.

The application emphasizes organization, usability, and responsiveness while demonstrating Django models, authentication, template inheritance, JavaScript Fetch API, asynchronous updates, database relationships, filtering, pagination, responsive design, and modern UI principles in a single integrated web application.
