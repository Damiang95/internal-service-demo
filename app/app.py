from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def env():
    # Determine environment
    prod_flag = os.environ.get("PROD", "false").lower() == "true"
    env_name = "Production" if prod_flag else "Development"

    # Only show relevant app env vars
    debug = os.environ.get("DEBUG", "unknown")
    log_level = os.environ.get("LOG_LEVEL", "unknown")

    html = f"""<!DOCTYPE html>
<html>
<head><title>Internal Service</title></head>
<body>
<h1>This is {env_name} Environment</h1>
<h3>Additional info</h3>
<pre>
DEBUG={debug}
LOG_LEVEL={log_level}
PROD={prod_flag}
</pre>
</body>
</html>"""
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
