from sqlalchemy import Column, Integer, Text, create_engine
from sqlalchemy.orm import declarative_base, Session

Base = declarative_base()

class Recipe(Base):
    __tablename__ = 'recipe'
    id = Column(Integer, primary_key=True)
    title = Column(Text)
    instructions = Column(Text)

# Create an engine and a session (using in-memory SQLite for demo purposes)
engine = create_engine('sqlite:///:memory:')
Base.metadata.create_all(engine)
session = Session(engine)

# Add a sample row
session.add(Recipe(title="Pancakes", instructions="Mix and fry."))
session.commit()

# Get the first Recipe instance
r = session.query(Recipe).first()

# Get nth column value (e.g., 2 => instructions)
def get_nth_column_value(instance, n):
    attrs = list(instance.__mapper__.column_attrs)
    if n < 0 or n >= len(attrs):
        raise IndexError("Column index out of range")
    return getattr(instance, attrs[n].key)

# Example: Get the 2nd column (index 2)
print(get_nth_column_value(r, 2))  # Output: Mix and fry.
