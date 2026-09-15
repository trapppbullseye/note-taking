from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="note-taking", desc="Minimalist note-taking app with categories")
@app.route('/api/health') def health(): return jsonify({"app":"note-taking","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
