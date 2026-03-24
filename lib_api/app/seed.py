# app/seed.py
import asyncio
from datetime import date
from sqlalchemy import delete
from app.database import AsyncSessionLocal
from app.models.book import Book
from app.models.member import Member
from app.models.loan import Loan

async def seed_data():
    async with AsyncSessionLocal() as session:
        await session.execute(delete(Loan))
        await session.execute(delete(Member))
        await session.execute(delete(Book))

        books = [
            Book(title="Atomic Habits", author="James Clear", genre="Non-Fiction", total_copies=6, available_copies=4, isbn="978-0735211292"),
            Book(title="Sapiens", author="Yuval Noah Harari", genre="Non-Fiction", total_copies=5, available_copies=3, isbn="978-0062316110"),
            Book(title="The Midnight Library", author="Matt Haig", genre="Fiction", total_copies=3, available_copies=3, isbn="978-0525559474"),
            Book(title="The Name of the Wind", author="Patrick Rothfuss", genre="Fantasy", total_copies=3, available_copies=2, isbn="978-0756404741"),
            Book(title="Seven Husbands of Evelyn Hugo", author="Taylor Jenkins Reid", genre="Fiction", total_copies=3, available_copies=2, isbn="978-1501161933"),
            Book(title="Thinking, Fast and Slow", author="Daniel Kahneman", genre="Non-Fiction", total_copies=2, available_copies=2, isbn="978-0374533557"),
            Book(title="Dune", author="Frank Herbert", genre="Sci-Fi", total_copies=4, available_copies=2, isbn="978-0441013593"),
            Book(title="Project Hail Mary", author="Andy Weir", genre="Sci-Fi", total_copies=3, available_copies=1, isbn="978-0593135204"),
            Book(title="A Court of Thorns and Roses", author="Sarah J. Maas", genre="Fantasy", total_copies=4, available_copies=2, isbn="978-1635575569"),
            Book(title="Educated", author="Tara Westover", genre="Memoir", total_copies=3, available_copies=2, isbn="978-0399590504"),
        ]
        session.add_all(books)
        await session.flush()

        members = [
            Member(name="Priya Rajan", email="priya@email.com"),
            Member(name="Arjun Mehta", email="arjun@email.com"),
            Member(name="Divya Suresh", email="divya@email.com"),
        ]
        session.add_all(members)
        await session.flush()

        b_map = {b.title: b.id for b in books}
        m_map = {m.email: m.id for m in members}

        loans = [
            Loan(member_id=m_map["priya@email.com"], book_id=b_map["Dune"], due_date=date(2025, 1, 24), status="overdue"),
            Loan(member_id=m_map["priya@email.com"], book_id=b_map["Project Hail Mary"], due_date=date(2025, 2, 28), status="overdue"),
            Loan(member_id=m_map["priya@email.com"], book_id=b_map["Atomic Habits"], due_date=date(2026, 3, 20), status="active"),
            Loan(member_id=m_map["arjun@email.com"], book_id=b_map["Sapiens"], due_date=date(2025, 1, 19), status="overdue"),
        ]
        session.add_all(loans)
        
        await session.commit()
        print(" Database Seeded Successfully!")

if __name__ == "__main__":
    asyncio.run(seed_data())