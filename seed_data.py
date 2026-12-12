
from database import SessionLocal
from models import Usuario, Libro, Club


def seed_database():
    db = SessionLocal()

    try:
        # ===== CLUB INICIAL =====
        club = db.query(Club).filter_by(nombre="In Corde").first()

        if not club:
            club = Club(
                nombre="In Corde",
                descripcion="Club de lectura para compartir libros, "
                             "registrar préstamos y publicar reseñas."
            )
            db.add(club)
            db.flush()

        # ===== ADMINS =====
        admins = [
            ("admin1", "admin1@mail.com", "admin123"),
            ("admin2", "admin2@mail.com", "admin123"),
        ]

        for username, email, password in admins:
            existente = db.query(Usuario).filter(
                (Usuario.username == username) |
                (Usuario.email == email)
            ).first()

            if not existente:
                u = Usuario(
                    username=username,
                    email=email,
                    rol="admin",
                    club_id=club.id
                )
                u.set_password(password)
                db.add(u)

        # ===== USERS =====
        usuarios = [
            "lector01", "lector02", "lector03",
            "lector04", "lector05", "lector06",
            "lector07", "lector08", "lector09",
            "lector10", "lector11", "lector12",
            "lector13", "lector14", "lector15"
        ]

        for name in usuarios:
            email = f"{name}@mail.com"

            existente = db.query(Usuario).filter(
                (Usuario.username == name) |
                (Usuario.email == email)
            ).first()

            if not existente:
                u = Usuario(
                    username=name,
                    email=email,
                    rol="user",
                    club_id=club.id
                )
                u.set_password("user123")
                db.add(u)

        # ===== LIBROS =====
        libros = [
            ("La ciudad y los perros", "Mario Vargas Llosa",
             "Seix Barral", 1963),
            ("Crimen y castigo", "Fiódor Dostoyevski",
             "Alianza", 1866),
            ("Cien años de soledad", "Gabriel García Márquez",
             "Sudamericana", 1967),
            ("1984", "George Orwell",
             "Secker & Warburg", 1949),
        ]

        for titulo, autor, editorial, anio in libros:
            existente = db.query(Libro).filter_by(
                titulo=titulo
            ).first()

            if not existente:
                db.add(Libro(
                    titulo=titulo,
                    autor=autor,
                    editorial=editorial,
                    anio_publicacion=anio
                ))

        db.commit()
        print("Base de datos inicializada correctamente.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
