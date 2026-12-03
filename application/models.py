from .database import db

class User(db.Model):
    __tablename__='user'
    user_id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True,nullable=False)
    email=db.Column(db.String(120),unique=True,nullable=False)
    password_hash=db.Column(db.String(128),nullable=False)
    role=db.Column(db.String(20),nullable=False)
    status=db.Column(db.String(20),nullable=False,server_default='Pending')
    created_at=db.Column(db.DateTime,server_default=db.func.now())
    updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

    __table_args__ = (
        db.CheckConstraint(
            "role IN ('Admin', 'Examiner', 'Student')",
            name="check_user_role"
        ),
    )
class Student(db.Model):
    __tablename__='student'
    student_id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user.user_id'),unique=True,nullable=False)
    roll_number=db.Column(db.String(20),unique=True,nullable=False)
    dept=db.Column(db.String(50),nullable=False)
    first_name=db.Column(db.String(50),nullable=False)
    last_name=db.Column(db.String(50),nullable=False)

class Examiner(db.Model):
    __tablename__='examiner'
    examiner_id=db.Column(db.Integer,primary_key=True)
    dept=db.Column(db.String(50),nullable=False)
    user_id=db.Column(db.Integer,db.ForeignKey('user.user_id'),unique=True,nullable=False)
    phone=db.Column(db.String(15),nullable=False)
    first_name=db.Column(db.String(50),nullable=False)
    last_name=db.Column(db.String(50),nullable=False)

class Course(db.Model):
    __tablename__='course'
    course_id=db.Column(db.Integer,primary_key=True)
    course_code=db.Column(db.String(20),unique=True,nullable=False)
    course_name=db.Column(db.String(100),nullable=False)
    course_description=db.Column(db.Text,nullable=True)
    course_status=db.Column(db.String(20),nullable=False,server_default='Active')
    course_created_at=db.Column(db.DateTime,server_default=db.func.now())
    course_updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

class Examination(db.Model):
    __tablename__='examination'
    exam_id=db.Column(db.Integer,primary_key=True)
    course_id=db.Column(db.Integer,db.ForeignKey('course.course_id'),nullable=False)
    exam_name=db.Column(db.String(100),nullable=False)
    exam_type=db.Column(db.String(20),nullable=False)
    duration=db.Column(db.Integer,nullable=False)
    max_marks=db.Column(db.Float,nullable=False)
    exam_status=db.Column(db.String(20),nullable=False,default='Draft')
    slot_creation_start=db.Column(db.DateTime,nullable=False)
    slot_creation_end=db.Column(db.DateTime,nullable=False)
    booking_start=db.Column(db.DateTime,nullable=False)
    booking_end=db.Column(db.DateTime,nullable=False)
    created_at=db.Column(db.DateTime,server_default=db.func.now())
    updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

class ExaminationRubric(db.Model):
    __tablename__='examination_rubric'
    rubric_id=db.Column(db.Integer,primary_key=True)
    exam_id=db.Column(db.Integer,db.ForeignKey('examination.exam_id'),nullable=False)
    criterion_name=db.Column(db.String(100))
    description=db.Column(db.Text,nullable=True)
    max_marks=db.Column(db.Float)
    weightage=db.Column(db.Float)
    created_at=db.Column(db.DateTime,server_default=db.func.now())
    updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

class ExaminationSlot(db.Model):
    __tablename__='examination_slot'
    slot_id=db.Column(db.Integer,primary_key=True)
    exam_id=db.Column(db.Integer,db.ForeignKey('examination.exam_id'),nullable=False)
    examiner_id=db.Column(db.Integer,db.ForeignKey('examiner.examiner_id'),nullable=False)
    date=db.Column(db.Date,nullable=False)
    start_time=db.Column(db.Time,nullable=False)
    end_time=db.Column(db.Time,nullable=False)
    max_capacity=db.Column(db.Integer,nullable=False)
    created_at=db.Column(db.DateTime,server_default=db.func.now())
    updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

class ExaminerAssignment(db.Model):
    __tablename__='examiner_assignment'
    assignment_id=db.Column(db.Integer,primary_key=True)
    examiner_id=db.Column(db.Integer,db.ForeignKey('examiner.examiner_id'),nullable=False)
    exam_id=db.Column(db.Integer,db.ForeignKey('examination.exam_id'),nullable=False)
    assigned_by=db.Column(db.Integer,db.ForeignKey('user.user_id'),nullable=False)
    assigned_at=db.Column(db.DateTime,server_default=db.func.now())
    status=db.Column(db.String(20),nullable=False,server_default='Active')

    __table_args__ = (
        db.UniqueConstraint(
            "examiner_id",
            "exam_id",
            name="unique_examiner_assignment"
        ),
    )

class Booking(db.Model):
    __tablename__='booking'
    booking_id=db.Column(db.Integer,primary_key=True)
    student_id=db.Column(db.Integer,db.ForeignKey('student.student_id'),nullable=False)
    slot_id=db.Column(db.Integer,db.ForeignKey('examination_slot.slot_id'),nullable=False)
    status=db.Column(db.String(20),nullable=False,server_default='Unbooked')
    booking_date=db.Column(db.DateTime,server_default=db.func.now())
    created_at=db.Column(db.DateTime,server_default=db.func.now())
    updated_at=db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())

class BookingHistory(db.Model):
    __tablename__='booking_history'
    history_id=db.Column(db.Integer,primary_key=True)
    booking_id=db.Column(db.Integer,db.ForeignKey('booking.booking_id'),nullable=False)
    old_slot_id=db.Column(db.Integer,db.ForeignKey('examination_slot.slot_id'))
    new_slot_id=db.Column(db.Integer,db.ForeignKey('examination_slot.slot_id'))
    changed_by=db.Column(db.Integer,db.ForeignKey('user.user_id'),nullable=False)
    change_reason=db.Column(db.Text,nullable=True)
    changed_at=db.Column(db.DateTime,server_default=db.func.now())

class Evaluation(db.Model):
    __tablename__='evaluation'
    evaluation_id=db.Column(db.Integer,primary_key=True)
    booking_id=db.Column(db.Integer,db.ForeignKey('booking.booking_id'),nullable=False,unique=True)
    examiner_id=db.Column(db.Integer,db.ForeignKey('examiner.examiner_id'),nullable=False)
    total_marks=db.Column(db.Float,nullable=False)
    feedback=db.Column(db.Text,nullable=True)
    status=db.Column(db.String(20),nullable=False,server_default='Pending')
    evaluated_at=db.Column(db.DateTime)

class EvaluationDetail(db.Model):
    __tablename__='evaluation_detail'
    detail_id=db.Column(db.Integer,primary_key=True)
    evaluation_id=db.Column(db.Integer,db.ForeignKey('evaluation.evaluation_id'),nullable=False)
    rubric_id=db.Column(db.Integer,db.ForeignKey('examination_rubric.rubric_id'),nullable=False)
    marks_awarded=db.Column(db.Float,nullable=False)
    comments=db.Column(db.Text,nullable=True)