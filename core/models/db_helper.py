from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_scoped_session,
    async_sessionmaker,
    create_async_engine,
)

from core.config import settings

# from asyncio import current_task


class DatabaseHelper:
    def __init__(self, url, echo):
        self.engine = create_async_engine(
              url = url,
              echo = echo
        )
        self.session_factory = async_sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit = False,
            expire_on_commit=False
        )

    # def get_session(self):
    #     session = async_scoped_session(
    #         session_factory=self.session_factory,
    #         scopefunc=current_task
    #     )
        # return session
    
    async def session_deb(self):                                                      
        async with self.session_factory() as session:
            yield session
            await session.close()


db_helper = DatabaseHelper(
                url=settings.db.db_url,
                echo=settings.db.db_echo
        )










