from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Mapped, joinedload, selectinload

from core.models import Order, OrderProduct, Post, Product, Profile, User, db_helper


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
    print("profile created", profile)
    return profile


async def users_with_profiles(session: AsyncSession) -> list[User]:
    stmt = select(User).options(joinedload(User.profile)).order_by(User.id)
    users = await session.scalars(stmt)
    for user in users:
        print(user.profile.first_name)


async def users_with_posts(session: AsyncSession):
    stmt = select(User).options(selectinload(User.post)).order_by(User.id)
    users = await session.scalars(stmt)

    for user in users:
        print("--" * 10)
        print(user)
        for post in user.post:
            print("-", post)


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


async def posts_with_user(session: AsyncSession):
    stmt = select(Post).options(joinedload(Post.user)).order_by(Post.id)
    posts = await session.scalars(stmt)

    for post in posts:
        print(post)
        print(f"Author: {post.user}")


async def users_with_profiles_and_posts(session: AsyncSession):
    stmt = (select(Profile).
            join(Profile.user).
            options(joinedload(Profile.user).selectinload(User.post)
                    ).where(User.username == "Bob").
                    order_by(User.id)
    )
    profiles = await session.scalars(stmt)

    for profile in profiles:
        print(profile.first_name, profile.user)
        print(profile.user.post)









async def create_order(session: AsyncSession,
                       promocode: str | None = None) -> Order:
    order = Order(promocode=promocode)
    session.add(order)
    await session.commit()
    return order


async def create_product(
        session: AsyncSession,
        title: Mapped[str],
        description: Mapped[str],
        price: Mapped[int]) -> Product:
    product = Product(title=title, description=description, price=price)
    session.add(product)
    await session.commit()
    return product


async def create_orders_and_products(session: AsyncSession):
      order_one = await create_order(session)
      order_promo = await create_order(session, promocode="promo")

      mouse = await create_product(
          session,
          "Mouse",
          "Great for gaming",
          price=350
      )
      processor = await create_product(
          session,
          "processor AMD Ryzen 7",
          "Great for games",
          price=3250
      )
      ram = await create_product(
          session,
          "ram ddr 5 64G",
          "Great for everything",
          price=4250
      )
      
      order_one = await session.scalar(
          select(Order).where(Order.id == order_one.id).
         options(
          selectinload(Order.products)
      ))
      order_promo = await session.scalar(
         select(Order).where(Order.id == order_promo.id).
         options(
          selectinload(Order.products)
      ))
      order_one.products.append(mouse)
      order_one.products.append(processor)
      order_promo.products = [ram, processor]
      session.add(order_promo)

      await session.commit()


async def get_orders_with_products(session: AsyncSession) -> list[Order]:
    stmt = (
        select(Order)
        .options(
            selectinload(Order.products),
        )
        .order_by(Order.id)
    )
    orders = await session.scalars(stmt)

    return list(orders)


async def get_from_association(session: AsyncSession) -> list[Order]:
    stmt = (
        select(Order).
        options(selectinload(Order.product_details).joinedload(OrderProduct.product),)
        .order_by(Order.id)
    )
    orders = await session.scalars(stmt)
    return list(orders)


async def get_products_with_orders(session: AsyncSession) -> list[Product]:
    stmt = (
        select(Product).
        options(selectinload(Product.orders),
        )
        .order_by(Product.id)
    )
    product = await session.scalars(stmt)
    return list(product)

