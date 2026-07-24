// Hands-On: 5
// Task: 71

db = db.getSiblingDB('college_nosql');

// 71-72. Aggregation pipeline 1: Calculate course average rating and total feedback for '2022-ODD'
print("Average ratings for courses in 2022-ODD:");
db.feedback.aggregate([
  { $match: { semester: "2022-ODD" } },
  {
    $group: {
      _id: "$course_code",
      avg_rating: { $avg: "$rating" },
      total_feedback: { $sum: 1 }
    }
  },
  {
    $project: {
      course_code: "$_id",
      _id: 0,
      total_feedback: 1,
      average_rating: { $round: ["$avg_rating", 1] }
    }
  },
  { $sort: { average_rating: -1 } }
]).forEach(printjson);

// 73. Aggregation pipeline 2: Tag frequency leaderboard using $unwind
print("Tag frequency leaderboard:");
db.feedback.aggregate([
  { $unwind: "$tags" },
  {
    $group: {
      _id: "$tags",
      count: { $sum: 1 }
    }
  },
  { $sort: { count: -1 } },
  {
    $project: {
      tag: "$_id",
      _id: 0,
      count: 1
    }
  }
]).forEach(printjson);

// 74. Create index on course_code and verify usage with explain
db.feedback.createIndex({ course_code: 1 });
print("Explain winningPlan for course_code search:");
var explainPlan = db.feedback.find({ course_code: "CS101" }).explain("executionStats");
printjson(explainPlan.queryPlanner.winningPlan);
