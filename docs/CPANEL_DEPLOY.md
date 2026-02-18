# Deploy Segecha Logistics to cPanel

This guide walks you through uploading and running the Flask app on cPanel hosting.

## Prerequisites

- cPanel account with **Python** support (many hosts have "Setup Python App" or "Application Manager").
- Your domain or subdomain pointed to this hosting (e.g. `logistics.yourdomain.com` or `yourdomain.com`).

---

## Step 1: Upload the project

**Option A: File Manager**

1. Log in to **cPanel** → **File Manager**.
2. Go to the folder where the app should live (e.g. `public_html` for the main site, or a subfolder like `public_html/segecha` for a subdomain).
3. Upload a **ZIP** of the project (create it locally from the `segecha-logistics` folder, **excluding** `venv`, `.venv`, and `__pycache__`).
4. In File Manager, right‑click the ZIP → **Extract**.

**Option B: Git (if your host allows)**

1. In File Manager or via SSH, go to the desired directory (e.g. `public_html` or `public_html/segecha`).
2. Run:
   ```bash
   git clone https://github.com/Ezana-Group/segecha-logistics.git .
   ```
   (Use `.` only if the folder is empty and should contain the app.)

---

## Step 2: Create the Python app in cPanel

1. In cPanel, open **Setup Python App** (or **Application Manager** / **Passenger**).
2. Click **Create Application**.
3. Set:
   - **Python version:** 3.8 or higher (e.g. 3.10).
   - **Application root:** path to the folder that contains `app.py` and `passenger_wsgi.py`  
     (e.g. `segecha-logistics` or `public_html` if you extracted there).
   - **Application URL:** the domain or subdomain (e.g. `logistics.yourdomain.com` or `/`).
   - **Application startup file:** `passenger_wsgi.py` (if the form asks for it).
4. Save. cPanel will create a virtual environment and may add or update `.htaccess`.

---

## Step 3: Install dependencies

Use the **Run script** / **Run pip** option in the Python app screen, or **Terminal** in cPanel (or SSH):

1. Go to the application directory, e.g.:
   ```bash
   cd ~/public_html/segecha-logistics
   ```
   (Use your real path from Step 2.)

2. Activate the virtualenv (cPanel often shows the exact command in the Python app page), e.g.:
   ```bash
   source /home/YOUR_CPANEL_USER/virtualenv/segecha-logistics/3.10/bin/activate
   ```
   Replace `YOUR_CPANEL_USER` and the path with what cPanel shows.

3. Install packages:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. If you use PostgreSQL in production, set `DATABASE_URL` (Step 5) and run migrations:
   ```bash
   flask db upgrade
   ```
   If you use SQLite only, ensure the `instance` folder exists and is writable (see Step 4).

---

## Step 4: Writable folders (SQLite)

If you use the default SQLite database:

1. In the app directory, create an `instance` folder if it doesn’t exist.
2. Set permissions so the web server can write there (e.g. 755 or 775; your host may suggest 755 for the app and 775 for `instance`). You can do this in File Manager (Right‑click → Change Permissions) or via SSH.

The app will create `instance/database.db` on first run.

---

## Step 5: Environment variables

In the cPanel **Setup Python App** (or **Application Manager**) screen, add **Environment variables** for your app, for example:

| Variable          | Example / note |
|-------------------|----------------|
| `SECRET_KEY`      | Long random string (e.g. from a password generator). |
| `ADMIN_EMAIL`     | Admin login email. |
| `ADMIN_PASSWORD`  | Strong admin password. |
| `DATABASE_URL`    | Only if you use MySQL/PostgreSQL (e.g. `mysql://user:pass@localhost/dbname`). Leave unset to use SQLite. |
| `MAIL_SERVER`     | e.g. `smtp.gmail.com`. |
| `MAIL_PORT`       | e.g. `587`. |
| `MAIL_USERNAME`   | Your email. |
| `MAIL_PASSWORD`   | App password (e.g. Gmail app password). |
| `MAIL_USE_TLS`    | `True`. |
| `WHATSAPP_NUMBER` | Optional. |

Then **restart** the application from the same Python app page.

---

## Step 6: Restart and test

1. In **Setup Python App** / **Application Manager**, click **Restart** (or **Restart Application**).
2. Open your site in the browser (e.g. `https://logistics.yourdomain.com`).
3. Try:
   - Home, About, Services, Quote, Contact.
   - Admin: `/admin/login` with `ADMIN_EMAIL` and `ADMIN_PASSWORD`.

---

## Troubleshooting

- **500 or “Application error”**  
  Check the app’s **error log** in cPanel (e.g. **Errors** or the log path shown in Setup Python App). Fix missing env vars, wrong paths, or import errors.

- **Database errors**  
  If using SQLite: ensure `instance` exists and is writable. If using MySQL/PostgreSQL: create the database and user in cPanel **MySQL** / **PostgreSQL**, then set `DATABASE_URL` and run `flask db upgrade`.

- **Static files (CSS/JS) not loading**  
  Confirm the app URL in cPanel matches how you’re opening the site (with or without subfolder). Ensure `static/` was uploaded and that no `.htaccess` is blocking `/static/`.

- **Passenger / startup file**  
  The app entry point is `passenger_wsgi.py`, which exposes the Flask app as `application`. Don’t remove or rename it unless you change the cPanel startup file to match.

---

## Quick checklist

- [ ] Project uploaded (ZIP or Git) and extracted.
- [ ] Python app created in cPanel with correct app root and URL.
- [ ] Startup file set to `passenger_wsgi.py` if required.
- [ ] Virtualenv activated; `pip install -r requirements.txt` run.
- [ ] `instance` folder created and writable (if using SQLite).
- [ ] Env vars set (at least `SECRET_KEY`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`; mail if needed).
- [ ] Application restarted and site tested in the browser.
