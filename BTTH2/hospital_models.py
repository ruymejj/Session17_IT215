from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

patient_medication = Table(
    'patient_medication',
    Base.metadata,
    Column('patient_id', Integer, ForeignKey('patients.id', ondelete="CASCADE"), primary_key=True),
    Column('medication_id', Integer, ForeignKey('medications.id', ondelete="CASCADE"), primary_key=True)
)


class Doctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    specialty = Column(String(100), nullable=False)


    patients = relationship(
        "Patient",
        back_populates="doctor",
        cascade="all, delete-orphan"  
    )

    def __repr__(self):
        return f"<Doctor(id={self.id}, name='{self.name}', specialty='{self.specialty}')>"

class Patient(Base):
    __tablename__ = 'patients'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_code = Column(String(50), unique=True, nullable=False)  # Đảm bảo mã bệnh nhân độc nhất

    doctor_id = Column(Integer, ForeignKey('doctors.id', ondelete="SET NULL"), nullable=True)


    doctor = relationship("Doctor", back_populates="patients")


    insurance = relationship(
        "Insurance",
        back_populates="patient",
        uselist=False,
        cascade="all, delete-orphan"  
    )

    medications = relationship(
        "Medication",
        secondary=patient_medication,
        back_populates="patients"
    )

    def __repr__(self):
        return f"<Patient(id={self.id}, code='{self.patient_code}')>"


class Insurance(Base):
    __tablename__ = 'insurances'

    id = Column(Integer, primary_key=True, autoincrement=True)
    insurance_number = Column(String(100), unique=True, nullable=False)
    expiry_date = Column(Date, nullable=False)

  
    patient_id = Column(Integer, ForeignKey('patients.id', ondelete="CASCADE"), unique=True, nullable=False)

    patient = relationship("Patient", back_populates="insurance")

    def __repr__(self):
        return f"<Insurance(id={self.id}, number='{self.insurance_number}', expiry='{self.expiry_date}')>"

class Medication(Base):
    __tablename__ = 'medications'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)

    patients = relationship(
        "Patient",
        secondary=patient_medication,
        back_populates="medications"
    )

    def __repr__(self):
        return f"<Medication(id={self.id}, name='{self.name}')>"

if __name__ == "__main__":

    DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/hospital_db"
    
    try:
        engine = create_engine(DATABASE_URL, echo=True)
        
        print("Đang khởi tạo cấu trúc các bảng trên MySQL...")
        Base.metadata.create_all(engine)
        print("Khởi tạo cấu trúc bảng thành công!")
        
    except Exception as e:
        print(f"Lỗi kết nối hoặc tạo cấu trúc bảng: {e}")
        print("\n*Mẹo: Bạn cần cài đặt thư viện driver 'pymysql' bằng lệnh: pip install pymysql")