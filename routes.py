from flask import Blueprint, render_template, request, flash, redirect, url_for
from models import Event
from extensions import db
from datetime import date

bp = Blueprint('e', __name__)

@bp.route("/", methods=["GET"])
def list_events():
    events = Event.query.order_by(Event.proposed_date.desc()).all()
    return render_template("index.html", events=events)

@bp.route('/add', methods=['GET', 'POST'])
def add_event():
    if request.method == 'POST':
        has_error = False
        
        title = request.form.get('title', '').strip()
        event_type = request.form.get('event_type', '').strip()
        proposed_date = request.form.get('proposed_date', '').strip()
        location = request.form.get('location', '').strip()
        description = request.form.get('description', '').strip()
        
        if not title:
            flash('Le titre est obligatoire', 'error')
            has_error = True
        
        if not event_type:
            flash('Le type d\'événement est obligatoire', 'error')
            has_error = True
        
        

        if not proposed_date:
            flash('La date est obligatoire', 'error')
            has_error = True
        else :
            try : 
                event_date = date.fromisoformat(proposed_date)

                if event_date < date.today():
                    flash('La date ne doit pas être passé', 'error')
                    has_error = True
            except ValueError: 
                flash('Format de date invalide', 'error')
                has_error = True

        
        if not location:
            flash('Le lieu est obligatoire', 'error')
            has_error = True
        
        if not description:
            flash('La description est obligatoire', 'error')
            has_error = True
        
        if has_error:
            return render_template('add_event.html')
        
        event = Event(
            title = title,
            event_type = event_type,
            proposed_date = proposed_date,
            location = location,
            description = description,
        )

        db.session.add(event)
        db.session.commit()

        flash('Événement ajouté avec succès!', 'success')
        return redirect(url_for('e.list_events'))
    
    return render_template('add_event.html')