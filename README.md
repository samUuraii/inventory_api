.venv
    I added the DB connection credentials in there instead of hardcoding them.

database.py
    Create and do the my sql connection for each session with the Base class for built in queries

models.py
    This is the entities for the tables just added in one single file for now. Within each i create the table and the columns + relationships

schemas.py
    This is a nice one. instead of doing manual input validation for each field for ex "if not isinstance(product["price"], float):
                raise ValueError("Price must be a number")"
    the schema with the predetermined data type thanks to "pydantic" package