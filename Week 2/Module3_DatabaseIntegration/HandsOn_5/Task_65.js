// Hands-On: 5
// Task: 65

db = db.getSiblingDB('college_nosql');

// 65. READ: Find all feedback documents where rating is 5
print("Feedback with rating 5:");
db.feedback.find({ rating: 5 }).forEach(printjson);

// 66. READ: Find feedback for course CS101 where tags array contains 'challenging'
print("CS101 feedback with 'challenging' tag:");
db.feedback.find({ course_code: "CS101", tags: "challenging" }).forEach(printjson);

// 67. READ: Project student_id, course_code, and rating, excluding _id
print("Projected fields (student_id, course_code, rating):");
db.feedback.find({}, { student_id: 1, course_code: 1, rating: 1, _id: 0 }).forEach(printjson);

// 68. UPDATE: Set needs_review = true for documents with rating < 3
db.feedback.updateMany({ rating: { $lt: 3 } }, { $set: { needs_review: true } });
print("Documents after setting needs_review:");
db.feedback.find({ needs_review: true }).forEach(printjson);

// 69. UPDATE: Push tag 'reviewed' to tags array where needs_review is true
db.feedback.updateMany({ needs_review: true }, { $push: { tags: "reviewed" } });
print("Documents after pushing 'reviewed' tag:");
db.feedback.find({ needs_review: true }).forEach(printjson);

// 70. DELETE: Remove all documents where semester is '2021-EVEN'
db.feedback.deleteMany({ semester: "2021-EVEN" });
print("Remaining document count after delete: " + db.feedback.countDocuments());
