# Free Stack Deployment Guide (2025)

This guide explains how to deploy the Rental App for free using Render, Neon, Upstash, and Cloudinary.

## Prerequisites
1.  **GitHub Account**: The code must be in a GitHub repository.
2.  **Render Account**: [Sign up](https://render.com)
3.  **Neon Account**: [Sign up](https://neon.tech)
4.  **Upstash Account**: [Sign up](https://upstash.com)
5.  **Cloudinary Account**: [Sign up](https://cloudinary.com)

## Step 1: Cloudinary (Images)
1.  Log in to Cloudinary.
2.  Go to the **Dashboard**.
3.  Copy the **Cloud Name**, **API Key**, and **API Secret**.

## Step 2: Upstash (Redis)
1.  Create a new Redis database in Upstash.
2.  Copy the `REDIS_URL` (it starts with `rediss://`).

## Step 3: Neon (Database)
1.  Create a new Project in Neon.
2.  Copy the **Connection String** (Postgres URL).

## Step 4: Render (Hosting)
1.  Click **New +** -> **Web Service**.
2.  Connect your GitHub repository.
3.  **Name**: `rental-app`
4.  **Runtime**: `Python 3`
5.  **Build Command**: `./build.sh`
6.  **Start Command**: `gunicorn run:app`
7.  **Environment Variables**:
    *   `DATABASE_URL`: (Paste Neon Connection String)
    *   `REDIS_URL`: (Paste Upstash URL)
    *   `CLOUDINARY_CLOUD_NAME`: (From Step 1)
    *   `CLOUDINARY_API_KEY`: (From Step 1)
    *   `CLOUDINARY_API_SECRET`: (From Step 1)
    *   `SECRET_KEY`: (Generate a random string)
    *   `JWT_SECRET_KEY`: (Generate a random string)
    *   `FLASK_APP`: `run.py`

8.  Click **Create Web Service**.

## Step 5: Celery Worker (Optional)
*Note: On the free tier, you might not be able to run a separate worker service continuously. For a demo, you can skip this or run it locally.*
If you need background tasks:
1.  Create a new **Background Worker** on Render.
2.  Connect the same repo.
3.  **Build Command**: `./build.sh`
4.  **Start Command**: `celery -A run.celery worker --loglevel=info`
5.  Add the same Environment Variables.
