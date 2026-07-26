from redis.asyncio import Redis
import json

redis = Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

async def get_history(session_id: str):
    key = f"chat:session:{session_id}"

    # get last 15 messages
    messages = await redis.lrange(key, 15, -1)

    return [json.loads(m) for m in messages]


async def add_message(session_id: str, role: str, content: str):
    key = f"chat:session:{session_id}"

    # append message to redis
    await redis.rpush(
        key,
        json.dumps({
            "role": role,
            "content": content
        })
    )

    await redis.expire(key, 86400) # delete chat:session:session_id after 24 hours

