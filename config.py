from dataclasses import dataclass
from environs import Env


@dataclass
class BotConfig:
    token: str
    admin_ids: list[int]
    channel_id: str
    posting_time: str = "09:00"  # Время ежедневного постинга


def load_config() -> BotConfig:
    env = Env()
    env.read_env()

    return BotConfig(
        token=env.str("BOT_TOKEN"),
        admin_ids=list(map(int, env.str("ADMIN_IDS", "").split(','))),
        channel_id=env.str("CHANNEL_ID"),
        posting_time=env.str("POSTING_TIME", "09:00")
    )