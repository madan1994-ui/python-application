import os, yaml, boto3
from flask import Flask, request, render_template, redirect
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)

# Load config
with open('config.yml', 'r') as f:
    config = yaml.safe_load(f)

s3 = boto3.client('s3', region_name=config['aws']['region'])
BUCKET = config['aws']['s3_bucket']

def upload_to_s3(file, filename):
    s3.upload_fileobj(
        file,
        BUCKET,
        config['aws']['s3_folder'] + filename,
        ExtraArgs={'ContentType': file.content_type}
    )
    return f"https://{BUCKET}.s3.{config['aws']['region']}.amazonaws.com/{config['aws']['s3_folder']}{filename}"

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/upload', methods=['POST'])
def upload_work():
    photo = request.files['photo']
    filename = datetime.now().strftime("%Y%m%d%H%M%S_") + secure_filename(photo.filename)
    photo_url = upload_to_s3(photo, filename)
    # Save photo_url + form data to your DB / Excel logic here
    return redirect('/work-report')

# Add your other routes: login, work_report, photo_report etc

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
