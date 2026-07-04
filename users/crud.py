import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper, User, Profile, Post
from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import joinedload

async def create_user(session: AsyncSession,
                    username: str,
                    age: int) -> User:
    user = User(username=username,
                age=age)
    session.add(user)
    await session.commit()
    print("user", user)
    return user


async def get_user_name(session: AsyncSession, username: str) -> User:
    stmt = select(User).where(User.username==username)
    user: User | None = await session.scalar(stmt)
    print("user found", user)
    return user


async def create_profiles(session, fst_name, lst_name, user_id: int):
    profile = Profile(first_name=fst_name,
                        last_name=lst_name,
                        user_id=user_id)
    session.add(profile)
    await session.commit()
    print("profiel created", profile)
    return profile


async def users_with_profiles(session: AsyncSession) -> list[User]:
    stmt = select(User).options(joinedload(User.profile)).order_by(User.id)
    users = await session.scalars(stmt)
    for user in users:
        print(user.profile.first_name)


async def create_post(session: AsyncSession,
                title: str,
                body: str,
                date: date,
                user_id: int) -> Post:
    post = Post(title=title, body=body, date=date, user_id=user_id)
    session.add(post)
    await session.commit()
    print("Post", post)
    return post

async def main():
    async with db_helper.session_factory() as session:
        # # await create_user(session=session, username="Bob", age=34)
        bob = await get_user_name(session=session, username="Bob")
        # await create_profiles(session=session, fst_name="Nick", lst_name="Ralley", user_id=bob.id)
        # await users_with_profiles(session=session)
        await create_post(session=session,
                          title="Football",
                          body="Sensational lose of Argentina",
                          date=date(2026,7,8),
                          user_id = bob.id
                          )


if __name__=="__main__":
     asyncio.run(main())