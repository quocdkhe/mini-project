CREATE TABLE IF NOT EXISTS clinics (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    name VARCHAR(50) NOT NULL,
    address VARCHAR(50) NOT NULL,
    city VARCHAR(10) NOT NULL,
    description TEXT NOT NULL,
    image VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS specifications (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    name VARCHAR(50) NOT NULL,
    description TEXT NOT NULL,
    image VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL,
    role VARCHAR(50) NOT NULL CHECK (
        role IN ('doctor', 'patient', 'admin')
    ),
    password VARCHAR(255) NOT NULL,
    avatar VARCHAR(255) NOT NULL,
    is_activated BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS patients (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    user_id INT NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(10) NOT NULL CHECK (
        gender IN ('male', 'female', 'other')
    )
);

CREATE TABLE IF NOT EXISTS doctors (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    user_id INT NOT NULL REFERENCES users (id) ON DELETE CASCADE,
    image VARCHAR(255) NOT NULL,
    specification_id INT NOT NULL REFERENCES specifications (id),
    clinic_id INT NOT NULL REFERENCES clinics (id),
    short_desc VARCHAR(100) NOT NULL,
    long_desc TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS schedules (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    date DATE NOT NULL,
    doctor_id INT NOT NULL REFERENCES doctors (id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS slots (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    schedule_id INT NOT NULL REFERENCES schedules (id) ON DELETE CASCADE,
    time_start TIME,
    time_end TIME,
    price INT
);

CREATE TABLE IF NOT EXISTS appointments (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    slot_id INT NOT NULL REFERENCES slots (id) ON DELETE CASCADE,
    patient_id INT NOT NULL REFERENCES patients (id) ON DELETE CASCADE,
    is_paid BOOLEAN NOT NULL,
    status VARCHAR(20) NOT NULL CHECK (
        status IN (
            'pending',
            'completed',
            'cancelled'
        )
    ),
    reason_for_visiting VARCHAR(255) NOT NULL,
    medical_record_file VARCHAR(255)
);

DROP TABLE IF EXISTS reviews CASCADE;

CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    patient_id INT NOT NULL REFERENCES patients (id) ON DELETE CASCADE,
    doctor_id INT NOT NULL REFERENCES doctors (id) ON DELETE CASCADE,
    appointment_id INT NOT NULL REFERENCES appointments (id) ON DELETE CASCADE,
    comment VARCHAR(255) NOT NULL,
    date DATE NOT NULL
);