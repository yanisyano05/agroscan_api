import random
from django.core.mail import send_mail
from .models import OTP
from django.contrib.auth.models import User

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_to_email(user: User):
    code = generate_otp()
    OTP.objects.create(user=user, code=code)

    send_mail(
        subject="Code de vérification (OTP)",
        message=f"Votre code de vérification est : {code}",
        from_email="noreply@agroscan.com",
        recipient_list=[user.email],
    )
