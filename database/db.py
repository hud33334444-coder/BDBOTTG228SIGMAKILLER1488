from urllib import request

from aiogram.filters import exception
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///database.db')





Base = declarative_base()



class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)
    city = Column(String)
    number = Column(Integer)
    note = Column(String)


Base.metadata.create_all(engine)

print('Таблица созданна👍')



Session = sessionmaker(bind=engine)
session = Session()



def add_users(name, age, city, number, note):
    new_user = User(
        name=name,
        age=age,
        city=city,
        number=number,
        note=note
    )

    session.add(new_user)
    session.commit()
    return new_user.id





def get_all_users():
    users = session.query(User).all()
    return users



def get_user_by_id(user_id):
    user = session.query(User).filter_by(id=user_id).first()
    return user



def delete_user(user_id):
    user = session.query(User).filter_by(id=user_id).first()
    if user:
        session.delete(user)
        session.commit()
        return True
    return False


def update_user(user_id, name=None, age=None, city=None, number=None, note=None):
    """Обновление пользователя"""
    session = Session()
    try:
        user = session.query(User).filter_by(id=user_id).first()

        if not user:
            return False

        if name is not None:
            user.name = name
        if age is not None:
            user.age = age
        if city is not None:
            user.city = city
        if number is not None:
            user.number = number
        if note is not None:
            user.note = note

        session.commit()
        return True

    except Exception as e:
        session.rollback()
        print(f"Ошибка update_user: {e}")
        return False
    finally:
        session.close()


session.close()



