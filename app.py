from flask import Flask, render_template, redirect, url_for, flash
from models import db, Candidate, Vote
from forms import VoteForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///voting.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

    # Seed candidates (if empty)
    if Candidate.query.count() == 0:
        candidates = [
            Candidate(name='Alice Johnson', party='Green Party'),
            Candidate(name='Bob Smith', party='Independent'),
            Candidate(name='Carol Lee', party='Progressive'),
        ]
        db.session.bulk_save_objects(candidates)
        db.session.commit()

@app.route('/', methods=['GET', 'POST'])
def vote():
    form = VoteForm()
    form.candidate_id.choices = [(c.id, f"{c.name} ({c.party})") for c in Candidate.query.all()]
    
    if form.validate_on_submit():
        if Vote.query.filter_by(voter_name=form.voter_name.data).first():
            flash('You have already voted!', 'danger')
        else:
            vote = Vote(voter_name=form.voter_name.data, candidate_id=form.candidate_id.data)
            db.session.add(vote)
            db.session.commit()
            flash('Your vote has been recorded!', 'success')
            return redirect(url_for('vote'))
    
    return render_template('vote.html', form=form)

@app.route('/results')
def results():
    candidates = Candidate.query.all()
    results = [
        {
            'name': c.name,
            'party': c.party,
            'votes': len(c.votes)
        }
        for c in candidates
    ]
    results.sort(key=lambda r: r['votes'], reverse=True)
    return render_template('results.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)
