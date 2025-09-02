from sqlite3 import Error

from connect import create_connection, database


def create_table(conn, drop_table_sql, create_table_sql):
    try:
        c = conn.cursor()
        c.execute(drop_table_sql)
        c.execute(create_table_sql)
        conn.commit()
    except Error as e:
        print(e)


if __name__ == "__main__":
    sql_drop_groups_table = "DROP TABLE IF EXISTS groups"
    sql_create_groups_table = """
    CREATE TABLE groups (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL
    );
    """

    sql_drop_teachers_table = "DROP TABLE IF EXISTS teachers"
    sql_create_teachers_table = """
    CREATE TABLE teachers (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     fullname TEXT NOT NULL
    );
    """

    sql_drop_students_table = "DROP TABLE IF EXISTS students"
    sql_create_students_table = """
    CREATE TABLE students (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     fullname TEXT NOT NULL,
     group_id INTEGER,
     FOREIGN KEY (group_id) REFERENCES groups(id) ON DELETE CASCADE
    );
    """

    sql_drop_subjects_table = "DROP TABLE IF EXISTS subjects"
    sql_create_subjects_table = """
    CREATE TABLE subjects (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL,
     teacher_id INTEGER,
     FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE
    );
    """

    sql_drop_grades_table = "DROP TABLE IF EXISTS grades"
    sql_create_grades_table = """
    CREATE TABLE grades (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     student_id INTEGER,
     subject_id INTEGER,
     grade INTEGER CHECK (grade >= 0 AND grade <= 100),
     grade_date DATE NOT NULL,
     FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
     FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE
    );
    """

    with create_connection(database) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        if conn is not None:
            # create groups table
            create_table(conn, sql_drop_groups_table, sql_create_groups_table)
            # create teachers table
            create_table(conn, sql_drop_teachers_table, sql_create_teachers_table)
            # create students table
            create_table(conn, sql_drop_students_table, sql_create_students_table)
            # create subjects table
            create_table(conn, sql_drop_subjects_table, sql_create_subjects_table)
            # create grades table
            create_table(conn, sql_drop_grades_table, sql_create_grades_table)
        else:
            print("Error! cannot create the database connection.")
