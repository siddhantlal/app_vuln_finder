import os
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

# --- CONFIGURATION ---
UPLOAD_FOLDER = '/tmp/uploads'
GHIDRA_HEADLESS = os.environ.get('GHIDRA_HEADLESS_PATH', '/opt/ghidra/support/analyzeHeadless')
PROJECT_PATH = "/tmp/ghidra_projects"
SCRIPT_DIR = "/app"
SCRIPT_NAME = "HeadlessDecompiler.java"

if not os.path.exists(UPLOAD_FOLDER): os.makedirs(UPLOAD_FOLDER)
if not os.path.exists(PROJECT_PATH): os.makedirs(PROJECT_PATH)

@app.route('/analyze', methods=['POST'])
def analyze_sync():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    # 1. Decompile
    try:
        c_code = run_ghidra_decompile(filepath)
    except Exception as e:
        return jsonify({"error": "Decompilation failed", "details": str(e)}), 500
    
    # 2. RETURN CODE DIRECTLY (No Webhooks!)
    return jsonify({
        "status": "Success",
        "filename": file.filename,
        "source_code": c_code[:95000] 
    })

def run_ghidra_decompile(filepath):
    # (Keep your existing Decompile logic exactly the same as before)
    if not os.path.exists(PROJECT_PATH): os.makedirs(PROJECT_PATH)
    command = [
        GHIDRA_HEADLESS, PROJECT_PATH, "TempProject",
        "-import", filepath, 
        "-scriptPath", SCRIPT_DIR,
        "-postScript", SCRIPT_NAME,
        "-deleteProject", 
        "-analysisTimeoutPerFile", "300" 
    ]
    try:
        result = subprocess.check_output(command, stderr=subprocess.STDOUT)
        output = result.decode('utf-8')
        start_marker = "--- START DECOMPILATION ---"
        end_marker = "--- END DECOMPILATION ---"
        if start_marker in output and end_marker in output:
            start_idx = output.find(start_marker) + len(start_marker)
            end_idx = output.find(end_marker)
            return output[start_idx:end_idx].strip()
        else:
            raise Exception("Markers not found in Ghidra output.")
    except subprocess.CalledProcessError as e:
        raise Exception(f"Ghidra Crashed: {e.output.decode('utf-8')}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)