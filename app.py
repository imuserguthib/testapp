from flask import Flask, request
import time

app = Flask(__name__)


@app.route("/")
def index():
    q = request.args.get("q", "")       
    id_param = request.args.get("id")   

    # --- XSS reflection ---
    xss_block = ""
    if q:
        xss_block = f"<div class='card'><h3>🔍 XSS Test Output</h3><p>You searched for: <b>{q}</b></p></div>"

    # --- SQLi simulation ---
    sqli_block = ""
    if id_param is not None:
        unsafe_query = f"SELECT * FROM products WHERE id = {id_param};"
        lower_payload = id_param.lower()

        if any(sym in lower_payload for sym in ["'", '"', " or ", " and ", "sleep", "--"]):
            error_msg = (
                "you have an error in your sql syntax; near "
                f"'{id_param}' in query {unsafe_query}"
            )
            sqli_block = f"""
                <div class='card error'>
                    <h3>💥 SQL Injection Triggered</h3>
                    <p><b>Query:</b> <code>{unsafe_query}</code></p>
                    <p class='danger'>{error_msg}</p>
                </div>
            """
        else:
            sqli_block = f"""
                <div class='card'>
                    <h3>📦 Product Lookup</h3>
                    <p><b>Query:</b> <code>{unsafe_query}</code></p>
                    <p>Product found: <b>Test Item for id={id_param}</b></p>
                </div>
            """

    return f"""
    <html>
    <head>
        <title>Vulnerable Test Site</title>
        <style>
            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}

            body {{
                background: #f5f7fb;
                color: #1f2933;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                padding: 0;
            }}

            a {{
                color: #2563eb;
                text-decoration: none;
            }}
            a:hover {{
                text-decoration: underline;
            }}

            /* Navbar */
            .navbar {{
                width: 100%;
                background: #ffffff;
                border-bottom: 1px solid #e5e7eb;
                box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
                position: sticky;
                top: 0;
                z-index: 10;
            }}

            .nav-inner {{
                max-width: 1000px;
                margin: 0 auto;
                padding: 12px 20px;
                display: flex;
                align-items: center;
                justify-content: space-between;
            }}

            .nav-brand {{
                display: flex;
                align-items: center;
                gap: 8px;
                font-weight: 600;
                font-size: 1.1rem;
                color: #111827;
            }}

            .nav-brand span.logo-badge {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                width: 28px;
                height: 28px;
                border-radius: 999px;
                background: #2563eb;
                color: white;
                font-size: 0.9rem;
            }}

            .nav-links {{
                display: flex;
                gap: 18px;
                font-size: 0.95rem;
            }}

            .nav-links a {{
                color: #4b5563;
            }}

            .nav-links a:hover {{
                color: #111827;
            }}

            .badge-danger {{
                font-size: 0.75rem;
                padding: 3px 8px;
                border-radius: 999px;
                background: #fee2e2;
                color: #b91c1c;
                border: 1px solid #fecaca;
            }}

            /* Layout */
            .page-wrapper {{
                padding: 24px 16px 40px;
            }}

            .container {{
                max-width: 1000px;
                margin: auto;
            }}

            h1 {{
                font-size: 2rem;
                color: #111827;
                margin-bottom: 8px;
            }}

            .subtitle {{
                color: #6b7280;
                margin-bottom: 20px;
                font-size: 0.98rem;
            }}

            h2 {{
                color: #111827;
                margin-top: 28px;
                margin-bottom: 8px;
                font-size: 1.1rem;
            }}

            ul {{
                line-height: 1.7;
                padding-left: 20px;
                margin-bottom: 8px;
            }}

            .grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
                gap: 16px;
                margin-top: 12px;
            }}

            .card {{
                background: #ffffff;
                padding: 18px 18px 16px;
                border-radius: 10px;
                border: 1px solid #e5e7eb;
                box-shadow: 0 2px 4px rgba(15, 23, 42, 0.03);
            }}

            .card h3 {{
                font-size: 1rem;
                margin-bottom: 6px;
                color: #111827;
            }}

            .card p {{
                font-size: 0.92rem;
                color: #4b5563;
            }}

            .card-list {{
                margin-top: 6px;
                font-size: 0.9rem;
            }}

            code {{
                background: #f3f4f6;
                padding: 2px 6px;
                border-radius: 4px;
                color: #111827;
                font-size: 0.85rem;
            }}

            .error {{
                border-left: 3px solid #ef4444;
            }}

            .danger {{
                color: #b91c1c;
                font-weight: 600;
                margin-top: 6px;
            }}

            .footer {{
                margin-top: 32px;
                font-size: 0.8rem;
                color: #6b7280;
            }}

            .footer p {{
                line-height: 1.4;
            }}

            @media (max-width: 640px) {{
                .nav-inner {{
                    flex-direction: column;
                    align-items: flex-start;
                    gap: 6px;
                }}
            }}
        </style>
    </head>

    <body>
        <div class="navbar">
            <div class="nav-inner">
                <div class="nav-brand">
                    <span class="logo-badge">S</span>
                    <span>ScanIt Test Lab</span>
                </div>
                <div class="nav-links">
                    <a href="/">Overview</a>
                    <a href="/?q=%3Cscript%3Ealert(1)%3C/script%3E">XSS Test</a>
                    <a href="/?id=1' OR '1'='1">SQLi Test</a>
                    <a href="/admin">Admin Panel</a>
                    <span class="badge-danger">Local use only</span>
                </div>
            </div>
        </div>

        <div class="page-wrapper">
            <div class="container">
                <h1>🛡️ Vulnerable Test Site for ScanIt</h1>
                <p class="subtitle">
                    A controlled demo application with intentional vulnerabilities for testing your web vulnerability scanner.
                </p>

                <div class="grid">
                    <div class="card">
                        <h3>Test Coverage</h3>
                        <p>This page is designed to be compatible with your existing modules:</p>
                        <ul class="card-list">
                            <li>⚡ <b>XSS:</b> reflected <code>q</code> parameter</li>
                            <li>💉 <b>SQL Injection:</b> simulated DB errors using <code>id</code></li>
                            <li>🧱 <b>Headers:</b> no security headers set</li>
                            <li>🔐 <b>Admin endpoints:</b> <code>/admin</code>, <code>/config</code>, <code>/dashboard</code>, <code>/backup</code></li>
                        </ul>
                    </div>

                    <div class="card">
                        <h3>Quick Test Links</h3>
                        <ul class="card-list">
                            <li><a href="/?q=hello">Normal search – <code>?q=hello</code></a></li>
                            <li><a href="/?q=%3Cscript%3Ealert(1)%3C/script%3E">XSS attack payload</a></li>
                            <li><a href="/?id=1">SQL normal lookup – <code>?id=1</code></a></li>
                            <li><a href="/?id=1' OR '1'='1">SQL injection payload – <code>?id=1' OR '1'='1</code></a></li>
                        </ul>
                    </div>
                </div>

        {xss_block}
        {sqli_block}

                <div class="footer">
                    <p>⚠️ This application is intentionally insecure and must only be used in isolated, local environments for learning and testing purposes.</p>
                </div>
            </div>
        </div>
    </body>
    </html>

    """

from flask import request

@app.route("/login", methods=["GET", "POST"])
def login_page():
    username = request.values.get("username", "")
    password = request.values.get("password", "")

    # For your scanners:
    q = request.args.get("q", "")       # XSS scanner uses ?q=<script>alert(1)</script>
    id_param = request.args.get("id")   # SQLi scanner uses ?id=PAYLOAD

    sql_block = ""
    xss_block = ""
    login_status = ""

    # --------- XSS: reflect q directly (your xss.py will catch this) ----------
    if q:
        xss_block = f"""
        <div class='alert info'>
            <b>Reflected debug parameter:</b> <span>{q}</span>
        </div>
        """

    # --------- SQLi: simulate vulnerable query on id_param ----------
    if id_param is not None:
        unsafe_query = f"SELECT * FROM users WHERE id = {id_param};"
        lower_payload = id_param.lower()

        # If payload contains typical injection patterns → simulate MySQL error
        if any(sym in lower_payload for sym in ["'", '"', " or ", " and ", "sleep", "--", "1=1"]):
            sql_block = f"""
            <div class='alert error'>
                <b>SQL Error:</b> you have an error in your sql syntax;
                check the manual that corresponds to your MySQL server version
                for the right syntax to use near '<code>{id_param}</code>' at line 1.<br>
                <div style="margin-top:6px;">
                    <b>Query:</b> <code>{unsafe_query}</code>
                </div>
            </div>
            """
        else:
            sql_block = f"""
            <div class='alert success'>
                <b>Query OK:</b> <code>{unsafe_query}</code>
            </div>
            """

    # --------- Fake login logic (still intentionally weak) ----------
    if request.method == "POST":
        if username == "admin" and password == "admin123":
            login_status = """
            <div class='alert success'>
                <b>Login Successful!</b> Welcome admin.
            </div>
            """
        else:
            login_status = """
            <div class='alert error'>
                Invalid username or password.
            </div>
            """

    # ------------------ HTML + CSS (light + professional) ------------------
    return f"""
    <html>
    <head>
        <title>Vulnerable Login</title>
        <style>
            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}

            body {{
                background: #f5f7fb;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                color: #111827;
            }}

            .navbar {{
                width: 100%;
                background: #ffffff;
                border-bottom: 1px solid #e5e7eb;
                box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
                position: sticky;
                top: 0;
                z-index: 10;
            }}

            .nav-inner {{
                max-width: 900px;
                margin: 0 auto;
                padding: 12px 20px;
                display: flex;
                align-items: center;
                justify-content: space-between;
            }}

            .nav-brand {{
                display: flex;
                align-items: center;
                gap: 8px;
                font-weight: 600;
                font-size: 1.05rem;
            }}

            .logo-badge {{
                width: 28px;
                height: 28px;
                border-radius: 999px;
                background: #2563eb;
                color: #ffffff;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                font-size: 0.9rem;
            }}

            .nav-links {{
                display: flex;
                gap: 16px;
                font-size: 0.9rem;
            }}

            .nav-links a {{
                color: #4b5563;
                text-decoration: none;
            }}

            .nav-links a:hover {{
                color: #111827;
                text-decoration: underline;
            }}

            .page-wrapper {{
                padding: 40px 16px;
            }}

            .container {{
                max-width: 420px;
                margin: 0 auto;
            }}

            h2 {{
                text-align: center;
                margin-bottom: 20px;
                font-size: 1.4rem;
            }}

            label {{
                display: block;
                margin-top: 15px;
                color: #374151;
                font-weight: 500;
            }}

            input {{
                width: 100%;
                padding: 10px;
                margin-top: 5px;
                border-radius: 6px;
                border: 1px solid #d1d5db;
                font-size: 1rem;
            }}

            button {{
                width: 100%;
                padding: 11px;
                margin-top: 20px;
                border: none;
                border-radius: 6px;
                background: #2563eb;
                color: white;
                font-size: 1rem;
                cursor: pointer;
            }}

            button:hover {{
                background: #1d4ed8;
            }}

            .alert {{
                margin-top: 16px;
                padding: 10px 12px;
                border-radius: 8px;
                font-size: 0.88rem;
            }}

            .alert.error {{
                background: #fee2e2;
                color: #b91c1c;
                border: 1px solid #fecaca;
            }}

            .alert.success {{
                background: #dcfce7;
                color: #166534;
                border: 1px solid #bbf7d0;
            }}

            .alert.info {{
                background: #e0f2fe;
                color: #075985;
                border: 1px solid #bae6fd;
            }}

            code {{
                background: #f3f4f6;
                padding: 2px 4px;
                border-radius: 4px;
                font-size: 0.8rem;
            }}

            .note {{
                margin-top: 18px;
                font-size: 0.8rem;
                color: #6b7280;
                line-height: 1.4;
            }}

            .danger {{
                color: #b91c1c;
                font-weight: 600;
            }}
        </style>
    </head>

    <body>
        <div class="navbar">
            <div class="nav-inner">
                <div class="nav-brand">
                    <span class="logo-badge">S</span>
                    <span>ScanIt Test Lab</span>
                </div>
                <div class="nav-links">
                    <a href="/">Home</a>
                    <a href="/login">Login</a>
                    <a href="/admin">Admin</a>
                </div>
            </div>
        </div>

        <div class="page-wrapper">
            <div class="container">
                <h2>🔐 Vulnerable Login Page</h2>

                <form method="POST">
                    <label>Username</label>
                    <input name="username" type="text" placeholder="Enter username">

                    <label>Password</label>
                    <input name="password" type="password" placeholder="Enter password">

                    <button type="submit">Login</button>
                </form>

                {login_status}
                {sql_block}
                {xss_block}

                <p class="note">
                    ⚠️ <span class="danger">Security note:</span> This page is intentionally vulnerable.<br>
                    • Your SQLi scanner will use the <code>id</code> parameter in the URL (e.g. <code>/login?id=1' OR '1'='1</code>).<br>
                    • Your XSS scanner will use the <code>q</code> parameter (e.g. <code>/login?q=&lt;script&gt;alert(1)&lt;/script&gt;</code>).
                </p>
            </div>
        </div>
    </body>
    </html>
    """


@app.route("/admin")
def admin_panel():
    # No auth at all -> should be detected as "Real admin path"
    return """
    <html>
      <body>
        <h2>Admin Panel</h2>
        <p>This is a fake admin panel. No authentication is required.</p>
        <p>Example configs:<br>
           - admin_user: admin<br>
           - admin_email: admin@example.com<br>
        </p>
      </body>
    </html>
    """


@app.route("/config")
def config():
    # Mimic sensitive config leak
    return """
    <html>
      <body>
        <h2>Config Leak</h2>
        <pre>
        DEBUG = True
        SECRET_KEY = "this_is_not_secure"
        DB_PASSWORD = "root123"
        </pre>
        <p>This should be treated as a sensitive configuration path.</p>
      </body>
    </html>
    """


@app.route("/dashboard")
def dashboard():
    return """
    <html>
      <body>
        <h2>Dashboard</h2>
        <p>Internal dashboard page. No login protection here.</p>
      </body>
    </html>
    """


@app.route("/backup")
def backup():
    return """
    <html>
      <body>
        <h2>Backup File</h2>
        <p>This simulates an exposed backup file (e.g., backup.sql or backup.zip).</p>
        <p>Fake content:<br>
           user: admin | pass: admin123<br>
           user: test  | pass: test123
        </p>
      </body>
    </html>
    """


# ---------------------- Custom 404 for baseline ------------------------

@app.errorhandler(404)
def not_found(e):
    # Baseline 404 page that admin_pannel.py uses for comparison
    return """
    <html>
      <body>
        <h2>404 - Not Found</h2>
        <p>The page you are looking for does not exist.</p>
      </body>
    </html>
    """, 404


# ---------------------- Run app ---------------------------------------

if __name__ == "__main__":
    # No extra security headers added on purpose
    app.run(host="0.0.0.0", port=5000, debug=True)
