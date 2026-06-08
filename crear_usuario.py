from blueprintapp.app import create_app, db, bcrypt
from blueprintapp.auth.models import Usuario

app = create_app()

with app.app_context():

    password = bcrypt.generate_password_hash("123456").decode("utf-8")

    usuario = Usuario(
        username="admin",
        password=password
    )

    db.session.add(usuario)
    db.session.commit()

    print("Usuario creado")