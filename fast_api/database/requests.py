import secrets
from app.database.models import async_session, Admins
from app.database.models import User
from sqlalchemy import select, update, desc, func, result_tuple


async def set_info_uuid(uuid_user, data):
    async with async_session() as session:
        try:
            user = await session.scalar(select(User).where(User.uuid==uuid_user))
            user.hwid = data
            await session.commit()
            return True
        except AttributeError:
            return False