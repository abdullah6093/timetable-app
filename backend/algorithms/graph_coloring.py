"""
Graph Coloring based Timetable Generator
Implements DSatur (Degree of Saturation) heuristic for graph coloring.

Algorithm Complexity:
- Graph construction: O(n^2)
- DSatur ordering + Greedy Coloring: O(V log V + V * degree)
- Overall: O(n^2) dominated by conflict edge generation
"""

import heapq
from collections import defaultdict


class Session:
    """Represents a single class session (node in conflict graph)."""
    def __init__(self, session_id, course, teacher, student_group, session_type="Lecture", duration=1):
        self.session_id = session_id
        self.course = course
        self.teacher = teacher
        self.student_group = student_group
        self.session_type = session_type  # "Lecture" or "Lab"
        self.duration = duration          # 1 = normal, 2 = double period
        self.color = None                 # assigned time slot
        self.room = None                  # assigned room


class ConflictGraph:
    """
    Models scheduling conflicts as an undirected graph.
    Nodes = sessions, Edges = conflicts (shared teacher/room/group).
    """
    def __init__(self):
        self.sessions = {}         # session_id -> Session
        self.adjacency = defaultdict(set)  # adjacency list

    def add_session(self, session: Session):
        self.sessions[session.session_id] = session

    def add_conflict_edge(self, s1_id, s2_id):
        self.adjacency[s1_id].add(s2_id)
        self.adjacency[s2_id].add(s1_id)

    def build_conflict_edges(self):
        """
        STEP 2: Add conflict edges between all conflicting session pairs.
        Time complexity: O(n^2)
        """
        session_list = list(self.sessions.values())
        n = len(session_list)
        edges_added = 0

        for i in range(n):
            for j in range(i + 1, n):
                s1 = session_list[i]
                s2 = session_list[j]

                conflict = False
                if s1.teacher == s2.teacher:
                    conflict = True
                elif s1.student_group == s2.student_group:
                    conflict = True

                if conflict:
                    self.add_conflict_edge(s1.session_id, s2.session_id)
                    edges_added += 1

        return edges_added

    def degree(self, session_id):
        return len(self.adjacency[session_id])


class DSaturColoringEngine:
    """
    STEP 3 & 4: DSatur heuristic for greedy graph coloring.
    
    DSatur (Degree of Saturation):
    - At each step, color the uncolored node with the highest saturation degree.
    - Saturation degree = number of distinct colors used by neighbors.
    - Tie-break: highest total degree, then lexicographically by session_id.
    
    Time complexity: O(V log V + V * avg_degree)
    """

    def __init__(self, graph: ConflictGraph, time_slots: list, rooms: list):
        self.graph = graph
        self.time_slots = time_slots
        self.rooms = rooms

    def _get_neighbor_colors(self, session_id):
        colors = set()
        for neighbor_id in self.graph.adjacency[session_id]:
            neighbor = self.graph.sessions[neighbor_id]
            if neighbor.color is not None:
                colors.add(neighbor.color)
        return colors

    def _saturation_degree(self, session_id):
        return len(self._get_neighbor_colors(session_id))

    def _assign_room(self, session_id, time_slot):
        """Assign first available room at this time slot."""
        used_rooms = set()
        for neighbor_id in self.graph.adjacency[session_id]:
            neighbor = self.graph.sessions[neighbor_id]
            if neighbor.color == time_slot and neighbor.room is not None:
                used_rooms.add(neighbor.room)

        # Also check all sessions at this time slot
        for sid, sess in self.graph.sessions.items():
            if sess.color == time_slot and sess.room is not None:
                used_rooms.add(sess.room)

        for room in self.rooms:
            if room["name"] not in used_rooms:
                return room["name"]
        return "TBA"

    def run(self):
        """
        Execute DSatur graph coloring.
        Returns coloring stats dict.
        """
        uncolored = set(self.graph.sessions.keys())
        colors_used = 0
        steps = []

        # Pre-assign Labs and double-period sessions first (hard constraint / priority scheduling)
        priority_sessions = [
            sid for sid, s in self.graph.sessions.items()
            if s.session_type == "Lab" or s.duration > 1
        ]

        def pick_next(uncolored_set):
            # DSatur priority: (-saturation, -degree, session_id)
            best = None
            best_key = None
            for sid in uncolored_set:
                sat = self._saturation_degree(sid)
                deg = self.graph.degree(sid)
                key = (-sat, -deg, sid)
                if best_key is None or key < best_key:
                    best = sid
                    best_key = key
            return best

        # Color priority sessions first
        ordered = [s for s in priority_sessions if s in uncolored] + \
                  [s for s in uncolored if s not in priority_sessions]

        # DSatur loop
        iteration = 0
        while uncolored:
            session_id = pick_next(uncolored)
            session = self.graph.sessions[session_id]

            neighbor_colors = self._get_neighbor_colors(session_id)

            # Assign smallest available time slot
            assigned_color = None
            for slot in self.time_slots:
                if slot not in neighbor_colors:
                    assigned_color = slot
                    break

            if assigned_color is None:
                assigned_color = f"Overflow-{iteration}"  # fallback (shouldn't happen with enough slots)

            session.color = assigned_color
            session.room = self._assign_room(session_id, assigned_color)
            colors_used = max(colors_used, self.time_slots.index(assigned_color) + 1 if assigned_color in self.time_slots else colors_used + 1)

            steps.append({
                "iteration": iteration + 1,
                "session_id": session_id,
                "course": session.course,
                "assigned_slot": assigned_color,
                "saturation_degree": self._saturation_degree(session_id),
                "conflicts_avoided": list(neighbor_colors)
            })

            uncolored.remove(session_id)
            iteration += 1

        return {
            "colors_used": colors_used,
            "total_sessions": len(self.graph.sessions),
            "total_edges": sum(len(v) for v in self.graph.adjacency.values()) // 2,
            "steps": steps
        }


def generate_timetable(courses, teachers, rooms, time_slots, student_groups):
    """
    Main entry point: builds sessions, constructs conflict graph,
    runs DSatur, returns structured timetable.
    """
    graph = ConflictGraph()
    session_counter = 0

    # STEP 1: Create session nodes
    for course in courses:
        teacher = course["teacher"]
        group = course["student_group"]

        # Add theory lectures
        for _ in range(course.get("lectures_per_week", 2)):
            sid = f"S{session_counter:03d}"
            session_counter += 1
            graph.add_session(Session(
                session_id=sid,
                course=course["name"],
                teacher=teacher,
                student_group=group,
                session_type="Lecture",
                duration=1
            ))

        # Add lab if applicable
        if course.get("has_lab", False):
            sid = f"S{session_counter:03d}"
            session_counter += 1
            graph.add_session(Session(
                session_id=sid,
                course=f"{course['name']} Lab",
                teacher=teacher,
                student_group=group,
                session_type="Lab",
                duration=2
            ))

    # STEP 2: Build conflict edges
    edges = graph.build_conflict_edges()

    # STEP 3 & 4: Run DSatur coloring
    engine = DSaturColoringEngine(graph, time_slots, rooms)
    stats = engine.run()

    # STEP 5: Format output timetable
    timetable = {}
    for slot in time_slots:
        timetable[slot] = []

    for sid, session in graph.sessions.items():
        if session.color in timetable:
            timetable[session.color].append({
                "session_id": sid,
                "course": session.course,
                "teacher": session.teacher,
                "student_group": session.student_group,
                "type": session.session_type,
                "room": session.room,
                "duration": session.duration
            })

    return {
        "timetable": timetable,
        "stats": {
            "total_sessions": stats["total_sessions"],
            "total_conflict_edges": stats["total_edges"],
            "time_slots_used": stats["colors_used"],
            "algorithm": "DSatur Greedy Graph Coloring",
            "complexity": {
                "graph_construction": "O(n²)",
                "dsatur_coloring": "O(V log V + V·E)",
                "overall": "O(n²)"
            }
        },
        "algorithm_steps": stats["steps"]
    }
