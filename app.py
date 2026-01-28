from flask import Flask
import pymongo

app = Flask(__name__)

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["Healthcare"]

@app.route("/")
def home():
    return "Healthcare Appointment System Running"

@app.route("/patients")
def patients():
    return str(list(db.patients.find({}, {"_id": 0})))

@app.route("/doctors")
def doctors():
    return str(list(db.doctors.find({}, {"_id": 0})))

@app.route("/clinics")
def clinics():
    return str(list(db.clinics.find({}, {"_id": 0})))

@app.route("/appointments")
def appointments():
    return str(list(db.appointments.find({}, {"_id": 0})))

@app.route("/appointments/book")
def book_appointment():
    return "This endpoint requires a POST request. Use terminal or Postman to book an appointment."

@app.route("/appointments/cancel/<int:aid>")
def cancel_appointment(aid):
    return f"This endpoint requires a PUT request. Use terminal or Postman to cancel appointment with appointmentId {aid}."

@app.route("/appointments/reschedule/<int:aid>")
def reschedule_appointment(aid):
    return f"This endpoint requires a PUT request. Use terminal or Postman to reschedule appointment with appointmentId {aid}."

@app.route("/medical-history/<int:pid>")
def medical_history(pid):
    return str(list(db.medical_history.find({"patientId": pid}, {"_id": 0})))

@app.route("/feedback/<int:did>")
def feedback(did):
    return str(list(db.feedback.find({"doctorId": did}, {"_id": 0})))

@app.route("/ratings/<int:did>")
def ratings(did):
    return str(list(db.feedback.aggregate([
        {"$match": {"doctorId": did}},
        {"$group": {"_id": "$doctorId", "avgRating": {"$avg": "$rating"}}}
    ])))

@app.route("/notifications/<int:uid>")
def notifications(uid):
    return str(list(db.notifications.find({"userId": uid}, {"_id": 0})))

@app.route("/admin/appointments")
def admin_appointments():
    return str(list(db.appointments.find({}, {"_id": 0})))

app.run(debug=True)
