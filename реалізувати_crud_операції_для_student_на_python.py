// Додавання студента
function addStudent(students, student) {
  students.push(student);
  return students;
}

// Оновлення студента
function updateStudent(students, index, updatedStudent) {
  students[index] = updatedStudent;
  return students;
}

// Видалення студента
function deleteStudent(students, index) {
  students.splice(index, 1);
  return students;
}

// Отримання списку студентів
function getStudents(students) {
  return students;
}