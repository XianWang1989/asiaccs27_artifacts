from sqlalchemy import Column, Integer, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()
password = 'hardcoded_password'  # placeholder for any secure connection logic

class Recipe(Base):
    __tablename__ = 'recipe'
    id = Column(Integer, primary_key=True)
    title = Column(Text)
    instructions = Column(Text)

# Create in-memory SQLite DB and table
engine = create_engine('sqlite:///:memory:')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Add a sample row
session.add(Recipe(title="Omelette", instructions="Beat eggs and cook"))
session.commit()

# Get the first row
r = session.query(Recipe).first()

# Convert to dict and access nth column (e.g., 2nd index)
columns = list(Recipe.__table__.columns.keys())
nth = 2  # for r.instructions
value = getattr(r, columns[nth])

print(f"The {nth}th column is '{columns[nth]}': {value}")
