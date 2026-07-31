# Python file to create/add a new user in the system/app. This page is accessible by admin users

# Import the required modules
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField, RadioField, EmailField
from wtforms import TelField,PasswordField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Regexp
from wtforms.widgets import TextArea

# Define the user form
class UserForm(FlaskForm):
   email = StringField('Email',
                       validators=[DataRequired(message="Email is required"),
                                   Email(message="Please enter a valid email address"),
                                   Length(max=120,message="Email address must be 120 characters or less")
                                   ],
                       render_kw={'placeholder': 'me@email.com',
                                  'title': "Please enter the employee's email address",
                                  'tabindex':10}
                       )
   full_name = StringField('Full name',
                           validators=[ DataRequired(message="Full name is required"),
      Length(min=2, max=150, message="Full name must be between 2 and 150 characters")
   ],
                           render_kw={'placeholder': "Jane Doe Mwikali",
                                      'title': "Please enter the employee's full name",
                                      'tabindex':20})
   birth_date = DateField('Birth date',
                          validators=[DataRequired(message="Birth date is required"),
                                      ],
                          format='%Y-%m-%d',
                          render_kw={'placeholder': "YYYY-MM-DD",
                                     'title': "Please enter the employee's birth date",
                                     'tabindex':30}
                          )
   gender = RadioField('Gender',
                       choices=[('Male','Male'),('Female','Female')],
                       validators=[DataRequired(message="Employee gender is required"),
                                   ],
                       render_kw={'title': "Please select the employee's gender",
                                  'tabindex':40}
                       )
   phone = StringField('Phone number',
                       validators=[DataRequired(message="Phone number is required"),
                                   Length(min=10, max=21, message="Phone number must be 10 or 11 digits"),
                                   Regexp(r'\d{10,11}',message="Phone number must contain only digits")
                                   ],
                       render_kw={'placeholder':"+254123432784",
                                  'title': "Please enter the employee's phone number",
                                  'tabindex':50}
                       )
   password = PasswordField('Password',
                            validators=[DataRequired(message="Password is required"),
                                        Length(min=8, max=18, message="Password must be between 8 - 18 characters"),
                                        Regexp(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]',
                                               message="Password must be between 8-18 characters, contain at least "
                                                       "one uppercase, one lowercase, one digit, and one special "
                                                       "character.")
                                        ],
                            render_kw={'placeholder': "Top Secret Password",
                                       'title': "Please enter the employee's password",
                                       'tabindex': 60}
                            )
   confirm_password = PasswordField('Confirm Password',
                                    validators=[DataRequired(message="Confirm Password is required"),
                                                EqualTo('password', message='Passwords must match')
                                                ],
                                    render_kw={'placeholder': "Confirm Secret password",
                                               'title': "Please confirm the employee's password",
                                               'tabindex': 70}
                                    )
   role = SelectField('Role',
                      choices=[
                         ('Admin','Admin'),
                         ('Manager','Manager'),
                         ('Staff','Staff'),
                         ('Customer','Customer'),
                      ],
                      validators=[DataRequired(message="Role is required")
                                  ],
                      render_kw={'title': "Please select the user's role in the system",
                                 'tabindex': 80}
                      )