from fastapi import FastAPI

app = FastAPI()

# Dummy data for now (we will connect DB later)
attendance_data = {
    "1": {"present": 18, "total": 20},
    "2": {"present": 15, "total": 20},
}

@app.get("/")
def home():
    return {"message": "Attendance API Running 🚀"}

@app.get("/attendance/{student_id}")
def get_attendance(student_id: str):
    data = attendance_data.get(student_id)

    if not data:
        return {"error": "Student not found"}

    percentage = (data["present"] / data["total"]) * 100

    return {
        "student_id": student_id,
        "present_days": data["present"],
        "total_days": data["total"],
        "attendance_percentage": round(percentage, 2)
    }