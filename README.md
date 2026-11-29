# AWS-Based To-Do List Application

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Linux](https://img.shields.io/badge/Linux-Ubuntu-yellow)
![Nginx](https://img.shields.io/badge/Nginx-Web_Server-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)

## Project Overview

A web-based task management application developed using Python and Flask and deployed on Amazon Web Services (AWS).

The application allows users to organize daily tasks, assign priorities, and manage deadlines.

This project demonstrates practical experience in cloud deployment, Linux server administration, web server configuration, and application hosting on AWS.

## Features

- Create and manage tasks.
- Assign priority levels to tasks.
- Set due dates for tasks.
- Store and manage task data using SQLite.

## Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** SQLite
- **Application Server:** Gunicorn
- **Web Server:** Nginx
- **Operating System:** Ubuntu Linux
- **Cloud Platform:** AWS
- **Version Control:** Git and GitHub

## AWS Services & Infrastructure

- **Amazon EC2:** Hosted the application on an Ubuntu instance.
- **AWS IAM:** Managed access permissions.
- **AWS Systems Manager (SSM):** Managed the EC2 instance.

## Deployment & Configuration

- Deployed the Flask application on an AWS EC2 instance.
- Configured Gunicorn as the application server.
- Configured Nginx as a reverse proxy.
- Used systemd to manage the application service.
- Configured domain access using DuckDNS.
- Enabled HTTPS using Certbot and SSL certificates.

## Deployment Workflow

The application was deployed on an Ubuntu-based Amazon EC2 instance using the following process:

1. **EC2 Setup:** Launched and configured an Ubuntu EC2 instance on AWS.
2. **Access Management:** Configured IAM permissions and used AWS Systems Manager (SSM) for instance management.
3. **Application Setup:** Deployed the Flask application and configured its Python environment.
4. **Application Server:** Configured Gunicorn to run the Flask application.
5. **Web Server:** Configured Nginx as a reverse proxy to handle incoming requests.
6. **Service Management:** Used systemd to manage the application service.
7. **Domain Configuration:** Configured a custom domain using DuckDNS.
8. **HTTPS Configuration:** Enabled secure HTTPS access using Certbot and SSL certificates.

## Live Application

[View Live Application](https://to-doo-list.duckdns.org/)

## Screenshots

### Application Preview

![To-Do List Application](screenshots/todo-app.png)

## AWS Architecture

The following diagram illustrates the architecture and deployment flow of the application on AWS.

![AWS Architecture](screenshots/aws-architecture.png)

## Project Structure

```text
To-Do-List/
├── app.py
├── tasks.db
├── static/
│   ├── script.js
│   └── style.css
├── templates/
│   └── index.html
screenshots/
├── todo-app.png
└── aws-architecture.png
├── .gitignore
└── README.md
```

## Key Learnings

Through this project, I gained practical experience in:

- Deploying a Flask application on AWS EC2.
- Linux server administration.
- Configuring Nginx and Gunicorn.
- Managing cloud infrastructure using AWS.
- Using IAM and Systems Manager.
- Configuring domain access and HTTPS.
- Managing application services using systemd.
