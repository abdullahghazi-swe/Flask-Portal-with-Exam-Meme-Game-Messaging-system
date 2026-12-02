from flask import render_template, session, redirect, url_for, request, flash, jsonify
from ..models import db, Questions, Results
from .simple_api import convertor
from sqlalchemy.sql import func
from . import quiz_bp

@quiz_bp.route("/")
def quiz():
    if "user_id" not in session:
        flash("Please login first!", 'danger')
        return redirect(url_for('auth.login'))
    
    questions = Questions.query.filter_by(active=True).order_by(func.random()).limit(10).all()
    return render_template("quiz/quiz.html", questions=questions)
    

@quiz_bp.route("/stats", methods = ["GET", "POST"])
def stats():
    if "user_id" not in session:
        flash("Please login first!", 'danger')
        return redirect(url_for('auth.login'))
    
    id = session.get("user_id")

    if request.method == "POST":
            
        score = 0
            
        for key, value in request.form.items():
            q_id = int(key)
            u_ans = True if value == "True" else False
            
            question = Questions.query.get(q_id)
            if question and question.answer == u_ans:
                score += 1

        new_result = Results(user_id=id, score=score)
        db.session.add(new_result)

        db.session.commit()

    results = Results.query.filter_by(user_id=id).all()

    return render_template("quiz/result.html", results=results)
    
@quiz_bp.route("/api")
def data():
    return jsonify(convertor())