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

- Deployed the Flask application on an AWS EC2 Ubuntu instance.
- Configured a Python virtual environment and installed application dependencies.
- Used Gunicorn as the WSGI application server to run the Flask application.
- Configured Nginx as a reverse proxy to handle incoming HTTP and HTTPS requests.
- Created a systemd service to manage the application process.
- Configured domain access using DuckDNS.
- Enabled HTTPS using Certbot and Let's Encrypt SSL certificates.

## Deployment Workflow

The application was deployed on an Ubuntu-based Amazon EC2 instance through the following steps:

1. **EC2 Setup:** Launched and configured an Ubuntu EC2 instance on AWS.
2. **Access Management:** Configured IAM permissions and used AWS Systems Manager (SSM) to manage the EC2 instance.
3. **Application Deployment:** Transferred the Flask application to the EC2 instance and configured the Python environment and dependencies.
4. **Application Server:** Configured Gunicorn to serve the Flask application.
5. **Web Server Configuration:** Set up Nginx as a reverse proxy to handle incoming web requests.
6. **Service Management:** Created and configured a systemd service to manage the application.
7. **Domain Configuration:** Configured a custom domain using DuckDNS.
8. **HTTPS Setup:** Secured the application with HTTPS using Certbot and Let's Encrypt SSL certificates.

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
│
├── app.py
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── todo-app.png
│   └── aws-architecture.png
│
├── .gitignore
└── README.md
```

## Key Learnings

Through this project, I gained hands-on experience in:

- Deploying and hosting a Flask application on AWS EC2.
- Managing Ubuntu Linux servers and executing administrative commands.
- Configuring Gunicorn and Nginx for production application hosting.
- Understanding AWS IAM roles, permissions, and access management.
- Managing EC2 instances using AWS Systems Manager (SSM).
- Configuring systemd services for application process management.
- Setting up custom domain access using DuckDNS.
- Implementing HTTPS and SSL certificates using Certbot.
- Understanding the end-to-end cloud application deployment workflow.

## Deployment Challenges & Technical Solutions

During the deployment of the application on AWS, I worked through several technical configuration tasks to ensure successful application hosting and accessibility.

- **EC2 Access & IAM Permissions:** Configured secure instance access and the required IAM permissions to manage AWS resources.
- **Application Server Setup:** Configured Gunicorn to run the Flask application in a production environment.
- **Nginx Reverse Proxy:** Configured Nginx to forward incoming web requests to the Gunicorn application server.
- **Service Management:** Used systemd to manage the application as a background service.
- **Domain & HTTPS Configuration:** Configured DuckDNS for domain access and implemented HTTPS using Certbot and SSL certificates.
