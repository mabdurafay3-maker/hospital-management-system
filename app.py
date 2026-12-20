from flask import Flask, render_template, request, redirect, session 
import sqlite3

app = Flask (__name__)
app.secret_key = "HMS"
@app.route('/')
def index():
    return redirect('/login.html')

# Database Connection
def get_db():
    conn = sqlite3.connect('hospital.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create Tables
def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS patients (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, doctor TEXT)')
    conn.execute('CREATE TABLE IF NOT EXISTS doctors (id INTEGER PRIMARY KEY, name TEXT, spec TEXT)')
    conn.execute('CREATE TABLE IF NOT EXISTS appointments (id INTEGER PRIMARY KEY, name TEXT, doctor TEXT, date TEXT)')

    # Insert sample doctors only once
    if conn.execute('SELECT COUNT(*) FROM doctors').fetchone()[0] == 0:
        conn.execute("INSERT INTO doctors (name, spec) VALUES (?,?)",
                     ("Dr. Fawad", "General Physician" ))
        conn.execute("INSERT INTO doctors (name, spec) VALUES (?,?)",
                     ("Dr. Atif", "Child Specialist"))
        conn.execute("INSERT INTO doctors (name, spec) VALUES (?,?)",
                     ("Dr. Aslam", "Heart Specialist"))
    conn.commit()
    conn.close()

init_db()

# Home Page
@app.route('/index.html')
def home():
    conn = get_db()
    patients = conn.execute('SELECT * FROM patients').fetchall()
    doctors = conn.execute('SELECT * FROM doctors').fetchall()
    appointments = conn.execute('SELECT * FROM appointments').fetchall()
    conn.close()
    return render_template('index.html', patients=patients, doctors=doctors, appointments=appointments)

# Login
@app.route('/login.html', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
    
        if request.form.get('username') == 'admin' and request.form.get('password') == '1234':
            session['user'] = 'admin'
            return redirect('/view.html')
        else:
            return "Invalid Username or Password! Try Again"
    return render_template('login.html')

# Doctors Page
@app.route('/doctors.html')
def doctors_page():
    conn = get_db()
    doctors = conn.execute('SELECT * FROM doctors').fetchall()
    conn.close()
    return render_template('doctors.html', doctors=doctors)


# Appointment Page
@app.route('/appointment.html', methods=['GET','POST'])
def appointment():

    conn = get_db()
    if request.method == 'POST':
        
        conn.execute('INSERT INTO appointments (name, doctor, date) VALUES (?,?,?)', 
                    (request.form["name"], request.form['doctor'], request.form['date']))
        conn.commit()
        conn.close()
        return redirect('/index.html')
    
    doctors = conn.execute("SELECT * FROM doctors").fetchall()
    conn.close()
    return render_template('appointment.html', doctors=doctors)

# View Appointments
@app.route('/view.html')
def view_appointments():
    if 'user' not in session:
        return redirect('/login.html')
    conn = get_db()
    appointments = conn.execute("SELECT * FROM appointments").fetchall()
    conn.close()
    return render_template('view.html', appointments=appointments)

# Book Appointment
@app.route('/book', methods=['POST'])
def book():
    name = request.form.get('name')
    doctor = request.form.get('doctor')
    date = request.form.get('date')
    con = sqlite3.connect('hospital.db')
    con.execute("INSERT INTO appointments (name, doctor, date) VALUES (?, ?, ?)", (name,doctor,date))
    con.commit()
    con.close()
    return redirect('/view.html')


if __name__ == '__main__':
    app.run(debug=True)