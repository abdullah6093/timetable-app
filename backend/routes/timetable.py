from flask import Blueprint, request, jsonify
from algorithms.graph_coloring import generate_timetable

timetable_bp = Blueprint('timetable', __name__)


@timetable_bp.route('/generate', methods=['POST'])
def generate():
    """
    POST /api/timetable/generate
    Body: { courses, teachers, rooms, time_slots, student_groups }
    Returns: conflict-free timetable + algorithm stats
    """
    try:
        data = request.get_json()

        courses = data.get('courses', [])
        teachers = data.get('teachers', [])
        rooms = data.get('rooms', [])
        time_slots = data.get('time_slots', [])
        student_groups = data.get('student_groups', [])

        if not courses:
            return jsonify({"error": "No courses provided"}), 400
        if not time_slots:
            return jsonify({"error": "No time slots provided"}), 400
        if not rooms:
            return jsonify({"error": "No rooms provided"}), 400

        result = generate_timetable(courses, teachers, rooms, time_slots, student_groups)
        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@timetable_bp.route('/validate', methods=['POST'])
def validate():
    """
    POST /api/timetable/validate
    Validates a generated timetable for conflicts.
    """
    try:
        data = request.get_json()
        timetable = data.get('timetable', {})

        conflicts = []
        for slot, sessions in timetable.items():
            teachers_in_slot = {}
            rooms_in_slot = {}
            groups_in_slot = {}

            for session in sessions:
                t = session['teacher']
                r = session['room']
                g = session['student_group']

                if t in teachers_in_slot:
                    conflicts.append({
                        "type": "Teacher Conflict",
                        "slot": slot,
                        "teacher": t,
                        "sessions": [teachers_in_slot[t], session['course']]
                    })
                else:
                    teachers_in_slot[t] = session['course']

                if r in rooms_in_slot and r != "TBA":
                    conflicts.append({
                        "type": "Room Conflict",
                        "slot": slot,
                        "room": r,
                        "sessions": [rooms_in_slot[r], session['course']]
                    })
                else:
                    rooms_in_slot[r] = session['course']

                if g in groups_in_slot:
                    conflicts.append({
                        "type": "Student Group Conflict",
                        "slot": slot,
                        "group": g,
                        "sessions": [groups_in_slot[g], session['course']]
                    })
                else:
                    groups_in_slot[g] = session['course']

        return jsonify({
            "is_conflict_free": len(conflicts) == 0,
            "conflicts": conflicts,
            "total_conflicts": len(conflicts)
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
