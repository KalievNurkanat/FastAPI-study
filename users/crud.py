import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper, User, Profile, Post
from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload, Mapped
from core.models import Order, Product
from core.models import OrderProduct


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
        ).order_by(Product.id)
    )
    product = await session.scalars(stmt)
    return list(product)


async def demo_m2m(session: AsyncSession):
    # orders = await get_orders_with_products(session=session)
    # for order in orders:
    #     print("Order:", order.id, order.promocode, order.created_at, "Products:")
    #     for product in order.products:
    #         print(product.id, product.title, product.price, )

    # orders = await get_from_association(session)
    # for order in orders:
    #     print(order.id, order.promocode, order.created_at, "Products")
    #     for order_products in order.product_details:
    #         print("-", order_products.product.title,
    #               order_products.count)

    products = await get_products_with_orders(session=session)
    for product in products:
        print(product.id, product.title, product.price, "orders:")
        for order in product.orders:
            print(order.id, order.promocode)

    
async def main():
    async with db_helper.session_factory() as session:
        await demo_m2m(session=session)

        # # await create_user(session=session, username="Bob", age=34)
        # await get_user_name(session=session, username="Bob")
        # await create_profiles(session=session, fst_name="Nick", lst_name="Ralley", user_id=bob.id)
        # await users_with_profiles(session=session)
        # await create_post(session=session,
        #                   title="Football",
        #                   body="Sensational lose of Argentina",
        #                   date=date(2026,7,8),
        #                   user_id = bob.id
        #                   )
        # await users_with_posts(session=session)
        # await posts_with_user(session=session)
        # await users_with_profiles_and_posts(session=session)


if __name__=="__main__":
     asyncio.run(main())