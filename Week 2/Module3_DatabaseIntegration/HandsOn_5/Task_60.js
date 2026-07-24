// Hands-On: 5
// Task: 60

db = db.getSiblingDB('college_nosql');
db.feedback.drop();

// 60-63. Insert at least 10 feedback documents, including one omitting attachments
db.feedback.insertMany([
  {
    "student_id": 1,
    "course_code": "CS101",
    "semester": "2022-ODD",
    "rating": 5,
    "comments": "Professor Anand explained data structures very clearly. Highly recommended!",
    "tags": ["informative", "well-structured", "clear-explanations"],
    "submitted_at": ISODate("2022-11-30T10:15:00Z"),
    "attachments": [
      { "filename": "dsa_notes.pdf", "size_kb": 320 }
    ]
  },
  {
    "student_id": 2,
    "course_code": "CS101",
    "semester": "2022-ODD",
    "rating": 4,
    "comments": "The assignments were challenging but very rewarding. Learned a lot.",
    "tags": ["challenging", "practical", "good-examples"],
    "submitted_at": ISODate("2022-12-01T14:20:00Z"),
    "attachments": [
      { "filename": "assignment1_solution.zip", "size_kb": 1200 }
    ]
  },
  {
    "student_id": 3,
    "course_code": "EC101",
    "semester": "2021-EVEN",
    "rating": 3,
    "comments": "The pace of the class was a bit fast. Needs more interactive sessions.",
    "tags": ["fast-paced", "theoretical"],
    "submitted_at": ISODate("2021-06-15T09:00:00Z"),
    "attachments": []
  },
  {
    "student_id": 4,
    "course_code": "ME101",
    "semester": "2023-ODD",
    "rating": 2,
    "comments": "Hard to follow slides, and the textbook did not align well with exams.",
    "tags": ["difficult-exams", "theoretical"],
    "submitted_at": ISODate("2023-11-20T11:30:00Z"),
    "attachments": [
      { "filename": "syllabus.pdf", "size_kb": 95 }
    ]
  },
  {
    "student_id": 5,
    "course_code": "CS102",
    "semester": "2022-ODD",
    "rating": 5,
    "comments": "Database management sessions were highly engaging and practical.",
    "tags": ["well-structured", "highly-interactive", "good-examples"],
    "submitted_at": ISODate("2022-12-05T16:45:00Z"),
    "attachments": [
      { "filename": "sql_cheat_sheet.pdf", "size_kb": 180 }
    ]
  },
  {
    "student_id": 6,
    "course_code": "EC101",
    "semester": "2021-EVEN",
    "rating": 2,
    "comments": "Very limited office hours. Hard to get help with circuit design queries.",
    "tags": ["limited-support", "challenging"],
    "submitted_at": ISODate("2021-06-18T10:00:00Z"),
    "attachments": []
  },
  {
    "student_id": 7,
    "course_code": "ME101",
    "semester": "2023-ODD",
    "rating": 4,
    "comments": "Thermodynamics was tough, but Dr. Suresh Iyer was always available to help.",
    "tags": ["supportive-faculty", "challenging"],
    "submitted_at": ISODate("2023-11-22T08:15:00Z"),
    "attachments": [
      { "filename": "thermo_formulas.pdf", "size_kb": 110 }
    ]
  },
  {
    "student_id": 8,
    "course_code": "CS101",
    "semester": "2022-ODD",
    "rating": 2,
    "comments": "The lecture hall acoustics were terrible, and grading felt arbitrary.",
    "tags": ["challenging", "poor-facilities", "strict-grading"],
    "submitted_at": ISODate("2022-12-02T13:10:00Z") // Intentionally omits attachments
  },
  {
    "student_id": 9,
    "course_code": "CS102",
    "semester": "2022-ODD",
    "rating": 5,
    "comments": "Fantastic course. The project work gave us real-world experience with indexing and SQL plans.",
    "tags": ["practical", "highly-interactive", "good-examples"],
    "submitted_at": ISODate("2022-12-06T18:00:00Z"),
    "attachments": [
      { "filename": "project_report.pdf", "size_kb": 450 }
    ]
  },
  {
    "student_id": 10,
    "course_code": "CS103",
    "semester": "2022-ODD",
    "rating": 4,
    "comments": "OOP concepts were explained nicely using hands-on Java examples.",
    "tags": ["good-examples", "clear-explanations"],
    "submitted_at": ISODate("2022-12-08T09:30:00Z"),
    "attachments": []
  },
  {
    "student_id": 1,
    "course_code": "CS102",
    "semester": "2022-ODD",
    "rating": 1,
    "comments": "Way too much load. Felt overwhelmed with coding assignments.",
    "tags": ["heavy-workload", "strict-grading"],
    "submitted_at": ISODate("2022-12-10T12:00:00Z"),
    "attachments": []
  }
]);

// 64. Verify the inserts using countDocuments
print("Total documents in feedback collection: " + db.feedback.countDocuments());
