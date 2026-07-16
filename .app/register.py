"""
Python script to act as the registration/sign-up form for creating a new user account
to our Flask web application.

This module defines the RegistrationForm class, which provides the
fields and validation rules required for user registration. The form
collects the user's personal details, contact information, and login
credentials before submission.

The form includes:
    - Full names
    - Date of birth
    - Gender
    - Telephone number
    - Email address
    - Password and password confirmation

Validation is performed using Flask-WTF and WTForms validators to
ensure that all required fields are completed, passwords match, and
the password meets the minimum length requirement.

Author: Nyanjui
Date : 03-July-2026
"""

# Import the required modules
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField, RadioField
from wtforms import EmailField, PasswordField, TelField
from wtforms.validators import DataRequired, Email, EqualTo, Length

# Declare the RegistrationForm class
class RegistrationForm(FlaskForm):
   """
   Represent the user registration form.

   This form collects the information required to register a new user
   account. It includes validation for mandatory fields, password
   confirmation, and minimum password length. The form also provides
   Submit and Reset buttons for processing or clearing the entered
   data.
   """
   names = StringField('Names', validators=[DataRequired()],
                       render_kw={'placeholder': 'Enter your names',
                                  'title': 'Please enter your names',
                                  'tabindex': 10})
   birth_date = DateField('Birth date', validators=[DataRequired()],
                          render_kw={'placeholder': 'yyyy-mm-dd',
                                     'title': 'Please enter your birth date',
                                     'tabindex': 20})
   gender = RadioField('Gender', choices=[('Male', 'Male'), ('Female', 'Female')],
                     render_kw={'title': 'Please select your gender','tabindex':30}  )
   phone = TelField('Phone number', validators=[DataRequired()],
                    render_kw={'placeholder': '+254 788 123452',
                       'title': 'Please enter your phone number','tabindex':40})
   email = EmailField('Email', validators=[DataRequired(), Email()],
                      render_kw={'placeholder': 'me@email.com',
                                 'title': 'Please enter your email','tabindex':50})
   password = PasswordField('Password', validators=[DataRequired(), Length(min=8)],
                            render_kw={'placeholder': 'Secret Password',
                                       'title': 'Please enter your password','tabindex':60})
   confirm_password = PasswordField('Confirm Password',
                                    validators=[DataRequired(),  EqualTo('password',
                                                                         message='Passwords must match')],
                                    render_kw={'placeholder': 'Confirm Secret Password',
                                               'title': 'Please enter your password','tabindex':70})

   # Submit and Reset buttons
   submit = SubmitField('Register',
                        render_kw={'title': 'Submit your registration details',
                                   'tabindex': 80})
   reset = SubmitField('Reset',
                       render_kw={'title': 'Clear all fields',
                                  'tabindex': 90})