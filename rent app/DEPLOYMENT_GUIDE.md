# Rental Marketplace - Beginner's Deployment Guide

## Introduction
This guide will help you deploy the Rental Marketplace application from scratch. We will use Docker to ensure everything runs smoothly on any machine (Windows, Mac, or Linux).

## Prerequisites
Before you begin, make sure you have the following installed:
1.  **Docker Desktop**: Download and install from [docker.com](https://www.docker.com/products/docker-desktop).
2.  **Git**: Download and install from [git-scm.com](https://git-scm.com/downloads).
3.  **Visual Studio Code** (Optional but recommended): For editing code.

## Step 1: Get the Code
Open your terminal (Command Prompt or PowerShell on Windows) and run:
```bash
git clone <your-repo-url>
cd rental-marketplace
```
*(If you don't have a repo yet, just navigate to the folder where you extracted the files)*

## Step 2: Configuration
You need to set up the environment variables.
1.  Look for a file named `.env` in the project root.
2.  Open it and update the values if needed (for local testing, defaults are fine).
    *   `SECRET_KEY`: Change this to a random string for security.
    *   `S3_BUCKET`: Your AWS S3 bucket name (if using S3).
    *   `S3_KEY`: Your AWS Access Key.
    *   `S3_SECRET`: Your AWS Secret Key.

## Step 3: Run with Docker
This is the magic step. Docker will download all dependencies (Python, Postgres, Redis) and set them up for you.

Run this command in your terminal:
```bash
docker-compose up --build
```

**What happens next?**
*   You will see a lot of text scrolling. This is normal!
*   It might take a few minutes the first time.
*   Wait until you see "Listening at: http://0.0.0.0:5000" or similar.

## Step 4: Access the App
Open your web browser and go to:
[http://localhost](http://localhost)

You should see the Rental Marketplace home page!

## Step 5: Create an Admin User
To access the Admin Panel:
1.  Register a new user with email `admin@example.com`.
2.  Go to [http://localhost/admin](http://localhost/admin).
3.  You will have full access to manage Users, Listings, and Bookings.

## Step 6: Testing Features
1.  **Sign Up/Login**: Create accounts to test renter and owner flows.
2.  **List an Item**: Click "List Item" and upload photos.
3.  **Search**: Use the search bar on the home page.
4.  **Book**: Try to book an item.
5.  **Chat**: After booking, use the chat feature to talk to the owner.
6.  **Admin**: Use the admin panel to view the data.

## Troubleshooting
*   **"Port already in use"**: Make sure no other app is using port 5000 or 5432.
*   **Database errors**: Try running `docker-compose down -v` to reset the database (WARNING: deletes all data).

## Deploying to the Cloud (AWS EC2)
1.  Launch an Ubuntu EC2 instance.
2.  Install Docker and Docker Compose on the instance.
3.  Clone your repo to the instance.
4.  Run `docker-compose up -d --build`.
5.  Make sure Security Group allows traffic on port 80.

Enjoy your new Rental Marketplace!
