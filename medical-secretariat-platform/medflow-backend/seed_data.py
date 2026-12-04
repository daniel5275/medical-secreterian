import asyncio
from app.core.database import AsyncSessionLocal, init_db
from app.core.security import get_password_hash
from app.models import User, Patient, Doctor, Appointment, Billing, Payment, Document, Notification, Message


async def seed():
    print("[+] Initialisation des donnees de demonstration MedFlow (Tunisie - DT)...")
    await init_db()

    async with AsyncSessionLocal() as session:
        # 1. Check existing users
        from sqlalchemy.future import select
        res = await session.execute(select(User))
        if res.scalars().first():
            print("[i] Les donnees existent deja dans la base.")
            return

        # 2. Create Users
        admin_user = User(
            email="admin@medflow.tn",
            password_hash=get_password_hash("admin123"),
            full_name="Directeur Admin",
            phone="+216 71 000 111",
            role="admin"
        )
        doctor_user = User(
            email="dr.mohamed@medflow.tn",
            password_hash=get_password_hash("doctor123"),
            full_name="Dr. Mohamed Ben Ammar",
            phone="+216 98 123 456",
            role="doctor"
        )
        secretary_user = User(
            email="sarah.trabelsi@medflow.tn",
            password_hash=get_password_hash("secretary123"),
            full_name="Sarah Trabelsi",
            phone="+216 97 654 321",
            role="secretary"
        )
        patient_user1 = User(
            email="ahmed.benali@gmail.com",
            password_hash=get_password_hash("patient123"),
            full_name="Ahmed Ben Ali",
            phone="+216 55 111 222",
            role="patient"
        )
        patient_user2 = User(
            email="youssef.chahed@gmail.com",
            password_hash=get_password_hash("patient123"),
            full_name="Youssef Chahed",
            phone="+216 55 333 444",
            role="patient"
        )
        patient_user3 = User(
            email="selima.kallel@gmail.com",
            password_hash=get_password_hash("patient123"),
            full_name="Selima Kallel",
            phone="+216 55 555 666",
            role="patient"
        )

        session.add_all([admin_user, doctor_user, secretary_user, patient_user1, patient_user2, patient_user3])
        await session.commit()

        # 3. Create Doctor Profile
        doctor_profile = Doctor(
            user_id=doctor_user.id,
            specialty="Cardiologie",
            license_number="TN-CARD-2024",
            consultation_fee=70.0,
            availability={"mardi": ["09:00", "11:30", "15:00", "16:30"]},
            rating=4.9
        )
        session.add(doctor_profile)

        # 4. Create Patients Profiles
        patient_p1 = Patient(
            user_id=patient_user1.id,
            date_of_birth="1985-06-12",
            gender="Homme",
            address="Avenue Habib Bourguiba, Tunis",
            emergency_contact="+216 98 999 888",
            medical_history="Hypertension arterielle legere",
            allergies="Penicilline"
        )
        patient_p2 = Patient(
            user_id=patient_user2.id,
            date_of_birth="1990-11-20",
            gender="Homme",
            address="Les Berges du Lac, Tunis",
            emergency_contact="+216 98 777 666",
            medical_history="Aucun antecedent majeur"
        )
        patient_p3 = Patient(
            user_id=patient_user3.id,
            date_of_birth="1994-03-15",
            gender="Femme",
            address="Ennasr, Tunis",
            emergency_contact="+216 98 444 333"
        )

        session.add_all([patient_p1, patient_p2, patient_p3])
        await session.commit()

        # 5. Create Appointments for 2026-08-04
        app1 = Appointment(
            patient_id=patient_p1.id,
            doctor_id=doctor_profile.id,
            secretary_id=secretary_user.id,
            date="2026-08-04",
            time="09:00",
            duration=30,
            status="confirmed",
            reason="Consultation de routine Cardiologie"
        )
        app2 = Appointment(
            patient_id=patient_p3.id,
            doctor_id=doctor_profile.id,
            secretary_id=secretary_user.id,
            date="2026-08-04",
            time="11:30",
            duration=30,
            status="scheduled",
            reason="Controle Tension"
        )
        app3 = Appointment(
            patient_id=patient_p2.id,
            doctor_id=doctor_profile.id,
            secretary_id=secretary_user.id,
            date="2026-08-04",
            time="15:00",
            duration=30,
            status="confirmed",
            reason="Resultat ECG"
        )
        session.add_all([app1, app2, app3])
        await session.commit()

        # 6. Create Billings (70 DT Total, 30 DT Paid, 40 DT Remaining for Ahmed)
        bill1 = Billing(
            patient_id=patient_p1.id,
            appointment_id=app1.id,
            amount_total=70.0,
            amount_paid=30.0,
            amount_remaining=40.0,
            status="partial",
            due_date="2026-08-10"
        )
        bill2 = Billing(
            patient_id=patient_p2.id,
            appointment_id=app3.id,
            amount_total=70.0,
            amount_paid=70.0,
            amount_remaining=0.0,
            status="paid",
            due_date="2026-08-04"
        )
        session.add_all([bill1, bill2])
        await session.commit()

        # 7. Payment record
        pay1 = Payment(
            billing_id=bill1.id,
            amount=30.0,
            method="cash",
            transaction_id="TN-PAY-001",
            status="completed"
        )
        session.add(pay1)

        # 8. Notifications
        n1 = Notification(
            user_id=patient_user1.id,
            type="appointment",
            title="Rappel Rendez-vous",
            message="Votre rendez-vous avec Dr. Mohamed Ben Ammar est prevu demain a 09:00.",
            is_read=False
        )
        n2 = Notification(
            user_id=patient_user1.id,
            type="billing",
            title="Solde restant (40 DT)",
            message="Il vous reste 40 DT a regler pour votre derniere consultation.",
            is_read=False
        )
        n3 = Notification(
            user_id=patient_user1.id,
            type="document",
            title="Certificat disponible",
            message="Votre certificat medical est valide et pret au secretariat.",
            is_read=True
        )
        session.add_all([n1, n2, n3])

        await session.commit()
        print("[OK] Donnees de demonstration chargees avec succes !")


if __name__ == "__main__":
    asyncio.run(seed())
