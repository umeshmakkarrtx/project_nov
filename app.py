
from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AWS K3s DevOps Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #0f172a;
            color: white;
            padding: 30px;
        }

        .container {
            max-width: 1100px;
            margin: auto;
        }

        .header {
            background: linear-gradient(135deg, #1d4ed8, #4338ca);
            padding: 35px;
            border-radius: 15px;
            margin-bottom: 25px;
        }

        .header h1 {
            font-size: 30px;
            margin-bottom: 12px;
        }

        .header p {
            color: #dbeafe;
        }

        .status {
            display: inline-block;
            margin-top: 20px;
            padding: 9px 15px;
            background: #166534;
            border-radius: 20px;
            font-size: 13px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 25px;
        }

        .card {
            background: #1e293b;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #334155;
        }

        .card h3 {
            color: #93c5fd;
            margin-bottom: 15px;
        }

        .card p {
            color: #cbd5e1;
            line-height: 1.7;
        }

        .pipeline {
            background: #1e293b;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 25px;
        }

        .pipeline h2 {
            margin-bottom: 20px;
        }

        .stage {
            padding: 15px;
            background: #334155;
            border-radius: 8px;
            margin: 10px 0;
            border-left: 4px solid #22c55e;
        }

        .footer {
            text-align: center;
            color: #94a3b8;
            padding: 20px;
        }

        @media (max-width: 600px) {
            body {
                padding: 15px;
            }

            .header h1 {
                font-size: 23px;
            }
        }
    </style>
</head>

<body>

<div class="container">

    <div class="header">
        <h1>🚀 AWS K3s DevOps Dashboard</h1>
        <p>Automated CI/CD Deployment using GitHub Actions,
           Docker, Terraform and Kubernetes</p>

        <div class="status">
            ● Application Running
        </div>
    </div>

    <div class="grid">

        <div class="card">
            <h3>🐍 Application</h3>
            <p>Python Flask</p>
            <p>Port: 5000</p>
            <p>Status: Running</p>
        </div>

        <div class="card">
            <h3>🐳 Docker</h3>
            <p>Containerized Application</p>
            <p>Image: flask-app</p>
            <p>Status: Configured</p>
        </div>

        <div class="card">
            <h3>☸ Kubernetes</h3>
            <p>Platform: K3s</p>
            <p>Replicas: 2 (configured)</p>
            <p>Status: Configured</p>
        </div>

        <div class="card">
            <h3>☁ AWS</h3>
            <p>Service: EC2</p>
            <p>Infrastructure: Terraform</p>
            <p>Region: us-west-2</p>
        </div>

    </div>

    <div class="pipeline">

        <h2>⚙ CI/CD Pipeline</h2>

        <div class="stage">✓ GitHub - Source Code</div>
        <div class="stage">✓ GitHub Actions - CI/CD</div>
        <div class="stage">✓ Docker - Image Build</div>
        <div class="stage">✓ Docker Hub - Image Storage</div>
        <div class="stage">✓ K3s - Kubernetes Deployment</div>
        <div class="stage">✓ CloudWatch - Monitoring Setup</div>

    </div>

    <div class="card">
        <h3>📊 Application Information</h3>
        <p>Project: AWS K3s DevOps CI/CD</p>
        <p>Version: 1.0</p>
        <p>Last Page Request: {{ time }}</p>
        <p>Health: <span style="color:#4ade80">Healthy</span></p>
    </div>

    <div class="footer">
        Built with Python Flask | AWS | Docker | Kubernetes
    </div>

</div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
