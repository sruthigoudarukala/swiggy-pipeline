from flask import Flask, jsonify
import subprocess, json, os

app = Flask(__name__)
BASE = r"C:\Users\PAVAN\Documents\n8n_workflow\swiggy_pipeline"

@app.route("/run-pipeline")
def run_pipeline():
    subprocess.run(["python", "01_profiling.py"], cwd=BASE)
    subprocess.run(["python", "02_validation.py"], cwd=BASE)
    with open(os.path.join(BASE, "validation_result.json")) as f:
        result = json.load(f)
    result["gx_report"] = BASE + "\\gx\\uncommitted\\data_docs\\local_site\\index.html"
    return jsonify(result)

@app.route("/status")
def status():
    return jsonify({"server": "running", "pipeline": "swiggy"})

if __name__ == "__main__":
    app.run(port=5050, debug=True)
