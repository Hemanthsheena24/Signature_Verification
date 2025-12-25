from flask import Flask, request, render_template, redirect, url_for, session
import cv2
import numpy as np
from skimage.feature import hog
from sklearn.metrics.pairwise import cosine_similarity
import os
from werkzeug.utils import secure_filename

app = Flask(__name__,
            template_folder='../frontend/templates',
            static_folder='../frontend/static')
app.secret_key = 'signature_verification_secret_key_2024'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if email and password:
            session['logged_in'] = True
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error='Please enter both email and password')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

def preprocess_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    resized = cv2.resize(thresh, (128, 128))
    return resized

def extract_hog(image):
    features = hog(image, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2), block_norm='L2-Hys')
    return features

@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/result')
def result_page():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    result = session.get('result')
    similarity = session.get('similarity')
    threshold = session.get('threshold')
    
    if not result:
        return redirect(url_for('index'))
    
    return render_template('result.html', result=result, similarity=similarity, threshold=threshold)

@app.route('/verify', methods=['POST'])
def verify():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    original_file = request.files['original']
    test_file = request.files['test']
    
    if not original_file or not test_file:
        return render_template('index.html', result='No files uploaded')
    
    original_filename = secure_filename(original_file.filename)
    test_filename = secure_filename(test_file.filename)
    
    if not original_filename or not test_filename:
        return render_template('index.html', result='Invalid file names')
    
    original_path = os.path.join(app.config['UPLOAD_FOLDER'], original_filename)
    test_path = os.path.join(app.config['UPLOAD_FOLDER'], test_filename)
    
    try:
        original_file.save(original_path)
        test_file.save(test_path)
    except Exception as e:
        return render_template('index.html', result=f'Failed to save files: {str(e)}')
    
    if not os.path.exists(original_path) or not os.path.exists(test_path):
        return render_template('index.html', result='Files not saved correctly')
    
    image1 = cv2.imread(original_path)
    image2 = cv2.imread(test_path)
    
    if image1 is None or image2 is None:
        # Clean up
        try:
            os.remove(original_path)
            os.remove(test_path)
        except OSError:
            pass
        return render_template('index.html', result='Error loading images')
    
    proc1 = preprocess_image(image1)
    proc2 = preprocess_image(image2)
    
    hog1 = extract_hog(proc1)
    hog2 = extract_hog(proc2)
    
    # Compute similarity using cosine similarity
    similarity = cosine_similarity([hog1], [hog2])[0][0]
    
    # Threshold for decision
    threshold = 0.8  # Adjust as needed
    result = 'Genuine' if similarity >= threshold else 'Forged'
    
    # Store in session
    session['result'] = result
    session['similarity'] = float(similarity)
    session['threshold'] = threshold
    
    # Clean up
    try:
        os.remove(original_path)
        os.remove(test_path)
    except OSError:
        pass
    
    return redirect(url_for('result_page'))

if __name__ == '__main__':
    app.run(debug=True)