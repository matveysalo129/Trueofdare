
import random
import uuid

from aiogram import Router
from aiogram.types import (
    InlineQuery,
    InlineQueryResultArticle,
    InputTextMessageContent,
)
from aiogram.exceptions import TelegramBadRequest

from questions import TRUTHS, DARES

router = Router()


@router.inline_query()
async def inline_handler(query: InlineQuery):
    if not TRUTHS or not DARES:
        return

    task_type = random.choice(["truth", "dare"])

    if task_type == "truth":
        task = random.choice(TRUTHS)
        text = f"❓ ПРАВДА\n\n{task}"
    else:
        task = random.choice(DARES)
        text = f"🔥 ДЕЙСТВИЕ\n\n{task}"

    result = InlineQueryResultArticle(
        id=uuid.uuid4().hex,
        title="🎲 Получить случайное задание",
        description="Случайная правда или действие",
        input_message_content=InputTextMessageContent(
            message_text=text,
        ),
    )

    try:
        await query.answer(
            results=[result],
            cache_time=0,
            is_personal=True,
        )
    except TelegramBadRequest as error:
        print(f"Telegram отклонил inline-запрос: {error}")
