/* Indexes for HRMS database */
-- Employee table indexes
CREATE INDEX idx_employee_email ON employees_employee(email);
CREATE INDEX idx_employee_employee_id ON employees_employee(employee_id);
CREATE INDEX idx_employee_department_id ON employees_employee(department_id);
CREATE INDEX idx_employee_joining_date ON employees_employee(joining_date);
CREATE INDEX idx_employee_salary ON employees_employee(salary);
-- Composite index for common filter
CREATE INDEX idx_employee_dept_salary ON employees_employee(department_id, salary);

-- Department table index
CREATE INDEX idx_department_name ON employees_department(name);

-- Payroll table indexes (assuming payroll app exists)
CREATE INDEX idx_payroll_employee_id ON payroll_payroll(employee_id);
CREATE INDEX idx_payroll_month ON payroll_payroll(month);

-- Attendance table indexes (assuming attendance app exists)
CREATE INDEX idx_attendance_employee_id ON attendance_attendance(employee_id);
CREATE INDEX idx_attendance_date ON attendance_attendance(date);
