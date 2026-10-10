import os
from flask import Flask, render_template, session
from config import Config
from models import db, User, FoodDonation, CollectionPlan
from routes import (
    auth_bp,
    donations_bp,
    collections_bp,
    volunteer_bp,
    routing_bp,
    impact_bp
)

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(donations_bp)
    app.register_blueprint(collections_bp)
    app.register_blueprint(volunteer_bp)
    app.register_blueprint(routing_bp)
    app.register_blueprint(impact_bp)

    # Context Processor for User Authentication across all templates
    @app.context_processor
    def inject_user():
        current_user = None
        if 'user_id' in session:
            current_user = User.query.get(session['user_id'])
        return dict(current_user=current_user)

    # Main Landing Page Route
    @app.route('/')
    def index():
        # Dynamic stats for landing page
        total_donors = User.query.filter_by(role='donor').count()
        total_donations = FoodDonation.query.count()
        total_meals = sum(d.meal_quantity for d in FoodDonation.query.all())
        total_plans = CollectionPlan.query.count()
        distance_saved = sum(p.distance_saved_km for p in CollectionPlan.query.all())

        return render_template(
            'index.html',
            total_donors=total_donors,
            total_meals=total_meals,
            total_plans=total_plans,
            distance_saved=round(distance_saved, 1)
        )

    # Error Handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('base.html', error_title="404 - Not Found", error_message="The page you requested does not exist."), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('base.html', error_title="500 - Server Error", error_message="An internal server error occurred."), 500

    return app

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    # Run dev server
    print("Starting FoodBridge Web Application on http://127.0.0.1:5000 ...")
    app.run(debug=True, host='127.0.0.1', port=5000)
