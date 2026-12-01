import datetime
from django.core.management.base import BaseCommand
from accounts.models import User
from patients.models import PatientProfile, PatientAssessment, Consultation
from therapies.models import Therapy, PatientTherapy
from scheduling.models import (
    Room,
    RoomAvailability,
    TherapistAvailability,
    PatientAvailability,
    TherapySession,
    TherapyProgress,
)

class Command(BaseCommand):
    help = "Seeds comprehensive demo data for AyurSutra evaluation and panel defense."

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("--- Seeding AyurSutra Demo Environment ---"))

        # 1. Users (both local and standard logins)
        users_data = [
            ("admin1", "admin@ayursutra.com", User.Role.ADMIN, "12345678", "Ayush", "Administrator"),
            ("vaidya1", "vaidya@ayursutra.com", User.Role.VAIDYA, "12345678", "Dr. Shankarananda", "Vaidya"),
            ("therapist1", "therapist@ayursutra.com", User.Role.THERAPIST, "12345678", "Rajesh", "Sharma"),
            ("ayush", "ayush@example.com", User.Role.PATIENT, "12345678", "Ayush", "Malviya"),
            ("patient_demo", "patient@ayursutra.local", User.Role.PATIENT, "Panchakarma@123", "Ananya", "Sharma"),
            ("vaidya_demo", "vaidya@ayursutra.local", User.Role.VAIDYA, "Panchakarma@123", "Dr. Shankarananda", "Vaidya"),
            ("therapist_demo", "therapist@ayursutra.local", User.Role.THERAPIST, "Panchakarma@123", "Rajesh", "Sharma"),
            ("admin_demo", "admin@ayursutra.local", User.Role.ADMIN, "Panchakarma@123", "Ayush", "Administrator"),
        ]

        users = {}
        for username, email, role, password, first_name, last_name in users_data:
            user = User.objects.filter(email=email).first() or User.objects.filter(username=username).first()
            if not user:
                user = User.objects.create(
                    username=username,
                    email=email,
                    role=role,
                    first_name=first_name,
                    last_name=last_name,
                    is_active=True,
                )
            user.set_password(password)
            user.role = role
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            user.save()
            users[username] = user
            users[email] = user

        primary_patient = users["ayush"]
        secondary_patient = users["patient@ayursutra.local"]
        vaidya = users["vaidya@ayursutra.local"]
        therapist = users["therapist@ayursutra.local"]

        # 2. Patient Profiles
        for pt_user, prakriti, vikriti in [
            (primary_patient, "Vata-Pitta", "Vata Aggravation (Kati Graha)"),
            (secondary_patient, "Pitta-Kapha", "Pitta Excess (Amlapitta & Shiro-Ruk)"),
        ]:
            profile, _ = PatientProfile.objects.get_or_create(
                user=pt_user,
                defaults={
                    "date_of_birth": datetime.date(2000, 5, 15),
                    "gender": "Female" if "Ananya" in pt_user.first_name else "Male",
                    "phone": "+91 98765 43210",
                    "address": "108 Vedic Enclave, Sector 4, Bangalore",
                    "prakriti": prakriti,
                    "vikriti": vikriti,
                    "medical_history": "Chronic lumbar stiffness (Kati Graha) and mental stress.",
                    "allergies": "No known medicinal herbal allergies.",
                    "emergency_contact_name": "Ramesh Sharma",
                    "emergency_contact_phone": "+91 98765 11111",
                },
            )
            profile.prakriti = prakriti
            profile.vikriti = vikriti
            profile.save()

        # 3. Patient Assessment & Consultation
        for pt_user in [primary_patient, secondary_patient]:
            PatientAssessment.objects.update_or_create(
                patient=pt_user,
                defaults={
                    "assessed_by": vaidya,
                    "prakriti": pt_user.patient_profile.prakriti,
                    "vikriti": pt_user.patient_profile.vikriti,
                    "weight_kg": 64.5,
                    "blood_pressure": "120/80",
                    "pulse_rate": 74,
                    "symptoms": "Lower back pain, disturbed sleep cycle, dry skin.",
                    "clinical_observations": "Nadi Pariksha indicates prominent Vata pulse. Stiffness localized at Kati and Shiro marma regions.",
                    "assessment_notes": "Prescribed 7-day Abhyanga and Shirodhara as Purvakarma protocol.",
                },
            )

            Consultation.objects.get_or_create(
                patient=pt_user,
                vaidya=vaidya,
                defaults={
                    "chief_complaint": "Persistent stiffness in lumbar spine and cognitive exhaustion.",
                    "clinical_findings": "Vata dosha vitiation; Snehana & Swedana required prior to elimination.",
                    "diagnosis": "Kati Graha with Vata Imbalance",
                    "treatment_advice": "Daily Abhyanga with warm Mahanarayana Taila, followed by Shirodhara.",
                    "physician_notes": "Purvakarma phase initiated. Patient instructed to follow warm Ushnodaka regimen.",
                    "follow_up_date": datetime.date.today() + datetime.timedelta(days=14),
                },
            )

        # 4. Master Therapies
        therapies_specs = [
            (Therapy.TherapyType.ABHYANGA, "Full body medicated herbal oil therapeutic massage", 45),
            (Therapy.TherapyType.SWEDANA, "Herbal steam chamber sudation therapy", 30),
            (Therapy.TherapyType.SHIRODHARA, "Continuous rhythmic warm medicated oil stream on forehead", 60),
            (Therapy.TherapyType.VIRECHANA, "Therapeutic purgation elimination procedure", 60),
            (Therapy.TherapyType.BASTI, "Medicated herbal enema therapy for Vata disorders", 45),
            (Therapy.TherapyType.NASYA, "Nasal administration of medicated drops for upper body detox", 30),
        ]

        therapies_map = {}
        for name, desc, dur in therapies_specs:
            th, _ = Therapy.objects.get_or_create(
                name=name,
                defaults={"description": desc, "duration_minutes": dur, "is_active": True},
            )
            th.duration_minutes = dur
            th.save()
            therapies_map[name] = th

        # 5. Treatment Chambers (Rooms)
        rooms_data = [
            ("Droni Chamber A (Kati Suite)", "R101"),
            ("Shirodhara & Steam Chamber B", "R102"),
            ("Specialized Basti Chamber C", "R103"),
        ]
        rooms = []
        for rname, rnum in rooms_data:
            r, _ = Room.objects.get_or_create(
                room_number=rnum,
                defaults={"name": rname, "is_active": True},
            )
            r.name = rname
            r.is_active = True
            r.save()
            rooms.append(r)

        # 6. Operating Availability Windows (Mon to Sun: 08:00 to 20:00)
        start_t = datetime.time(8, 0)
        end_t = datetime.time(20, 0)

        for room in rooms:
            for day in range(7):
                RoomAvailability.objects.update_or_create(
                    room=room,
                    day_of_week=day,
                    defaults={"start_time": start_t, "end_time": end_t, "is_available": True},
                )

        for th_user in [therapist, users["therapist1"]]:
            for day in range(7):
                TherapistAvailability.objects.update_or_create(
                    therapist=th_user,
                    day_of_week=day,
                    defaults={"start_time": start_t, "end_time": end_t, "is_available": True},
                )

        for pt_user in [primary_patient, secondary_patient]:
            for day in range(7):
                PatientAvailability.objects.update_or_create(
                    patient=pt_user,
                    day_of_week=day,
                    defaults={"start_time": start_t, "end_time": end_t, "is_available": True},
                )

        # 7. Prescribed Patient Therapies
        today = datetime.date.today()
        for pt_user in [primary_patient, secondary_patient]:
            pt1, _ = PatientTherapy.objects.get_or_create(
                patient=pt_user,
                therapy=therapies_map[Therapy.TherapyType.ABHYANGA],
                prescribed_by=vaidya,
                defaults={
                    "sessions": 7,
                    "phase": PatientTherapy.Phase.PURVAKARMA,
                    "status": PatientTherapy.Status.SCHEDULED,
                    "physician_notes": "Warm Mahanarayana Taila application to Kati and Prishta regions.",
                    "start_date": today,
                    "end_date": today + datetime.timedelta(days=7),
                },
            )
            pt2, _ = PatientTherapy.objects.get_or_create(
                patient=pt_user,
                therapy=therapies_map[Therapy.TherapyType.SHIRODHARA],
                prescribed_by=vaidya,
                defaults={
                    "sessions": 5,
                    "phase": PatientTherapy.Phase.PRADHANAKARMA,
                    "status": PatientTherapy.Status.PLANNED,
                    "physician_notes": "Brahmi & Ksheerabala taila continuous dhara for stress reduction.",
                    "start_date": today + datetime.timedelta(days=8),
                    "end_date": today + datetime.timedelta(days=12),
                },
            )

            # 8. Create Live Sessions
            s1, _ = TherapySession.objects.get_or_create(
                patient_therapy=pt1,
                patient=pt_user,
                therapist=therapist,
                room=rooms[0],
                session_number=1,
                defaults={
                    "session_date": today,
                    "start_time": datetime.time(9, 30),
                    "end_time": datetime.time(10, 15),
                    "status": TherapySession.Status.IN_PROGRESS,
                },
            )

            s2, _ = TherapySession.objects.get_or_create(
                patient_therapy=pt1,
                patient=pt_user,
                therapist=therapist,
                room=rooms[1],
                session_number=2,
                defaults={
                    "session_date": today + datetime.timedelta(days=1),
                    "start_time": datetime.time(11, 0),
                    "end_time": datetime.time(11, 45),
                    "status": TherapySession.Status.SCHEDULED,
                },
            )

            # 9. Therapy Progress & Vitals Log
            TherapyProgress.objects.get_or_create(
                session=s1,
                defaults={
                    "recorded_by": therapist,
                    "discomfort_level": 1,
                    "patient_response": "Deep relaxation observed; muscle tension palpably reduced.",
                    "therapist_observations": "Mahanarayana Taila well absorbed. Sweating optimal after 35 minutes.",
                    "progress_notes": "Pulse: 72 bpm, BP: 118/78 mmHg. Patient tolerated temperature well.",
                    "completed_successfully": True,
                },
            )

        self.stdout.write(self.style.SUCCESS("[SUCCESS] Complete AyurSutra Demo & Clinical Environment Seeded!"))
