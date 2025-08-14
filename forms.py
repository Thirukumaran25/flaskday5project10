from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length

class VoteForm(FlaskForm):
    voter_name = StringField('Your Name', validators=[DataRequired(), Length(max=100)])
    candidate_id = SelectField('Choose Candidate', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Vote')
