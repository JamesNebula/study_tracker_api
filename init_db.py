from app import create_app, db

app = create_app()

with app.app_context():
    db.create_all()
    print("✅ Database initialized!")
    print(f"   Database file: {app.config['SQLALCHEMY_DATABASE_URI']}")