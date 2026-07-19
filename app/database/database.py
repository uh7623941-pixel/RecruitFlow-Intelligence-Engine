import sqlite3

DATABASE_NAME = "recruitflow.db"


def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        filename TEXT,

        file_type TEXT,

        resume_text TEXT,

        ai_analysis TEXT

    )
    """)

    conn.commit()
    conn.close()


def save_resume(filename, file_type, resume_text, ai_analysis):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO resumes
    (filename, file_type, resume_text, ai_analysis)

    VALUES (?, ?, ?, ?)
    """, (filename, file_type, resume_text, ai_analysis))

    conn.commit()
    conn.close()


def get_all_resumes():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        filename,
        file_type,
        resume_text,
        ai_analysis
    FROM resumes
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_resume_by_id(resume_id):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, filename, file_type, resume_text, ai_analysis
    FROM resumes
    WHERE id=?
    """, (resume_id,))

    data = cursor.fetchone()

    conn.close()

    return data
def delete_resume(resume_id):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM resumes
    WHERE id=?
    """, (resume_id,))

    conn.commit()

    conn.close()
def search_resume(filename):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        filename,
        file_type,
        resume_text,
        ai_analysis
    FROM resumes
    WHERE filename LIKE ?
    """, ('%' + filename + '%',))

    data = cursor.fetchall()

    conn.close()

    return data
def get_dashboard_stats():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM resumes")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM resumes WHERE file_type='.pdf'"
    )
    pdf = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM resumes WHERE file_type='.docx'"
    )
    docx = cursor.fetchone()[0]

    conn.close()

    return {
        "total_resumes": total,
        "pdf_files": pdf,
        "docx_files": docx
    }