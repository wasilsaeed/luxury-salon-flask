from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from .models import Booking, Contacts

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")

@main.route("/about")
def about():
    return render_template("about.html")

@main.route("/services")
def services():
    return render_template("services.html")

@main.route("/gallery")
def gallery():
    return render_template("gallery.html")

@main.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        service = request.form.get("service")
        date = request.form.get("date")
        time = request.form.get("time")
        message = request.form.get("message")

        new_booking = Booking(
            name=name,
            email=email,
            phone=phone,
            service=service,
            date=date,
            time=time,
            message=message
        )

        db.session.add(new_booking)
        db.session.commit()

        # print("New Booking Request")
        # print("-------------------")
        # print(f"Name: {name}")
        # print(f"Email: {email}")
        # print(f"Phone: {phone}")
        # print(f"Service: {service}")
        # print(f"Date: {date}")
        # print(f"Time: {time}")
        # print(f"Message: {message}")

        flash("Thank you! Your appointment request has been received. We will contact you soon.", "success")

        return redirect(url_for("main.booking"))

    return render_template("booking.html")



@main.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        new_contact = Contacts(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        db.session.add(new_contact)
        db.session.commit()

        # print(f"{name} - submitted contact form")
        # print('---------------------')
        # print(f"Name: {name}")
        # print(f"Email: {email}")
        # print(f"Subject: {subject}")
        # print(f"Message: {message}")

        flash("Thanks for contacting us. Our team will get back to you shortly.", "success")
        return redirect(url_for('main.contact'))

    
    return render_template("contact.html")