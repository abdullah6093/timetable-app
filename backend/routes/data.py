from flask import Blueprint, jsonify

data_bp = Blueprint('data', __name__)


@data_bp.route('/defaults', methods=['GET'])
def get_defaults():
    """Returns a sample college dataset to pre-fill the form."""
    return jsonify({
        "courses": [
            {"name": "Data Structures", "teacher": "Dr. Ahmed", "student_group": "SE-15A", "lectures_per_week": 3, "has_lab": True},
            {"name": "Operating Systems", "teacher": "Dr. Khan", "student_group": "SE-15A", "lectures_per_week": 3, "has_lab": False},
            {"name": "Database Systems", "teacher": "Dr. Fatima", "student_group": "SE-15A", "lectures_per_week": 2, "has_lab": True},
            {"name": "Software Engineering", "teacher": "Dr. Ali", "student_group": "SE-15A", "lectures_per_week": 2, "has_lab": False},
            {"name": "Computer Networks", "teacher": "Dr. Hassan", "student_group": "SE-15A", "lectures_per_week": 2, "has_lab": False},
            {"name": "Data Structures", "teacher": "Dr. Ahmed", "student_group": "SE-15B", "lectures_per_week": 3, "has_lab": True},
            {"name": "Operating Systems", "teacher": "Dr. Khan", "student_group": "SE-15B", "lectures_per_week": 3, "has_lab": False},
            {"name": "Database Systems", "teacher": "Dr. Fatima", "student_group": "SE-15B", "lectures_per_week": 2, "has_lab": True},
        ],
        "teachers": [
            {"name": "Dr. Ahmed", "availability": ["Mon", "Tue", "Wed", "Thu"]},
            {"name": "Dr. Khan", "availability": ["Mon", "Tue", "Wed", "Thu", "Fri"]},
            {"name": "Dr. Fatima", "availability": ["Mon", "Wed", "Thu"]},
            {"name": "Dr. Ali", "availability": ["Tue", "Thu", "Fri"]},
            {"name": "Dr. Hassan", "availability": ["Mon", "Tue", "Fri"]},
        ],
        "rooms": [
            {"name": "Room-101", "capacity": 40, "type": "Lecture"},
            {"name": "Room-102", "capacity": 40, "type": "Lecture"},
            {"name": "Room-103", "capacity": 35, "type": "Lecture"},
            {"name": "Lab-201", "capacity": 30, "type": "Lab"},
            {"name": "Lab-202", "capacity": 30, "type": "Lab"},
        ],
        "time_slots": [
            "Mon-08:00", "Mon-09:00", "Mon-10:00", "Mon-11:00", "Mon-12:00", "Mon-14:00", "Mon-15:00", "Mon-16:00",
            "Tue-08:00", "Tue-09:00", "Tue-10:00", "Tue-11:00", "Tue-12:00", "Tue-14:00", "Tue-15:00", "Tue-16:00",
            "Wed-08:00", "Wed-09:00", "Wed-10:00", "Wed-11:00", "Wed-12:00", "Wed-14:00", "Wed-15:00", "Wed-16:00",
            "Thu-08:00", "Thu-09:00", "Thu-10:00", "Thu-11:00", "Thu-12:00", "Thu-14:00", "Thu-15:00", "Thu-16:00",
            "Fri-08:00", "Fri-09:00", "Fri-10:00", "Fri-11:00", "Fri-12:00",
        ],
        "student_groups": ["SE-15A", "SE-15B"]
    })
