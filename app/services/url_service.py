from sqlalchemy.orm import Session   # Our service needs to communicate with PostgreSQL. The Session represents our active database interaction.

from app.models.url import URL   # Remember, our model represents the PostgreSQL table, So now the service can work with that table.
from app.utils.short_code import generate_short_code  # This will generate the Short Code. 


def create_short_url(db: Session, original_url: str) -> URL:   #Take a long URL, create a short code, save the mapping in PostgreSQL, and return the saved record.

    while True:   #This is because to run the loop continuously for generating the code.  
        short_code = generate_short_code()  #This will generate the code.

        existing_url = (
            db.query(URL)
            .filter(URL.short_code == short_code)
            .first()
        )  #This will check the generated ode already existing in database or not.

        if not existing_url:
            break           #If not existing the loop stop generating the code but if existing it will generate another.

    new_url = URL(
        original_url=original_url,
        short_code=short_code
    )   # This will generate new Database oject like original URL by user and short code for that url. SQLAlchemy will later convert this into a database row.

    db.add(new_url)         # "I want to insert this object into the database."
    db.commit()             # This is the point where the transaction is committed.
    db.refresh(new_url)    # Refresh this Python object with the current values from PostgreSQL. After refresh, new_url contains the database-generated values too such as when it was created, what is its id etc.

    return new_url          # The route will later receive this object and create the API response.


def get_original_url(db: Session, short_code: str) -> URL | None:  # Given a short code, find the corresponding database record,  whenever user uses short code URL it matches that code with original URL.
    url = (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )  # This function can return either a URL object or None

    return url   # if it found URL object then return it otherwise none if not found.