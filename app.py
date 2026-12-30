from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

JOBS = [{
    'id': 1,
    'title': 'Data Analyst',
    'location': 'Bengaluru, India',
    'salary': 'Rs. 10,00,000'
}, {
    'id': 2,
    'title': 'Data Scientist',
    'location': 'Delhi, India',
    'salary': 'Rs. 15,00,000'
}, {
    'id': 3,
    'title': 'Frontend Engineer',
    'location': 'Remote'
}, {
    'id': 4,
    'title': 'Backend Engineer',
    'location': 'San Francisco, USA',
    'salary': '$150,000'
}]


@app.route("/")
def hello_jovian():
  return render_template('home.html', jobs=JOBS, company_name='Jovian')


@app.route("/api/jobs")
def list_jobs():
  location = request.args.get("location", "").strip().casefold()
  return jsonify([job for job in JOBS if not location or location in job["location"].casefold()])


@app.route("/api/jobs/<int:job_id>")
def get_job(job_id):
  job = next((job for job in JOBS if job["id"] == job_id), None)
  if job is None:
    return jsonify({"error": "Sample job not found"}), 404
  return jsonify(job)


if __name__ == '__main__':
  app.run(host='0.0.0.0', port=80)  #for Azure
